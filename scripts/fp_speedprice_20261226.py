"""What each day saved costs at FundingPips $10K (description only): COSTLIM=1 uv run python -m scripts.fp_speedprice_20261226"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfddrop_20261226 as K

N, C = K.N, K.C
ARMS = {"plan": (None, .017), "challenge risk 1.8%": (None, .018), "drop at -3% until paid": ((.03, "first"), .017), "both": ((.03, "first"), .018)}


def job(j):
    n, z, q, s = j
    K.DROP[0], er = ARMS[n]
    a = replace(C.ends(None, V, z), er=er)
    return j, np.array([N.stats(N.run_d(p, a, "66")) for p in N.paths(q, s)])


C.R.load()
V = C.arms()[C.FP][1]
with mp.get_context("fork").Pool(4) as p:
    r = dict(p.imap_unordered(job, [(n, z, q, s) for n in ARMS for z in (0, 1) for q in N.POOLS for s in (1461, 1462, 1463)]))
for z in (0, 1):
    for q in N.POOLS:
        for n in ARMS:
            o = np.concatenate([r[(n, z, q, s)] for s in (1461, 1462, 1463)])
            print(("slow", "quick")[z], q, n.ljust(24), K.show(o), "| paid by day", " ".join(f"{d}: {np.mean(o[:, 2] <= d):.0%}" for d in (25, 30, 35, 40, 50, 60, 90)))
