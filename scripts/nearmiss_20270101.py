"""How often a few points decide a clean-morning trade (description after trial trade 4). COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nearmiss_20270101"""
import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

G = Q.G = Q.A.G = init()
Q.N = Q.A.N = G.N
Q.A.T, Q.A.C = G.T, G.C
b = Q.prepare()
yr = np.array([int(str(x)[:4]) for x in Q.N._P["real"].day])
clean = (b[:, 6] > 0) & (yr >= 2016)
cost = Q.N._P["FRAC"] * b[:, 1] / b[:, 0]
R = {}
for f in (.95, 1., 1.05):                                                   # the stop line 5% (3 of 60 points) nearer or further, same lots and target
    r = np.full(len(b), np.nan)
    for n in np.flatnonzero(clean):
        o, h, l, c = Q.BARS[:, Q.IX[n]]
        S, (d, _) = .125 * Q.RNG[n], Q.signal(o, h, l, c, 6)
        if np.isfinite(d * o[6]) and d and np.isfinite(o[5] + o[7]):
            r[n] = Q.leg(o, h, l, c, 6, d, f * S, 8 * S, Q.SLIP[n])[0] / S
    R[f] = r - cost
ok = np.isfinite(R[1.])
for p, m in (("2016-23", ok & (yr < 2024)), ("2024-26", ok & (yr >= 2024))):
    w = {f: R[f][m] > 0 for f in R}
    print(f"{p}: {m.sum()} clean trades, {w[1.].sum()} winners | stop line 5% nearer: {(w[1.] & ~w[.95]).sum()} winners lost, average trade {R[.95][m].mean():+.3f} | as tested {R[1.][m].mean():+.3f} | "
          f"5% further: {(~w[1.] & w[1.05]).sum()} losers saved, average trade {R[1.05][m].mean():+.3f}")
