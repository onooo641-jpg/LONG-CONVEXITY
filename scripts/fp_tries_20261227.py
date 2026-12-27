"""TRIES (docs/PREREG_TRIES_20261227.md): COSTLIM=1 uv run python -u -m scripts.fp_tries_20261227"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfdrelay_20261226 as C

N = C.N
PLANS = [("FundingPips, 1 try", C.FP, (60.06,)), ("FundingPips, 2 tries, reset", C.FP, (60.06, 67.76)), ("FundingPips, 2 tries, new account", C.FP, (60.06, 77.)), ("FundingPips, 2 tries, no discount", C.FP, (77., 67.76)),
         *((f"WSFunded, {k} tries", "WSFunded Ultra 10K", (39.5,) * k) for k in (1, 2, 3))]


def job(j):
    n, q, s = j
    F, a = V[n]
    out = []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, F, C.ends(F, a, 0), "66", None).run()
        out.append((np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])))
    return j, out


def row(x, d, fees):
    x, w = x.copy(), np.flatnonzero(x > 0)
    k = np.flatnonzero((x < 0) & (np.arange(len(x)) < (w[0] if len(w) else len(x))))       # fees before the first payout
    x[k[:len(fees)]] = [-f for f in fees[:len(k)]]
    if len(k) > len(fees):
        x, d = x[:k[len(fees)]], d[:k[len(fees)]]
        w = []
    return len(w) > 0, d[w[0]] if len(w) else np.nan, x[w[0]] if len(w) else np.nan, x[d <= 365].sum()


if __name__ == "__main__":
    assert C.COSTLIM
    C.R.load()
    V = C.arms()
    V[C.FP] = (None, replace(V[C.FP][1], er=.014, rf00=.014))
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, q, s) for n in {b for _, b, _ in PLANS} for q in N.POOLS for s in range(1831, 1835)]))
    for name, n, fees in PLANS:
        for q in N.POOLS:
            o = np.array([row(x, d, fees) for s in range(1831, 1835) for x, d in r[n, q, s]], float)
            print(f"{name:34s} ${sum(fees):4.0f} {q} | payout {o[:, 0].mean():5.1%} day {np.nanmedian(o[:, 1]):3.0f}, ${np.nanmedian(o[:, 2]):4.0f} | year 1 average ${o[:, 3].mean():6,.0f}, typical ${np.median(o[:, 3]):6,.0f}, below zero {np.mean(o[:, 3] < 0):4.0%}")
