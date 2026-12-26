"""Chance of the first payout for each budget at FundingPips $10K, and when the fees fall due (description only): COSTLIM=1 uv run python -m scripts.fp_budget_20261226"""
import multiprocessing as mp

import numpy as np

import scripts.cfdrelay_20261226 as C

N = C.N


def job(j):
    q, s, off = j
    out = []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, None, V, "66", None).run()
        ev = [(ev[0][0], ev[0][1] * (1 - off))] + ev[1:]
        x, d = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        k = np.flatnonzero(x > 0)[0] if (x > 0).any() else len(x)
        c = -np.cumsum(x)
        out.append((-x[:k].sum(), c.max(), *(max(0, c[d <= n].max()) for n in (0, 30, 60, 90)), *np.pad(d[1:k], (0, 9), constant_values=9999)[:3]))
    return j, np.array(out)


C.R.load()
V = C.arms()[C.FP][1]
with mp.get_context("fork").Pool(4) as p:
    r = dict(p.imap_unordered(job, [(q, s, o) for q in N.POOLS for s in range(1561, 1566) for o in (0, .22)]))
for off in (0, .22):
    for q in N.POOLS:
        o = np.concatenate([r[(q, s, off)] for s in range(1561, 1566)])
        print(f"{q} first fee -{off:.0%} | fees up to the first payout within budget: " + ", ".join(f"${b} {np.mean(o[:, 0] <= b + .5):.0%}" for b in (80, 150, 225, 300, 400, 500, 600, 700)))
        print(f"{'':20s}| most own cash ever used within budget: " + ", ".join(f"${b} {np.mean(o[:, 1] <= b + .5):.0%}" for b in (80, 150, 225, 300, 400, 500, 600, 700)))
        print(f"{'':20s}| own cash used by day 0/30/60/90: typical " + "/".join(f"{np.median(o[:, k]):.0f}" for k in range(2, 6)) + ", 1 in 20 " + "/".join(f"{np.percentile(o[:, k], 95):.0f}" for k in range(2, 6)))
