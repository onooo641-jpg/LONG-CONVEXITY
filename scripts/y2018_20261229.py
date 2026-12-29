"""Why was 2018 weak: result, win rate and trend share per year and per 2018 quarter (description only). uv run python -W ignore -m scripts.y2018_20261229"""
import numpy as np
import pandas as pd

import scripts.cfdrelay_20261226 as C

C.R.setup()
C.R.load()
P = C.N._P
T = P["t"]["full"]
f = pd.DataFrame({k: np.array(T[k], float) for k in ("S", "px", "pts", "mfe")} | {"m": np.array(P["ent"], float), "eff": np.array(P["eff"], float)}).dropna()
f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
f["R"], f["best"], f["stop_pct"] = f.pts / f.S, f.mfe / f.S, f.S / f.px * 100
f["cost"] = (.000075 + 1 / 29919.25) * f.px / f.S      # as the engine: 0.0075% of price plus 1 point at today's price level
f = f[f.d >= "2016"]
def show(g):
    return pd.DataFrame({"n": g.size(), "win%": g.R.apply(lambda x: (x > 0).mean() * 100).round(1), "sum": g.R.sum().round(1), "target%": g.R.apply(lambda x: (x >= 7.5).mean() * 100).round(1),
                         "avg_win": g.R.apply(lambda x: x[x > 0].mean()).round(2), "clean%": g.eff.apply(lambda x: (x >= .5).mean() * 100).round(0), "stop%price": g.stop_pct.median().round(3), "cost": g.cost.mean().round(3), "after costs": (g.R.sum() - g.cost.sum()).round(1)})
print(show(f.groupby(f.d.dt.year)))
f["net"] = f.R - f.cost
y = f[f.d.dt.year == 2018]
print(show(y.groupby(y.d.dt.quarter)))
print("2018 clean mornings only: win", round((y[y.eff >= .5].R > 0).mean() * 100, 1), "sum", round(y[y.eff >= .5].R.sum(), 1), "| messy: win", round((y[y.eff < .5].R > 0).mean() * 100, 1), "sum", round(y[y.eff < .5].R.sum(), 1))
print("2018 after costs: clean", round(y[y.eff >= .5].net.sum(), 1), "| messy", round(y[y.eff < .5].net.sum(), 1))
