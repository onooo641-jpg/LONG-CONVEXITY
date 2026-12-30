"""PLANLINE (docs/PREREG_PAYROUTE_20261230.md, part 2, description only): the first year on one fee basis for all eleven $10K accounts, card fee and payout cost counted everywhere
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.planline_20261230"""
import multiprocessing as mp

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init


def job(j):
    n, q, s, k = j
    G, FP = A.G, A.G.FP
    return j, np.array([A.totals(*(G.first(FP, p, "66", False, A.never)[::2] if n == FP else A.life(n, "B", p)), OWN[n]) for p in A.T.paths_y(q, s, k, A.WEEKS)], float)


def line(n, x):
    f = lambda g: " / ".join(g(x[q]) for q in A.N.POOLS)
    print(f"{n:26s} own money ${OWN[n] - .5:.0f} | paid by day 45 {f(lambda y: f'{np.mean(y[:, 1] <= 45):.0%}')} | by day 90 {f(lambda y: f'{np.mean(y[:, 1] <= 90):.0%}')} | within a year {f(lambda y: f'{np.mean(y[:, 1] < 365):.0%}')} | "
          f"first year {f(lambda y: f'{y[:, 0].mean():,.0f}')} (noise {f(lambda y: f'{y[:, 0].std() / len(y) ** .5:.0f}')}) | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.0%}')}")


if __name__ == "__main__":
    G = A.G = init()
    A.N, A.T, A.C = G.N, G.T, G.C
    names = [G.FP] + [n for n in G.W if n != G.FP]
    OWN = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + A.N.FEE2) + 10.5 for n in names}
    old, new = range(2791, 2795), range(2855, 2863)
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, [(G.FP, q, s, 500) for q in A.N.POOLS for s in old] + [(n, q, s, 1000) for n in names for q in A.N.POOLS for s in new], chunksize=1))
    print("## The plan with the dashboard table's random histories (2,000 per market)")
    line(G.FP, {q: np.concatenate([r[G.FP, q, s, 500] for s in old]) for q in A.N.POOLS})
    print("\n## First account at each firm, second one at FundingPips: 8,000 new histories per market")
    for n in names:
        line(n, {q: np.concatenate([r[n, q, s, 1000] for s in new]) for q in A.N.POOLS})
