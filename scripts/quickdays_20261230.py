"""Description only: plan C (FundingPips $10K, two tries, $154), what each waiting step costs in the first year. The same histories in every line.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.quickdays_20261230 -> docs/jx_runs/quickdays_20261230.txt"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

from scripts.simready import init

SEEDS = range(2731, 2735)
A = {"slow (all slowest)": {}, "opens in 2 days (not 4)": dict(wait=2), "opens in 1 day": dict(wait=1), "payout processed in 2 days (not 3)": dict(proc=2),
     "payout processed in 1 day": dict(proc=1), "money there 3 days after asking (not 5)": dict(arrive=3), "all quickest (2 / 1 / 2)": dict(wait=2, proc=1, arrive=2)}


def one(j):
    k, q, sd = j
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **A[k])
    out = []
    for p in T.paths_y(q, sd, 500, 105):
        w = C.World(p, None, b, "66", None)
        w.first, w.rule, w.ea = True, None, None
        e = w.run()
        e = ([(t, x * (1.025 if x < 0 else 1.)) for t, x in e[0]], *e[1:])
        v, d, g = T.money(e, 154.5)
        out.append((v[d < 365].sum(), d[g[0]] if len(g) else 9999))
    return j, np.array(out, float)


if __name__ == "__main__":
    G = init()
    T, C, N = G.T, G.C, G.N
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(one, [(k, q, s) for k in A for q in N.POOLS for s in SEEDS], chunksize=1))
    for q in N.POOLS:
        o = None
        for k in A:
            x = np.concatenate([r[k, q, s] for s in SEEDS])
            f = x[x[:, 1] < 730, 1]
            o = x if o is None else o
            print(f"{q} {k:42s} first year average {x[:, 0].mean():6,.0f} ({x[:, 0].mean() - o[:, 0].mean():+5.0f}, {x[:, 0].mean() / o[:, 0].mean() - 1:+.1%}) middle {np.median(x[:, 0]):6,.0f} | first payout day {np.median(f):3.0f}, "
                  f"paid by day 60 / 90 / 365: {np.mean(x[:, 1] <= 60):.1%} / {np.mean(x[:, 1] <= 90):.1%} / {np.mean(x[:, 1] <= 365):.1%} | below zero {np.mean(x[:, 0] < 0):.1%}")
