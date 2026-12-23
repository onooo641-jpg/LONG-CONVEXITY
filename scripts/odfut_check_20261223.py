# ruff: noqa: I001
"""CFDBIG2 Part 3 checks: own re-implementation from raw NQ minutes, real US100 ticks for 2024-26, worse fills, coin flip, neighbours, one account.

uv run python -u -m scripts.odfut_check_20261223
"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.odfut_20261223 as O

FF = O.FF
SEL = {"Lucid": (1300, 4, 1000.0), "TTP Prime": (900, 4, 1000.0)}
W3 = ("SEARCH", "VALIDATE", "HOLDOUT")
G = {}


def own(risk, k, tp, late=0, slip=.25, flip=None):
    """Fresh code: direction 09:30 open -> 09:35 close bar (bars 09:30-09:34), entry at the close of the 09:35 bar, 20-day median RTH range known the evening before."""
    out = []
    for i, (day, o, h, l, c, t0) in enumerate(G["days"]):
        m = G["med"][i]
        d = np.sign(c[4] - o[0])
        if not np.isfinite(m) or d == 0 or len(c) < 386:
            continue
        if flip is not None:
            d *= flip[i]
        S, e, last = .125 * m, 5 + late, 385
        px = c[e] + d * slip
        n = min(int(risk // (2 * S)), 40)
        if n < 1:
            continue
        T = min(k * S, np.inf if tp is None else (tp + 1.24 * n) / (2 * n))
        adv = np.where(d > 0, px - l[e + 1:last + 1], h[e + 1:last + 1] - px)
        fav = np.where(d > 0, h[e + 1:last + 1] - px, px - l[e + 1:last + 1])
        js = np.argmax(adv >= S) if (adv >= S).any() else 10**6
        jt = np.argmax(fav >= T) if (fav >= T).any() else 10**6
        if js <= jt and js < 10**6:
            j, pts, best = js, -S - slip, max(fav[:js].max(initial=0), 0)
            worst = S
        elif jt < 10**6:
            j, pts, best, worst = jt, T, T, max(adv[:jt + 1].max(), 0)
        else:
            j, pts, best, worst = len(adv) - 1, d * (c[last] - px) - slip, max(fav.max(), 0), max(adv.max(), 0)
        out.append((t0[e], t0[e + 1 + j], 2 * n * pts, 2 * n * pts - 1.24 * n, n, 2 * n * worst, 2 * n * best, day))
    return pd.DataFrame(out, columns=["entry_ts", "exit_ts", "gross_pnl", "net_pnl", "contracts", "mae_usd", "mfe_usd", "trading_date"])


def ticks(risk, k, tp):
    """2024-26 on the real US100 tick replay the CFD figures use (k = 8 path: best price before the stop, target 4 S or the cash take-profit read from it)."""
    r = pd.read_pickle("data/cache/cfdboot_prep.pkl")["real"].reset_index(drop=True)
    r = r.assign(mfe=np.load("data/cache/cfdbig_mfe.npy") - 1.0)
    r = r[pd.to_datetime(r.day) >= "2024-01-01"]
    out = []
    for q in r.itertuples():
        n = min(int(risk // (2 * q.S)), 40)
        if n < 1:
            continue
        T = min(k * q.S, np.inf if tp is None else (tp + 1.24 * n) / (2 * n))
        pts = T if q.mfe >= T else q.pts - .25
        a, b = (pd.Timestamp(x) if pd.Timestamp(x).tzinfo else pd.Timestamp(x).tz_localize("UTC") for x in (q.ent, q.ex))
        pts -= .25 + .5                                           # entry tick and half a point for the futures/CFD difference
        out.append((a, b, 2 * n * pts, 2 * n * pts - 1.24 * n, n, 2 * n * max(q.mae, 0), 2 * n * max(min(q.mfe, T), 0), a.tz_convert("America/New_York").date()))
    return pd.DataFrame(out, columns=["entry_ts", "exit_ts", "gross_pnl", "net_pnl", "contracts", "mae_usd", "mfe_usd", "trading_date"])


def px(firm, t, w, n=5):
    t = t[t.entry_ts >= "2016-01-01"].reset_index(drop=True)
    if firm == "TTP Prime":
        FF._B[("OD", 0, False)] = t
        return O.TT.price("OD", 0, False, w, n)
    return FF.price(firm, [t] * n, w)


def job(j):
    lab, firm, cell, kw, w, n = j
    t = ticks(*cell) if kw == "ticks" else own(*cell, **dict(kw))
    return (lab, firm, w), px(firm, t, w, n)


def coin(a):
    firm, seed = a
    f = np.random.default_rng(seed).choice([-1, 1], len(G["days"]))
    return firm, px(firm, own(*SEL[firm], flip=f), "HOLDOUT")[0]


def main():
    b = pd.read_parquet("data/processed/nq_1m.parquet")
    b = b.reset_index() if "timestamp" not in b.columns and "ts" not in b.columns else b
    tc = next(x for x in b.columns if pd.api.types.is_datetime64_any_dtype(b[x]))
    ny = b[tc].dt.tz_convert("America/New_York") if b[tc].dt.tz is not None else b[tc].dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    mn = ny.dt.hour * 60 + ny.dt.minute
    b = b.assign(d=ny.dt.date, mn=mn)[(mn >= 570) & (mn < 960) & (ny.dt.year >= 2015)]
    G["days"], rng = [], []
    for d, g in b.groupby("d"):
        if len(g) < 386 or g.mn.iloc[0] != 570:
            continue
        G["days"].append((d, *(g[x].to_numpy(float) for x in ("open", "high", "low", "close")), [pd.Timestamp(x) for x in g[tc]]))
        rng.append(g.high.max() - g.low.min())
    G["med"] = pd.Series(rng).rolling(20).median().shift(1).to_numpy()
    jobs = []
    for f, s in SEL.items():
        jobs += [("own code", f, s, (), w, 5) for w in W3] + [("own code, 1 min late", f, s, (("late", 1),), w, 5) for w in W3]
        jobs += [("own code, 4 ticks slip", f, s, (("slip", 1.0),), w, 5) for w in W3] + [("own code, 8 ticks slip", f, s, (("slip", 2.0),), w, 5) for w in W3]
        jobs += [("real US100 ticks", f, s, "ticks", "HOLDOUT", 5), *[("ONE account", f, s, (), w, 1) for w in W3]]
        jobs += [(f"neighbour {c}", f, c, (), w, 5) for c in ((s[0], 3, s[2]), (s[0], 6, s[2]), (s[0], 4, 750.0), (s[0], 4, 1250.0), (s[0] - 200, 4, s[2]), (s[0], 8, None)) for w in W3]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, jobs))
        cf = p.map(coin, [(f, i) for f in SEL for i in range(60)])
    for f in SEL:
        print(f"\n{f} risk/target/daily cap {SEL[f]}: net $/yr (cash) 2016-20 | 2021-23 | 2024-26")
        for lab in dict.fromkeys(j[0] for j in jobs if j[1] == f):
            print(f"  {lab:34s}" + " | ".join(f"{r[(lab, f, w)][0]:>8,.0f} ({r[(lab, f, w)][1]:>6,.0f})" if (lab, f, w) in r else " " * 17 for w in W3))
        v = np.array([x for g, x in cf if g == f])
        print(f"  coin flip for direction, 2024-26, 60 runs: median {np.median(v):,.0f}, 95th percentile {np.percentile(v, 95):,.0f}")


if __name__ == "__main__":
    main()
