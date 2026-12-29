"""WINRATE: what if fewer trades win. docs/PREREG_WINRATE_20261229.md"""
import multiprocessing as mp
import sys

ARGS, sys.argv = sys.argv[1:], sys.argv[:1]

import numpy as np

import scripts.fp93_20261229 as F

C, N = F.C, F.N
RATES = tuple(float(x) for x in ARGS) or (None, .175, .15, .125, .10, 1 / 15)


def job(j):
    rate, q, s = j
    T = N._P["t"]["66"]
    keep = {k: T[k] for k in ("pts", "mae", "mfe")}
    if rate:
        S = np.array(T["S"], float)
        pts, mae, mfe = (np.array(keep[k], float) for k in ("pts", "mae", "mfe"))
        idx = np.array(sorted({i for p in N.paths(q, s) for i, _ in p}))
        w = idx[pts[idx] > 0]
        cut = np.random.default_rng(s).choice(w, max(0, len(w) - round(rate * len(idx))), replace=False)
        pts[cut], mae[cut], mfe[cut] = -S[cut], S[cut], 0.
        T.update(pts=pts.tolist(), mae=mae.tolist(), mfe=mfe.tolist())
    idx = np.array([i for p in N.paths(q, s) for i, _ in p])
    a, b = (np.array(T[k], float)[idx] for k in ("pts", "S"))
    share, mean = np.mean(a > 0), np.mean(a / b)
    r = F.job(((1.4, 1.4, .5), q, s, True))[1]
    T.update(keep)
    return j, r, share, mean


if __name__ == "__main__":
    assert C.COSTLIM
    C.R.load()
    F.V = C.arms()[C.FP][1]
    P, T = N._P, {k: np.array(N._P["t"]["full"][k], float) for k in ("pts", "S")}
    yr = np.asarray(P["ent"]).astype("int64").astype("datetime64[m]").astype("datetime64[Y]").astype(int) + 1970
    ok = (yr >= 2016) & (yr <= 2026) & np.isfinite(T["pts"])
    R, Y = (T["pts"] / T["S"])[ok], yr[ok]
    win = R > 0
    print(f"history: {len(R)} trades, {win.mean():.1%} win, average win {R[win].mean():.2f} stops, average loss {R[~win].mean():.2f}")
    print("by year: " + " | ".join(f"{y} {win[Y == y].mean():.0%}" for y in range(2016, 2027)))
    for k in (60, 125, 250):
        x = np.convolve(win, np.ones(k) / k, "valid")
        print(f"worst stretch of {k} trades: {x.min():.1%} win, below 10%: {np.mean(x < .1):.1%} of all stretches")
    b = -R[~win].mean() / (R[win].mean() - R[~win].mean())
    print(f"break-even win rate before costs, same win and loss sizes: {b:.1%}")
    with mp.get_context("fork").Pool(4) as p:
        r = list(p.imap_unordered(job, [(x, q, s) for x in RATES for q in N.POOLS for s in range(2061, 2064)]))
    for x in RATES:
        for q in N.POOLS:
            m = [z for z in r if z[0][0] == x and z[0][1] == q]
            o = np.concatenate([z[1] for z in m])
            print(f"{'plan' if x is None else f'{x:.1%}':6s} {q} wins {np.mean([z[2] for z in m]):.1%}, {np.mean([z[3] for z in m]):+.3f} stops a trade | $154: payout {o[:, 1].mean():.1%}, after a year {o[:, 3].mean():6,.0f} | long run {o[:, 0].mean():6,.0f} a year")
