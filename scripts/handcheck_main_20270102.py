import multiprocessing as mp
import numpy as np
from dataclasses import replace
import scripts.finestop_20261231 as F
Q = F.Q
def job(j):
    q, n3, s = j
    Q.use(*F.TAB["now", "66"])
    G, N = Q.G, Q.N
    exec(Q.A.T.x, N.__dict__)
    a = G.T.V[G.C.FP]
    G.T.V[G.C.FP] = (a[0], replace(a[1], n3=n3))
    r = np.array([Q.A.totals(*G.first(G.FP, p, "66", False, Q.A.never)[::2], 154.5) for p in G.T.paths_y(q, s, 1000, Q.A.WEEKS)], float)
    G.T.V[G.C.FP] = a
    return j, r
F.setup()
with mp.get_context("fork").Pool(4) as P:
    r = dict(P.imap_unordered(job, [(q, n, s) for q in Q.N.POOLS for n in (8, 1e9) for s in range(3317, 3321)], chunksize=1))
for q in Q.N.POOLS:
    for n in (8, 1e9):
        x = np.concatenate([r[q, n, s] for s in range(3317, 3321)])
        ok = x[:, 1] <= 365
        print(q, "main simulator", "with" if n == 8 else "without", f"the $111 account: first year average {x[:, 0].mean():,.0f} (typical {np.median(x[:, 0]):,.0f}), paid {ok.mean():.1%}, typical day {np.median(x[ok, 1]):.0f}, below zero {(x[:, 0] < 0).mean():.1%}")
