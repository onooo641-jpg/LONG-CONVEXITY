"""CFDSTEP3, information: the grow-after-a-year rule with Jx's 1.4% challenge file (no limit on tries). COSTLIM=1 uv run python -u -m scripts.cfdstep3_yours_20261227"""
from dataclasses import replace

import numpy as np

import scripts.cfdstep3_20261227 as G

G.ARGS[:] = ["x"]
G.R.load()
G.T.V = G.C.arms()
G.T.V[G.FP] = (None, replace(G.T.V[G.FP][1], er=.014))
G.T.B = G.T.big()
SS = range(1821, 1825)
r = G.many([((a, q, s), G.FP, a, 0, "66", q, s, "") for a in (None, "Y8") for q in G.N.POOLS for s in SS])
for q in G.N.POOLS:
    o, w = (np.concatenate([r[a, q, s] for s in SS]) for a in (None, "Y8"))
    print(f"{q} 1.4% plan  {G.show(o)}\n{q} then grow {G.show(w)} | {G.tail(o, w)} {G.judge(o, w) or 'not worse'}")
