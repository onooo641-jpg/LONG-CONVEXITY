"""YEARS (a description): average result of the bot's trade after costs, in stops, per year. uv run python scripts/years_20270102.py FILE   (FILE from handcheck_20270102 dump)"""
import sys

import numpy as np

T = dict(np.load(sys.argv[1]))
r = (T["pts"] - float(T["cost"]) * T["px"]) / T["S"]
y = T["day"].astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970
k = {"clean": T["clean"], "messy": ~T["clean"], "every": np.ones(len(r), bool)}
print("year " + " ".join(f"{n:>8} trades  win%" for n in k))
for v in np.unique(y):
    print(v, " ".join(f"{r[c & (y == v)].mean():+8.3f} {(c & (y == v)).sum():6d} {(T['pts'][c & (y == v)] > 0).mean():5.0%}" for c in k.values()))
for n, c in k.items():
    for a, b in ((2016, 2023), (2024, 2026), (2016, 2026)):
        z = r[c & (y >= a) & (y <= b)]
        print(f"{n} {a}-{b}: {z.mean():+.3f} stops, {len(z)} trades, t {z.mean() / z.std(ddof=1) * len(z) ** .5:.2f}")
