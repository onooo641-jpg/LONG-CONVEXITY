"""Description, no test: what evenings without the bot (PC off, no internet) cost in plan C's first year
SOCKET=.. python3 -I scripts/simrun.py scripts.missed_20261231"""
import multiprocessing as mp
import random

import numpy as np

import scripts.nextbig_20261231 as B

A = B.A
SHARE = (0., .05, .1, .2, .3)


def job(j):
    q, sd, n = j
    out = []
    for k, p in enumerate(B.T.paths_y(q, sd, n, A.WEEKS)):
        r = random.Random(1000 * sd + k)
        u = [r.random() for _ in p]
        out.append([B.money(B.G.first(B.G.FP, [x for x, y in zip(p, u) if y >= m], "66", False, A.never)[0]) for m in SHARE])
    return j, np.array(out, float)


if __name__ == "__main__":
    B.setup()
    J = [(q, s, 500) for q in B.N.POOLS for s in range(3049, 3053)]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(w.imap_unordered(job, J, chunksize=1))
    for q in B.N.POOLS:
        v = np.concatenate([r[j] for j in J if j[0] == q])
        b = v[:, 0]
        for i, m in enumerate(SHARE):
            y = v[:, i]
            d = np.where(y[:, 1] < 365, y[:, 1], np.nan)
            print(f"{q} evenings missed {m:4.0%}: {B.line(y)} | average {y[:, 0].mean() / b[:, 0].mean() - 1:+.1%}, typical {np.median(y[:, 0]) / np.median(b[:, 0]) - 1:+.1%}, typical day if paid {np.nanmedian(d):.0f}, paid {100 * (np.mean(y[:, 1] < 365) - np.mean(b[:, 1] < 365)):+.1f} points")
