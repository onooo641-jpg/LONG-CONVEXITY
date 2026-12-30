"""Own cash of the Blueberry Flex account with and without the 8-stop target, 1,200 histories per period (description only)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.runner_flexcash_20261230 2681 2682 2683 2684 2685 2686"""
import multiprocessing as mp, sys
SD = [int(x) for x in sys.argv[1:]]
sys.argv = ["x"]
import numpy as np
import scripts.runner_20261230 as U
U.prepare()
U.FIRST = True
from dataclasses import dataclass
@dataclass(frozen=True)
class HFirm(U.X.Firm):
    hk: object = None
U.HFirm = HFirm
N, BF = U.N, U.E.BF
def job(j):
    q, sd, new = j
    return j, np.array([N.stats(U.run(BF, p, U.Hook(cap=99) if new else None)) for p in N.paths(q, sd)])
with mp.get_context("fork").Pool(4) as P:
    r = dict(P.imap_unordered(job, [(q, s, n) for q in N.POOLS for s in SD for n in (0, 1)], chunksize=1))
for q in N.POOLS:
    a, b = (np.concatenate([r[q, s, n] for s in SD]) for n in (0, 1))
    f = lambda x: f"average {x[:, 3].mean():.0f}, middle {N.med(x[:, 3]):.0f}, 1 in 20 {N.med(x[:, 3], .95):.0f}"
    d = b[:, 3] - a[:, 3]
    print(q, len(a), "own cash", f(a), "->", f(b), f"| difference {d.mean():+.1f} +- {d.std() / len(d) ** .5:.1f} | profit {a[:, 0].mean():,.0f} -> {b[:, 0].mean():,.0f}, day {N.med(a[:, 2]):.0f} -> {N.med(b[:, 2]):.0f}")
