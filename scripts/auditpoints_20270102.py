"""AUDITPOINTS (answers to the outside audit of 2 Jan 2027, nothing is tuned): plan C's first year in the main simulator with one point changed at a time
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.auditpoints_20270102"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
ARMS = {"plan C as on the dashboard": ("66", {}), "without the cut on winners (the rebuilt trades as they are, with stop slippage)": ("full", {}),
        "no news rule at all, bot does not wait": ("66", dict(news=0, nwait=False, L=1)), "news rule, but the bot does not wait the minutes out": ("66", dict(nwait=False)), "14 days start at the first morning's trade, not on the opening day": ("66", dict(now=False))}


def job(j):
    q, arm, s, k = j
    e, ch = ARMS[arm]
    Q.use(*F.TAB["now", e])
    G, N = Q.G, Q.N
    ch = dict(ch)
    exec(Q.G.E.sub(Q.A.T.x, "(old_news[i] and", "(False and") if ch.pop("L", 0) else Q.A.T.x, N.__dict__)
    a0 = G.T.V[G.C.FP]
    G.T.V[G.C.FP] = (a0[0], replace(a0[1], **ch))
    r = np.array([Q.A.totals(*G.first(G.FP, p, "66", False, Q.A.never)[::2], 154.5) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)
    G.T.V[G.C.FP] = a0
    return j, r


if __name__ == "__main__":
    F.setup()
    J = [(q, a, s, 1000) for q in Q.N.POOLS for a in ARMS for s in range(3329, 3333)]
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, J, chunksize=1))
    for q in Q.N.POOLS:
        for a in ARMS:
            m, d, c, _ = np.concatenate([r[q, a, s, 1000] for s in range(3329, 3333)]).T
            ok = d <= 365
            print(f"{q} {a}: first year {m.mean():,.0f} (typical {np.median(m):,.0f}) | paid {ok.mean():.1%}, typical day {np.median(d[ok]):.0f} | below zero {(m < 0).mean():.1%} | highest own cash {c.max():.1f}")
