"""Description for docs/PREREG_NEXTTRY_20261230.md, amendment 1: the same two tries with $10 more own money (CMC gives its fee back after a pass; the card fee made the budget a few dollars too small to use it again)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nexttry_ten_20261230"""
import multiprocessing as mp

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init

if __name__ == "__main__":
    G = A.G = init()
    N = A.N = G.N
    A.T, A.C = G.T, G.C
    names = [n for n in G.W if n != G.FP]
    fee = {n: 84. if "FXIFY" in n else G.W[n][0].fee for n in names}
    own = {(n, a): 1.025 * (2 * fee[n] if a == "now" else fee[n] + N.FEE2) + 10.5 for n in names for a in ("now", "B")}
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(A.job, [(n, a, q, False, s, "66", 500, own[n, a]) for n in names for a in ("now", "B") for q in N.POOLS for s in range(2791, 2795)], chunksize=1))
    for n in names:
        for a, w in (("now", "both there"), ("B", "2nd FundingPips")):
            x = {q: np.concatenate([r[n, a, q, False, s, "66", 500, own[n, a]] for s in range(2791, 2795)]) for q in N.POOLS}
            f = lambda g: " / ".join(g(x[q]) for q in N.POOLS)
            print(f"{n:26s} {w:15s} own money ${own[n, a] - .5:.0f} | paid by day 45 {f(lambda y: f'{np.mean(y[:, 1] <= 45):.0%}')} | by day 90 {f(lambda y: f'{np.mean(y[:, 1] <= 90):.0%}')} | within a year {f(lambda y: f'{np.mean(y[:, 1] < 365):.0%}')} | "
                  f"first year {f(lambda y: f'{y[:, 0].mean():,.0f}')} | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.0%}')}")
