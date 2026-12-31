"""How big the wins are (description). COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.winsizes_20261231"""
import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

G = Q.G = Q.A.G = init()
Q.N = Q.A.N = G.N
Q.A.T, Q.A.C = G.T, G.C
b = Q.prepare()
r = (b[:, 2] - Q.N._P["FRAC"] * b[:, 1]) / b[:, 0]                      # in stops, after costs, raw prices (no haircut)
yr = np.array([int(str(x)[:4]) for x in Q.N._P["real"].day])
print("results in stops after costs; 1 stop = $140 on $10K at 1.4%")
for g, m in (("all mornings", yr >= 2016), ("clean mornings", (yr >= 2016) & (b[:, 6] > 0))):
    for p, w in (("2016-26", m), ("2016-23", m & (yr < 2024)), ("2024-26", m & (yr >= 2024))):
        x = r[w]
        v = x[x > 0]
        print(f"\n{g} {p}: {len(x)} trades, winners {len(v)} = {len(v) / len(x):.1%}, average win {v.mean():.2f}, median {np.median(v):.2f}, average loss {x[x <= 0].mean():.2f}, average trade {x.mean():+.3f}")
        for lo, hi in ((0, 1), (1, 3), (3, 5), (5, 7.5), (7.5, 99)):
            k = (v > lo) & (v <= hi)
            print(f"  win {lo} to {hi} stops: {k.sum()} = {k.mean():.0%} of wins, {k.sum() / len(x):.1%} of trades, {v[k].sum() / v.sum():.0%} of the money won")
        full = b[w, 2] >= 7.99 * b[w, 0]
        print(f"  reached the 8-stop target: {full.sum()} = {full.sum() / len(v):.0%} of wins")
