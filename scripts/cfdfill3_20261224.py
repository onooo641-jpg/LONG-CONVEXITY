"""CFDFILL3 (docs/PREREG_CFDFILL3_20261224.md): how much worse may real fills be?
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdfill3_20261224"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdluck_20261224 as K
import scripts.cfdluck2_20261224 as L2

A, C, G, Q, FP = K.A, K.C, K.G, K.Q, K.FP
XS = (0, 1, 2, 3, 5, 10)


def worse(d, x, px0):
    y = x * d.px / px0
    return d.assign(pts=d.pts - y, mfe=np.maximum(d.mfe - y, d.pts - y))


def job(j):
    arm, n, q = j
    G["real"], G["paths"] = ARMS[arm], {q: PATHS[q][:100]}
    G["nz"] = A.NZ = np.zeros(len(ARMS[arm]), bool)
    return j, A.job((n, q, 0.))[1][:, 0]


def main():
    global ARMS, PATHS
    t = K.trades()[0]
    f = pd.read_csv("data/public/cfdfills_us100_ticks.csv")
    f = f[(f.rule == "OD575") & (f.h2 == 0)]
    px0 = float(t.px.iloc[-1])
    print(f"A. Real US100 ticks 2024-26, {len(f)} trades; last price {px0:,.0f}, last stop distance {t.S.iloc[-1]:.0f} points, median 2026 {t.S[t.day.astype(str) >= '2026'].median():.0f}")
    q = lambda s: f"middle {s.median():.2f}, 9 in 10 below {s.quantile(.9):.2f}, 99 in 100 below {s.quantile(.99):.2f}, worst {s.max():.1f}"
    print("  spread at entry (points):          " + q(f.spr_L1.dropna()))
    print("  by year: " + ", ".join(f"{y} {g.spr_L1.median():.2f}" for y, g in f.groupby(f.date.str[:4])))
    print("  entry slip after 1 s (points):     " + q(f.eslip_L1.dropna()) + f", average {f.eslip_L1.mean():+.2f}")
    print("  stop filled beyond stop (points):  " + q(f.sslip_L1.dropna()) + f", average {f.sslip_L1.mean():+.2f}")
    print(f"  extra model cost on top: {FP.FRAC * px0:.2f} points at today's price")
    yr = np.array([str(d)[:4] for d in t.day])
    print("\nB. Average trade (result / risk) with x points more cost at today's price")
    for p, (lo, hi) in K.POOL.items():
        m = (yr >= lo) & (yr < hi)
        a = {x: K.rr(worse(t, x, px0))[m].mean() for x in XS}
        slope = (a[0] - a[10]) / 10
        print(f"  {p}: " + "  ".join(f"+{x}: {v:+.3f}" for x, v in a.items()) + f"   earns 0 at +{a[0] / slope:.1f} points")
    days, a = L2.tables("NQ")
    o = a[0]
    # one minute late: direction still from 09:34 close, entry at the 09:36 open
    late = np.array(a)
    late[3][:, 5] = np.where(np.sign(a[3][:, 4] - o[:, 0]) > 0, o[:, 0] + 1, np.where(np.sign(a[3][:, 4] - o[:, 0]) < 0, o[:, 0] - 1, o[:, 0]))
    for nm, (d, r) in (("on time", L2.trade(days, a, 575, .125, 8)), ("1 minute late", L2.trade(days, late, 576, .125, 8))):
        g = lambda x, y: r[(d >= np.datetime64(x)) & (d < np.datetime64(y))].mean()
        print(f"  bars, {nm:14s}: 2016-23 {g('2016-01-01', '2024-01-01'):+.3f}   2024-26 {g('2024-01-01', '2026-10-29'):+.3f}")

    C.setup()
    Q.reset_engine()
    A.BK = A.book()
    sk = dict(zip(G["real"].day, G["skip"]))
    G["skip"] = np.array([sk.get(d, False) for d in t.day])
    G["real"] = t
    C.lay_paths()
    PATHS = G["paths"]
    ARMS = {f"x{x}": worse(t, x, px0) for x in XS}
    full = (t.pts / t.S > 7).to_numpy()
    miss = full & (np.random.default_rng(3).random(len(t)) < .1)
    ARMS["miss"] = t.assign(pts=np.where(miss, 0., t.pts), mfe=np.where(miss, 0., t.mfe), mae=np.where(miss, 0., t.mae))
    h, m = t.copy(), yr >= "2024"
    g, c, S = h.pts[m].to_numpy(), FP.FRAC * h.px[m].to_numpy(), h.S[m].to_numpy()
    w = g > 0
    k = (K.rr(t)[m].sum() / 2 + (c / S).sum() - (g[~w] / S[~w]).sum()) / (g[w] / S[w]).sum()
    h.loc[m, "pts"], h.loc[m, "mfe"] = np.where(w, g * k, g), np.where(w, np.maximum(h.mfe[m] * k, g * k), h.mfe[m])
    ARMS.update({f"half{x}": worse(h, x, px0) for x in (0, 3, 5)})
    jobs = [(a, n, p) for a in ARMS for n in K.ACC for p in K.POOL if p == "24-26" or a[0] == "x" or a == "miss"]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, jobs))
    print("\nC. Accounts, average $/yr (losing histories); per cent = share of the x = 0 total kept")
    for p in K.POOL:
        for a in ARMS:
            if (a, K.ACC[0], p) not in r:
                continue
            v = [r[(a, n, p)] for n in K.ACC]
            s = sum(x.mean() for x in v)
            b = sum(r[("half0" if a[:4] == "half" else "x0", n, p)].mean() for n in K.ACC)
            print(f"  {p} {a:6s} | total {s:>8,.0f} ({s / b:.0%}) | " + " | ".join(f"{x.mean():,.0f} ({np.mean(x < 0):.0%})" for x in v))
    print("  columns: " + ", ".join(K.ACC))


if __name__ == "__main__":
    main()
