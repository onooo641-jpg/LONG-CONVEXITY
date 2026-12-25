"""CFDLAST T1-T3 (docs/PREREG_CFDLAST_20261224.md): FundingPips $10K with the 2% limit, missed days, lot rounding.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdlast_20261224"""
import copy
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdfill3_20261224 as F

K, A, C, G, Q, FP = F.K, F.A, F.C, F.G, F.Q, F.FP
N = "FundingPips 1-Step Flex 100K"
YRS = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
SHARE = float(os.environ.get("SHARE", ".57"))                              # surviving share of the edge (CFDZERO 25 Dec; SHARE=.66 gives the 24 Dec runs)
LAB = f"{SHARE:.0%}"
A.first = lambda ev: [(e[0], e[1]) for e in sorted(ev, key=lambda e: e[0])]
FRAME = C.frame


def shrink(t, yr, share):
    h = t.copy()
    for lo, hi in K.POOL.values():
        m = (yr >= lo) & (yr < hi)
        z, c, D = h.pts[m].to_numpy(), FP.FRAC * h.px[m].to_numpy(), h.S[m].to_numpy()
        k = z > 0
        x = (K.rr(t)[m].sum() * share + (c / D).sum() - (z[~k] / D[~k]).sum()) / (z[k] / D[k]).sum()
        h.loc[m, "pts"], h.loc[m, "mfe"] = np.where(k, z * x, z), np.where(k, np.maximum(h.mfe[m] * x, z * x), h.mfe[m])
    return h


def slip(t, yr):
    """2016-23 stop-outs get a slip beyond the stop drawn from the 2024-26 ticks; the open loss is at least the booked loss everywhere."""
    h = t.copy()
    new, old = yr >= "2024", yr < "2024"
    st = (h.pts <= -.98 * h.S).to_numpy()
    r = (-h.pts / h.S)[new & st].to_numpy()
    print(f"stop-outs 2024-26 on ticks: loss / stop distance average {r.mean():.3f}, 99% {np.percentile(r, 99):.2f}, worst {r.max():.2f}")
    k = old & st
    h.loc[k, "pts"] = -h.S[k] * np.random.default_rng(5).choice(r, k.sum())
    h["mae"] = np.maximum(h.mae, -h.pts)
    return h


def news(t):
    """winners closed 09:55-10:05 New York count for nothing at firms with that news rule (read before G["real"] is replaced)"""
    m = dict(zip(G["real"].day, G["nz"]))
    v = np.array([bool(m[d]) for d in t.day])
    print(f"news rule: {v.sum()} of {len(v)} trades")
    return v


def limit(R, day):
    """daily loss limit in the challenge and on the funded account (the engine reads it per phase)"""
    for x in (*R["evals"], R["funded"]):
        assert x["daily"] == .03 or x["daily"] == day
        x["daily"] = day


def job(j):
    arm, q = j
    trades, day, miss, step = ARMS[arm]
    G["real"] = TR[trades]
    G["nz"] = A.NZ = NEWS
    g = np.random.default_rng(11)
    G["paths"] = {q: PATHS[q] if not miss else [(i[k], s[k]) for i, s in PATHS[q] for k in [g.random(len(i)) >= miss]]}

    def frame(R, lev, risk, extra=0.0):
        f = FRAME(R, lev, risk, extra)
        if step:
            d = G["real"]
            u = np.minimum(risk * R["size"] / d.S, lev * R["size"] / d.px).to_numpy()
            k = np.floor(u / (10 * step) + 1e-9) * 10 * step / u           # the engine runs $100K, so ten times the $10K step
            f = {a: v * k for a, v in f.items()}
        return f
    C.frame = frame
    A.BK = copy.deepcopy(BK)
    limit(A.BK[N][0], day)
    _, v, ev = A.job((N, q, 0.))
    fee = 77. if day == .02 else 111.
    o = []
    for e in ev:
        t0 = e[0][0]
        x = np.array([-fee if a < 0 else a / 10 - (15 if a < 5000 else 0) for _, a in e])
        d = np.array([(w - t0) / np.timedelta64(1, "D") if not hasattr(w - t0, "days") else (w - t0).days for w, _ in e], float)
        i = np.flatnonzero(x > 0)
        o.append((x.sum() / YRS, -x[x < 0].sum() / YRS, -x[:i[0]].sum() if len(i) else np.inf, x[d <= 365].sum(), d[i[0]] if len(i) else np.inf))
    return j, np.array(o), v[:, 0]


def main():
    global ARMS, TR, PATHS, BK, NEWS
    t = K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    px0 = float(t.px.iloc[-1])
    C.setup()
    Q.reset_engine()
    BK = A.book()
    NEWS = news(t)
    print("rules:", {k: v for k, v in BK[N][0].items() if k in ("fee", "evals", "funded")}, "sizing", BK[N][1:])
    G["skip"], G["real"] = np.zeros(len(t), bool), t
    C.lay_paths()
    PATHS = G["paths"]
    s = slip(t, yr)
    TR = {"full": F.worse(s, 1, px0), "66": F.worse(shrink(s, yr, SHARE), 1, px0)}
    ARMS = {"3% limit, full edge": ("full", .03, 0, 0), "2% limit, full edge": ("full", .02, 0, 0), f"3% limit, {LAB} edge": ("66", .03, 0, 0), f"2% limit, {LAB} edge": ("66", .02, 0, 0)}
    ARMS.update({f"{LAB}, {int(m * 100)}% of days missed": ("66", .03, m, 0) for m in (.1, .2, .4)})
    ARMS.update({f"{LAB}, lots in ${x}/point steps": ("66", .03, 0, x) for x in (.1, .5, 1.)})
    for e, h in TR.items():
        x = h.mae / h.S
        for d, k in ((.02, .015), (.02, .009), (.03, .015), (.03, .009)):
            print(f"{e}: days that would break the {d:.0%} limit at {k:.1%} risk (before the size cap): {(x * k >= d).sum()} of {len(x)}")
    for q, (lo, hi) in K.POOL.items():
        m = (yr >= lo) & (yr < hi)
        x = (s.mae / s.S)[m]
        print(f"{q}: days with an open loss above 1.33 / 2.0 / 2.22 / 3.33 times the stop: " + " / ".join(str((x >= v).sum()) for v in (1.333, 2., 2.222, 3.333)), "of", m.sum())
    so = np.flatnonzero(s.pts <= -.98 * s.S)
    for c in (1, 3):
        b = TR["66"].copy()
        i = b.index[np.random.default_rng(7).choice(so, int(len(so) * c / 100), replace=False)]
        b.loc[i, "pts"] = -2.5 * b.S[i]
        b["mae"] = np.maximum(b.mae, -b.pts)
        TR[f"s{c}"] = b
        ARMS.update({f"{d}% limit, {LAB}, {c}% bad stops": (f"s{c}", d / 100, 0, 0) for d in (3, 2)})
    with mp.get_context("fork").Pool(4) as p:
        r = {j: (o, v) for j, o, v in p.imap_unordered(job, [(a, q) for a in ARMS for q in K.POOL])}
    print("FundingPips $10K | market | profit/yr | fees/yr | payout within $750 | fees to a payout in 95% | year 1 bad / typical | red after year 1 | days to payout")
    for a in ARMS:
        for q in K.POOL:
            o = r[(a, q)][0]
            k = np.sort(o[:, 2])[int(np.ceil(.95 * len(o))) - 1]
            print(f"  {a:32s} | {q} | {o[:, 0].mean():,.0f} | {o[:, 1].mean():,.0f} | {np.mean(o[:, 2] <= 750):.1%} | {k:,.0f} | {np.percentile(o[:, 3], 5):,.0f} / {np.median(o[:, 3]):,.0f} | {np.mean(o[:, 3] < 0):.1%} | {np.median(o[:, 4]):.0f}")
    x = lambda a, q: r[(a, q)][0]
    ok = all(x(f"2% limit, {e}", q)[:, 0].mean() >= x(f"3% limit, {e}", q)[:, 0].mean() and np.mean(x(f"2% limit, {e}", q)[:, 2] <= 750) >= np.mean(x(f"3% limit, {e}", q)[:, 2] <= 750) for e in ("full edge", f"{LAB} edge") for q in K.POOL)
    print("T1:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
