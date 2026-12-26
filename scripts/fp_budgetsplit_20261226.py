"""What costs the profit: the 1.4% file or the $154 stop? FundingPips $10K, slow, edge 66 (description only): COSTLIM=1 uv run python -m scripts.fp_budgetsplit_20261226"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfdrelay_20261226 as C

N, CAPS, SS = C.N, (154.5, 222.5, 290.5, 1e9), range(1611, 1615)


def job(j):
    q, s, er = j
    a, out = replace(V, er=er), []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, None, a, "66", None).run()
        X, D = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        row = []
        for cap in CAPS:
            stop = np.flatnonzero(np.cumsum(X) < -cap)
            x, d = (X[:stop[0]], D[:stop[0]]) if len(stop) else (X, D)
            w = np.flatnonzero(x > 0)
            row.append((len(w) > 0, d[w[0]] if len(w) else np.nan, x[d <= 365].sum()))
        out.append(row)
    return j, np.array(out, float)


C.R.load()
V = C.arms()[C.FP][1]
with mp.get_context("fork").Pool(4) as p:
    r = dict(p.imap_unordered(job, [(q, s, e) for q in N.POOLS for s in SS for e in (.014, .017)]))
for q in N.POOLS:
    for k, cap in enumerate(CAPS):
        for e in (.017, .014):
            o = np.concatenate([r[(q, s, e)] for s in SS])[:, k]
            g = o[:, 0] > 0
            print(f"{q} budget {'open' if cap > 1e6 else f'${cap:.0f}':5s} {e:.1%} | payout {g.mean():4.0%}, typical day {np.nanmedian(o[:, 1]):3.0f} | year 1 average ${o[:, 2].mean():6,.0f} | only those with a payout: average ${o[g, 2].mean():6,.0f}, typical ${np.median(o[g, 2]):6,.0f} | without: ${o[~g, 2].mean() if (~g).any() else 0:5,.0f}")
