"""FundingPips $10K: does the weekday of the first evening matter, and what do faster firm times give? Description only, no setting changes. COSTLIM=1 uv run python -m scripts.fp_calendar_20261226"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfdrelay_20261226 as C

N = C.N
T = {"slowest official": {}, "quick": N.QUICK, "1 day each step": dict(wait=2, proc=1, arrive=1)}


def job(j):
    q, t, k, s = j
    a, o = replace(V, **T[t]), []
    for p in N.paths(q, s):
        p = [(i, sh) for i, sh in p if N._P["ent"][i] // N.DAY + sh >= LO + k]
        x = N.stats(C.World(p, None, a, "66", None).run())
        o.append((x[2] - k, x[0]))
    return j, np.array(o)


if __name__ == "__main__":
    C.R.load()
    V = C.arms()[C.FP][1]
    LO = int(np.datetime64(N._P["LO"], "D").astype(int))
    import datetime as dt
    nm = [(dt.date.fromisoformat(str(N._P["LO"])[:10]) + dt.timedelta(k)).strftime("%a") for k in range(7)]
    K = [k for k in range(7) if nm[k] not in ("Sat", "Sun")]
    J = [(q, t, k, s) for q in N.POOLS for t in T for k in (K if t != "1 day each step" else K[:1]) for s in (1431, 1432)]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, J))
    for q in N.POOLS:
        for t in T:
            for k in (K if t != "1 day each step" else K[:1]):
                x = np.concatenate([r[q, t, k, s] for s in (1431, 1432)])
                d = x[:, 0]
                print(f"{q} {t:17s} first evening {nm[k]}: typical day {np.median(d):3.0f}, mean {np.minimum(d, 365).mean():5.1f}, by day 30 {np.mean(d <= 30):.0%}, 45 {np.mean(d <= 45):.0%}, 60 {np.mean(d <= 60):.0%} | {x[:, 1].mean():,.0f}/yr")
