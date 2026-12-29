"""Description only: why the plan's 2026 row is weak. Every year cut off at 28 October like 2026, and 2026 by start month and by month of clean mornings.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.plan2026_20261229"""
import datetime as dt
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.planyears_20261229 as Y

N, T = Y.N, Y.T


def job(y):
    out = []
    for w, p in Y.real_paths(y):
        if w.month > 6:
            continue
        left = (dt.date(y, 10, 28) - w).days
        v, d, k = T.money(T.one(T.C.FP, None, None, 0, p), 154.5)
        got = len(k) > 0 and d[k[0]] <= left
        out.append((w.month, got, v[d <= left].sum(), len(k) == 0 or d[k[0]] > left and v[d <= left].sum() < -140))
    return y, np.array(out, float)


if __name__ == "__main__":
    Y.K10.V = Y.K10.setup()
    r = dict(mp.get_context("fork").Pool(4).imap_unordered(job, range(2016, 2027)))
    print("starts January to June, money and payouts counted until 28 October of the same year")
    for y, x in sorted(r.items()):
        print(f"{y} | {len(x)} starts | payout {x[:, 1].mean():4.0%} | average {x[:, 2].mean():+6,.0f}")
    x = r[2026]
    for m in range(1, 7):
        z = x[x[:, 0] == m]
        print(f"2026 started in month {m}: {len(z)} starts | payout {z[:, 1].mean():4.0%} | average by 28 October {z[:, 2].mean():+6,.0f}")
    p = N.load()
    t = p["t"]["full"]
    n = len(t["S"])
    f = pd.DataFrame({k: np.array(t[k], float) for k in ("S", "px", "pts")} | {"m": np.array(p["ent"], float)[:n], "eff": np.array(p["eff"], float)[:n]}).dropna()
    f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
    f["net"] = (f.pts - p["FRAC"] * f.px) / f.S
    f = f[(f.d >= "2026") & (f.eff >= .5)].sort_values("d")
    for m, g in f.groupby(f.d.dt.month):
        print(f"2026 clean mornings, month {m:2d}: {(g.pts > 0).sum()} of {len(g)} won, {g.net.sum():+.1f} stops")
