"""Projection for the owner (description only): the agreed FundingPips plan from 1 January 2027 with $154 at most, to 1 January 2028, 2029 and 2030, after card and
payout fees; with the $10K only, and with the agreed bigger account after one year.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.project_20261229 check | run"""
import datetime as dt
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]
from dataclasses import replace

import numpy as np

import scripts.cfdstep3_20261227 as G3
import scripts.firms10k_20261229 as K10

N, T, R = K10.N, K10.T, K10.R
WEEKS, ENDS = 158, (365, 731, 1096)


def paths(q, seed, n=200):
    """T.paths_y with room for three years"""
    return T.paths_y(q, seed, n, WEEKS)


def grow(p):
    w = G3.Late(p, [(BIG0[0], replace(T.V[T.C.FP][1], er=.014, rf00=.014, cc=.5)), *G3.T.B[T.C.FP]], "66", 8)
    w.after, w.first, w.rule, w.ea = 365, True, None, None
    return w.run()


def job(j):
    arm, q, s = j
    out = []
    for p in paths(q, s):
        e = T.one(T.C.FP, None, None, 0, p) if arm == "10K" else grow(p)
        v, d, k = T.money(([(t, x * (1.025 if FEES and x < 0 else 1.)) for t, x in e[0]], *e[1:]), 154.5)
        out.append((*(v[d < z].sum() for z in ENDS), len(k) > 0, v[d < 731].min(initial=0.), d[k[0]] if len(k) else np.nan))
    return j, np.array(out, float)


if __name__ == "__main__":
    K10.V = K10.setup()
    G3.T.V = G3.C.arms()
    G3.T.B = G3.T.big()
    BIG0 = G3.T.V[T.C.FP]
    T.C.World.first = True                                                  # each account book: clean mornings only until the first payout (T.one sets it itself)
    print("same simulator:", G3.C is T.C)
    FEES = ARGS[0] == "run"
    if ARGS[0] == "check":                                                  # growth switched off must equal the plan; the known first year is 2,829 / 3,907
        for q in N.POOLS:
            bad = 0
            for p in N.paths(q, 5, 30):
                w = G3.Late(p, [(BIG0[0], replace(T.V[T.C.FP][1], er=.014, rf00=.014, cc=.5)), *G3.T.B[T.C.FP]], "66", None)
                w.first, w.rule, w.ea = True, None, None
                bad += not np.allclose(N.stats(w.run()), N.stats(T.one(T.C.FP, None, None, 0, p)), equal_nan=True)
            print(q, "growth off against the plan: different", bad, "of 30")
    p0 = N.load()
    p0["HI"] = (dt.date.fromisoformat(str(p0["LO"])[:10]) + dt.timedelta(1100)).isoformat()
    R.XFER = N.XFER = (10., .02) if FEES else ()
    J = [(a, q, s) for a in ("10K", "grow") for q in N.POOLS for s in (range(2241, 2245) if FEES else (2241,))]
    r = dict(mp.get_context("fork").Pool(4).imap_unordered(job, J, chunksize=1))
    for a in ("10K", "grow"):
        for q in N.POOLS:
            x = np.concatenate([r[j] for j in J if j[:2] == (a, q)])
            print(f"\n{a} {q}: payout {x[:, 3].mean():.0%}, typical day {np.nanmedian(x[:, 5]):.0f}")
            for i, z in enumerate(("1 Jan 2028", "1 Jan 2029", "1 Jan 2030")):
                y = x[:, i]
                b = np.percentile(y, (10, 25, 50, 75, 90))
                print(f"  to {z}: average {y.mean():+8,.0f} | bad {b[0]:+7,.0f} | weak {b[1]:+7,.0f} | middle {b[2]:+7,.0f} | good {b[3]:+7,.0f} | very good {b[4]:+7,.0f} | below zero {np.mean(y < 0):.0%} | with a payout: average {y[x[:, 3] > 0].mean():+,.0f}")
