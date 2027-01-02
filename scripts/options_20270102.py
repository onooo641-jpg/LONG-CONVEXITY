"""OPTIONS (a comparison of plans already tested, nothing is tuned): plan C or every morning until the first payout, with $154, $232 or about $660 of own money
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.options_20270102"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
B = (154.5, 231.8, 660.)


def job(j):
    q, cc, s, k = j
    Q.use(*F.TAB["now", "66"])
    G, N = Q.G, Q.N
    exec(Q.A.T.x, N.__dict__)
    def first(p):
        w = G.Leave(p, None, replace(G.T.V[G.C.FP][1], er=.014, rf00=.014, cc=cc), "66", None)
        w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
        return w.run()
    return j, np.array([[Q.A.totals(ev, lo, b) for b in B] for ev, _, lo in map(first, G.T.paths_y(q, s, k, Q.A.WEEKS))], float)


if __name__ == "__main__":
    F.setup()
    J = [(q, cc, s, 1000) for q in Q.N.POOLS for cc in (.5, 0.) for s in range(3325, 3329)]
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, J, chunksize=1))
    for q in Q.N.POOLS:
        for cc in (.5, 0.):
            x = np.concatenate([r[q, cc, s, 1000] for s in range(3325, 3329)])
            for i, b in enumerate(B):
                m, d, c, two = x[:, i].T
                print(f"{q} {'clean mornings' if cc else 'every morning '} up to ${b:.0f}: first payout by day 30/60/90/120/365 " + "/".join(f"{(d <= t).mean():.0%}" for t in (30, 60, 90, 120, 365)) +
                      f" | first year average {m.mean():,.0f}, typical {np.median(m):,.0f}, below zero {(m < 0).mean():.0%} | own cash average {c.mean():.0f}, 1 in 10 over {np.percentile(c, 90):.0f}, highest {c.max():.0f} | worst 5% of years {np.percentile(m, 5):,.0f} | two years {two.mean():,.0f}")
