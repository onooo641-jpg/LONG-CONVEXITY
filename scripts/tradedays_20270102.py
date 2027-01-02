"""TRADEDAYS (a count, nothing is tested): on how many of the 365 days plan C trades
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.tradedays_20270102"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.finestop_20261231 as F

Q = F.Q
DAY = 1440


def logged():
    x = Q.G.E.sub(Q.A.T.x, "        did = True\n", "        did = True\n        LOG.append((t0, funded, tiny, W.paid < np.inf and t0 > W.paid))\n")
    Q.N.__dict__["LOG"] = []
    exec(x, Q.N.__dict__)


def one(p, z):
    """-> trades in the first 365 days, of these before the first payout was asked for, calendar day of the first payout (730 = none), days until the plan stops (365 = runs on)"""
    N, G = Q.N, Q.G
    N.LOG.clear()
    ev, _, lo = G.first(G.FP, p, "66", z, Q.A.never)
    log = [((t - lo) / DAY, f, tiny, later) for t, f, tiny, later in N.LOG]
    s, stop = 0., 365.
    for t, v in ev:
        s += float(v) * (1.025 if v < 0 else 1.)
        if s < -154.5:
            stop = min(365., (t - lo) / DAY)
            break
    y = [x for x in log if x[0] < stop and not x[2]]
    pay = next(((t - lo) / DAY for t, v in ev if v > 0), 730.)
    return len({int(x[0]) for x in y}), sum(not x[3] for x in y), pay if pay <= stop else 730., stop, sum(x[1] for x in y)


def job(j):
    q, z, s, k = j
    Q.use(*F.TAB["now", "66"])
    logged()
    return j, np.array([one(p, z) for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


if __name__ == "__main__":
    F.setup()
    day, clean = pd.to_datetime(pd.Series(Q.N._P["real"].day.values)), np.array(F.TAB["now", "66"][1]) >= .5
    g = pd.DataFrame({"y": day.dt.year, "c": clean}).groupby("y").c.agg(["size", "sum"])
    print("mornings with a trade by the rule / clean ones, per year:", ", ".join(f"{y} {a}/{b}" for y, (a, b) in zip(g.index, g.to_numpy())))
    f = g.loc[2016:2025]
    print(f"average 2016-2025: {f['size'].mean():.0f} mornings a year, {f['sum'].mean():.0f} clean; lowest and highest clean year {f['sum'].min()} / {f['sum'].max()}; last day in the table {day.max().date()}")
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(q, z, s, 500) for q in Q.N.POOLS for z in (False, True) for s in range(3311, 3315)], chunksize=1))
    for q in Q.N.POOLS:
        for z in (False, True):
            y = np.concatenate([r[q, z, s, 500] for s in range(3311, 3315)])
            a, b = y[y[:, 3] >= 365], y[y[:, 3] < 365]
            m = y[:, 2] < 366
            print(f"{q} {'quick' if z else 'slow'}: trading days in the first year: average {y[:, 0].mean():.0f}, typical {np.median(y[:, 0]):.0f}, 8 of 10 between {np.percentile(y[:, 0], 10):.0f} and {np.percentile(y[:, 0], 90):.0f} | plan runs the whole year ({len(a) / len(y):.0%}): typical {np.median(a[:, 0]):.0f} "
                  f"(8 of 10 {np.percentile(a[:, 0], 10):.0f} to {np.percentile(a[:, 0], 90):.0f}) | both tries failed ({len(b) / len(y):.0%}): typical {np.median(b[:, 0]):.0f} trades, stops on day {np.median(b[:, 3]):.0f} | until the first payout is asked for, if it comes: typical {np.median(y[m, 1]):.0f} trades")
