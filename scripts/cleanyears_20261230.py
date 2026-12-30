"""Win rate of clean (first-six-minutes move >= half its range) and messy mornings, year by year (description only).
COSTLIM=1 uv run python -W ignore -m scripts.cleanyears_20261230"""
import numpy as np
import pandas as pd

import scripts.sparedays_20261229 as X

X.E.setup()
P = X.N.load()
P = P if "eff" in P else X.N._P
T = P["t"]["full"]                                                          # fills already 1 point worse; FRAC adds the spread
n = len(T["S"])
f = pd.DataFrame({k: np.array(T[k], float) for k in ("S", "px", "pts")} | {"m": np.array(P["ent"], float)[:n], "eff": np.array(P["eff"], float)[:n]}).dropna()
f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
f = f[f.d >= "2016"]
f["R"], f["net"] = f.pts / f.S, (f.pts - P["FRAC"] * f.px) / f.S
q = pd.read_csv("docs/jx_runs/newdays_clean_20261229.csv")
print("last day in the price file", f.d.max().date(), "| extra days file:", list(q.columns), len(q))
f["y"], f["c"] = f.d.dt.year, f.eff >= .5


def show(name, g):
    a, b = g[g.c], g[~g.c]
    print(f"{name} | clean {(a.R > 0).sum():3d} of {len(a):4d} {np.mean(a.R > 0):5.1%} {a.net.sum():+7.1f} | messy {(b.R > 0).sum():3d} of {len(b):4d} {np.mean(b.R > 0):5.1%} {b.net.sum():+7.1f} | clean won more often {np.mean(a.R > 0) > np.mean(b.R > 0)} | clean earned more {a.net.sum() > b.net.sum()}")


for y, g in f.groupby("y"):
    show(y, g)
show("all ", f)
a, b = (f.R > 0)[f.c].to_numpy(float), (f.R > 0)[~f.c].to_numpy(float)
se = np.sqrt(a.var() / len(a) + b.var() / len(b))
r, w, v = np.random.default_rng(1), (f.R > 0).to_numpy(float), f.net.to_numpy()
k = int(f.c.sum())
o = [r.permutation(len(f))[:k] for _ in range(20000)]
gap, net = a.mean() - b.mean(), v[f.c.to_numpy()].mean() - v[~f.c.to_numpy()].mean()
g1 = np.array([w[i].mean() - (w.sum() - w[i].sum()) / (len(w) - k) for i in o])
g2 = np.array([v[i].mean() - (v.sum() - v[i].sum()) / (len(v) - k) for i in o])
print(f"win-rate gap {gap:.1%} (standard error {se:.1%}); random labels give a gap this big {np.mean(g1 >= gap):.2%} | stops per trade gap {net:.3f}; random {np.mean(g2 >= net):.2%}")
