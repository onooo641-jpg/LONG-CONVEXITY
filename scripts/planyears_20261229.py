"""Description only: the clean mornings per calendar year, and the agreed FundingPips plan ($154 at most) started in every week of every year, on the real weeks in their real order.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.planyears_20261229 years | check"""
import datetime as dt
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]
import numpy as np
import pandas as pd

import scripts.firms10k_20261229 as K10

N, T = K10.N, K10.T
D7 = dt.timedelta(7)


def real_paths(year):
    """(start Monday, path) for every week of the year with 52 more weeks of data after it (2026: whatever is left)"""
    p = N.load()
    lo = dt.date.fromisoformat(p["LO"])
    w0, ws = lo - dt.timedelta(lo.weekday()), sorted(p["ix"])
    out = []
    for w in ws:
        if w.year == year and (w + 52 * D7 <= ws[-1] or year == ws[-1].year):
            out.append((w, [(i, (w0 - w).days) for k in range(53) for i in p["ix"].get(w + k * D7, [])]))
    return out


def job(j):
    kind, y = j
    ps = real_paths(y) if kind == "year" else [(None, p) for p in N.paths(*y)]
    out = []
    for _, p in ps:
        v, d, k = T.money(T.one(T.C.FP, None, None, 0, p), 154.5)
        ok = len(k) > 0 and d[k[0]] <= (365 if kind == "year" else 1e9)
        out.append((ok, d[k[0]] if ok else np.nan, v[k[0]] if ok else np.nan, v[d <= 365].sum()))
    return j, np.array(out, float)


def line(x):
    return f"payout {x[:, 0].mean():5.1%} | typical day {np.nanmedian(x[:, 1]):4.0f} | first payout {np.nanmedian(x[:, 2]):4.0f} | after 12 months: average {x[:, 3].mean():+6,.0f}, middle {np.median(x[:, 3]):+6,.0f}, best {x[:, 3].max():+6,.0f}, worst {x[:, 3].min():+5,.0f}, below zero {np.mean(x[:, 3] < 0):4.0%}"


if __name__ == "__main__":
    K10.V = K10.setup()
    pool = lambda J: dict(mp.get_context("fork").Pool(4).imap_unordered(job, J, chunksize=1))
    if ARGS[0] == "check":                                                  # must give the plan's 70.8% / 2,829 and 88.2% / 3,907
        r = pool([("mix", (q, s)) for q in N.POOLS for s in range(2231, 2235)])
        for q in N.POOLS:
            print(q, line(np.concatenate([r[("mix", (q, s))] for s in range(2231, 2235)])))
        sys.exit()
    p = N.load()
    t = p["t"]["full"]
    n = len(t["S"])
    f = pd.DataFrame({k: np.array(t[k], float) for k in ("S", "px", "pts")} | {"m": np.array(p["ent"], float)[:n], "eff": np.array(p["eff"], float)[:n]}).dropna()
    f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
    f["R"], f["net"] = f.pts / f.S, (f.pts - p["FRAC"] * f.px) / f.S
    f = f[(f.d >= "2016") & (f.eff >= .5)].sort_values("d")
    print("CLEAN MORNINGS, last day", f.d.max().date())
    for y, g in [*f.groupby(f.d.dt.year), ("all", f)]:
        k = b = 0
        for r_ in g.R:
            k = 0 if r_ > 0 else k + 1
            b = max(b, k)
        print(f"{y} | {len(g)} trades | {(g.R > 0).sum()} win {np.mean(g.R > 0):5.1%} | after costs {g.net.sum():+6.1f} stops | longest losing run {b}")
    Y = range(2016, 2027)
    r = pool([("year", y) for y in Y])
    print("THE PLAN, $154 at most, started in every week of the year, 12 months each")
    for y in Y:
        print(y, f"| {len(r[('year', y)]):2d} starts |", line(r[("year", y)]))
    print("2026, starts January to June only, until 28 October |", line(r[("year", 2026)][:sum(w.month <= 6 for w, _ in real_paths(2026))]))
    print("2016-25 |", line(np.concatenate([r[("year", y)] for y in Y if y < 2026])))
