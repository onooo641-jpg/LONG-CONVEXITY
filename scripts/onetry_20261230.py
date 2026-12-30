"""ONETRY (description only, docs/PREREG_MIRROR_20261230.md): what happens to the first $77 try of plan C, in the plan's own simulator at 57% of the edge
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.onetry_20261230"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

from scripts.simready import init


def one(j):
    q, s = j
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5)
    out = []
    for p in T.paths_y(q, s, 1000, 105):
        w = C.World(p, None, b, "66", None); w.first, w.rule, w.ea = True, None, None
        ev = [(t, float(x)) for t, x in w.run()[0]]
        t0, nxt = ev[0][0], next(((t, x) for t, x in ev[1:]), (None, None))
        # next event after the first $77: -67.8 = challenge failed (12% off), -71.6 = funded account failed (7% off), a payout = passed
        out.append((nxt[1] is not None and abs(nxt[1] + 67.76) < .2, nxt[1] is not None and abs(nxt[1] + 71.61) < .2, nxt[1] is not None and nxt[1] > 0, nxt[1] is None))
    return q, np.array(out, float)


if __name__ == "__main__":
    G = init()
    T, C, N = G.T, G.C, G.N
    with mp.get_context("fork").Pool(4) as P:
        r = P.map(one, [(q, s) for q in N.POOLS for s in range(2863, 2867)])
    for q in N.POOLS:
        x = np.concatenate([v for k, v in r if k == q])
        print(q, "first $77 try: challenge failed %.1f%%, passed but failed before a payout %.1f%%, paid %.1f%%, nothing happened in two years %.1f%%, other %.1f%%" % (*(100 * x.mean(0)), 100 * (1 - x.sum(1).mean())))
