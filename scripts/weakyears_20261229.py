"""Why 2018 and 2020 lost: months, size of the wins, how far the day went after the entry, and whether chance alone explains it (description only).
COSTLIM=1 uv run python -W ignore -m scripts.weakyears_20261229"""
import numpy as np
import pandas as pd

import scripts.sparedays_20261229 as X

X.E.setup()
P = X.N.load()
P = P if "eff" in P else X.N._P
T = P["t"]["full"]                                                          # fills already 1 point worse; FRAC adds the spread
n = len(T["S"])
f = pd.DataFrame({k: np.array(T[k], float) for k in ("S", "px", "pts", "mfe")} | {"m": np.array(P["ent"], float)[:n], "eff": np.array(P["eff"], float)[:n]}).dropna()
f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
f = f[f.d >= "2016"].sort_values("d")
f["R"], f["net"], f["best"], f["y"] = f.pts / f.S, (f.pts - P["FRAC"] * f.px) / f.S, f.mfe / f.S, f.d.dt.year
for y, g in f.groupby("y"):
    w = g.R[g.R > 0]
    print(f"{y} | n {len(g)} | win {np.mean(g.R > 0):5.1%} | average win {w.mean():.2f} | reached the target {np.mean(g.R > 7.5):5.1%} | got 3 stops ahead at some point {np.mean(g.best >= 3):5.1%} | after costs {g.net.sum():+6.1f} | clean {g.net[g.eff >= .5].sum():+6.1f} messy {g.net[g.eff < .5].sum():+6.1f}")
for y in (2018, 2020):
    q = f[f.y == y].groupby(f.d.dt.month)
    print(y, "by month:", ", ".join(f"{m} {(g.R > 0).sum()}/{len(g)} {g.net.sum():+.1f}" for m, g in q))
    g = f[f.y == y]; k = b = 0; s = e = None
    for d, r in zip(g.d, g.R):
        k, s = (0, None) if r > 0 else (k + 1, s or d)
        if k > b: b, e = k, (s.date(), d.date())
    print(y, "longest losing run", b, e)
r = np.random.default_rng(1)
z = r.choice(f.net.to_numpy(), (200000, 256)).sum(1)
print(f"chance: a year of 256 random trades from all years: mean {z.mean():+.1f}, spread (sd) {z.std():.1f}, below 0 {np.mean(z < 0):.1%}, below -14.8 {np.mean(z < -14.8):.1%}")
c = r.binomial(11, np.mean(z < 0), 200000)
print(f"losing years expected in 11: {11 * np.mean(z < 0):.1f}; two or more {np.mean(c >= 2):.0%}")
