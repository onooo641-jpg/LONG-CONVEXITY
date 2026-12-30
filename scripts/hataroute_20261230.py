"""HATAROUTE (docs/PREREG_HATAROUTE_20261230.md): the first year with the confirmed USDT-to-ringgit route, all eleven $10K accounts (description only)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.hataroute_20261230"""
import multiprocessing as mp

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init

ARMS = (("as counted: $10 + 2%", (10., .02)), ("Hata, order book: $1 + 1.1%", (1., .011)), ("Hata, both buttons: $1 + 1.8%", (1., .018)), ("order book, firm takes $5", (6., .011)), ("both buttons, firm takes $5", (6., .018)))
SEEDS = range(2791, 2795)


def job(j):
    n, k, q, s = j
    G, FP = A.G, A.G.FP
    G.R.XFER = A.N.XFER = ARMS[k][1]
    return j, np.array([A.totals(*(G.first(FP, p, "66", False, A.never)[::2] if n == FP else A.life(n, "B", p)), OWN[n]) for p in A.T.paths_y(q, s, 500, A.WEEKS)], float)


if __name__ == "__main__":
    G = A.G = init()
    N = A.N = G.N
    A.T, A.C = G.T, G.C
    names = [G.FP] + [n for n in G.W if n != G.FP]
    OWN = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in names}
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, [(n, k, q, s) for n in names for k in range(len(ARMS)) for q in N.POOLS for s in SEEDS], chunksize=1))
    for n in names:
        print(f"\n## {n}")
        o = {q: np.concatenate([r[n, 0, q, s] for s in SEEDS]) for q in N.POOLS}
        for k, (w, _) in enumerate(ARMS):
            x = {q: np.concatenate([r[n, k, q, s] for s in SEEDS]) for q in N.POOLS}
            f = lambda g: " / ".join(g(q) for q in N.POOLS)
            print(f"   {w:32s} first year {f(lambda q: f'{x[q][:, 0].mean():,.0f}')} ({f(lambda q: f'{x[q][:, 0].mean() / o[q][:, 0].mean() - 1:+.1%}')}) | typical {f(lambda q: f'{np.median(x[q][:, 0]):,.0f}')} | payout day {f(lambda q: f'{np.median(x[q][x[q][:, 1] < 730, 1]):.0f}')} | within a year {f(lambda q: f'{np.mean(x[q][:, 1] < 365):.0%}')} | own cash {f(lambda q: f'{x[q][:, 2].mean():.1f}')} | below zero {f(lambda q: f'{np.mean(x[q][:, 0] < 0):.0%}')}")
