"""PAYROUTE (docs/PREREG_PAYROUTE_20261230.md): what a cheaper and a faster payout route is worth in the first year, all eleven $10K accounts (description only)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.payroute_20261230"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init

ARMS = (("as counted: $10 + 2%, slowest", (10., .02), False), ("$5 + 1%", (5., .01), False), ("no cost", (0., 0.), False), ("quickest arrival", (10., .02), True), ("$5 + 1% and quickest", (5., .01), True))


def job(j):
    n, k, q, s = j
    _, cost, fast = ARMS[k]
    G, FP = A.G, A.G.FP
    old = A.T.V[A.C.FP], G.X.firm
    G.R.XFER = A.N.XFER = cost
    if fast:
        A.T.V[A.C.FP] = (old[0][0], replace(old[0][1], arrive=A.N.QUICK["arrive"]))
        G.X.firm = lambda v, **kw: old[1](v, **{**kw, "arrive": (v.arrive[1],) * 2})
    r = np.array([A.totals(*(G.first(FP, p, "66", False, A.never)[::2] if n == FP else A.life(n, "B", p)), OWN[n]) for p in A.T.paths_y(q, s, 500, A.WEEKS)], float)
    A.T.V[A.C.FP], G.X.firm = old
    return j, r


if __name__ == "__main__":
    G = A.G = init()
    N = A.N = G.N
    A.T, A.C = G.T, G.C
    names = [G.FP] + [n for n in G.W if n != G.FP]
    OWN = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in names}
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, [(n, k, q, s) for n in names for k in range(len(ARMS)) for q in N.POOLS for s in range(2791, 2795)], chunksize=1))
    for n in names:
        a = {q: G.T.V[G.C.FP][1].arrive for q in N.POOLS} if n == G.FP else None
        print(f"\n## {n}: money there {G.T.V[G.C.FP][1].arrive if n == G.FP else G.W[n][0].arrive[0]} working days after approval at the slowest, {N.QUICK['arrive'] if n == G.FP else G.W[n][0].arrive[1]} at the quickest")
        o = {q: np.concatenate([r[n, 0, q, s] for s in range(2791, 2795)]) for q in N.POOLS}
        for k, (w, _, _) in enumerate(ARMS):
            x = {q: np.concatenate([r[n, k, q, s] for s in range(2791, 2795)]) for q in N.POOLS}
            f = lambda g: " / ".join(g(q) for q in N.POOLS)
            day = lambda q: np.median(x[q][x[q][:, 1] < 730, 1])
            print(f"   {w:30s} first year {f(lambda q: f'{x[q][:, 0].mean():,.0f}')} ({f(lambda q: f'{x[q][:, 0].mean() / o[q][:, 0].mean() - 1:+.1%}')}) | typical payout day {f(lambda q: f'{day(q):.0f}')} | within a year {f(lambda q: f'{np.mean(x[q][:, 1] < 365):.0%}')} | below zero {f(lambda q: f'{np.mean(x[q][:, 0] < 0):.0%}')}")
