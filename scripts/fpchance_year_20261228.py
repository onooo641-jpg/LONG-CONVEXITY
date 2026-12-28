"""FPCHANCE, information: long-run profit a year without the $154 limit (every failed account bought again). COSTLIM=1 uv run python -u -m scripts.fpchance_year_20261228"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N = C.N
x = C.sub(C.gen_fp(), "(a.cf if funded else a.cc) and p[\"eff\"][i] < (a.cf if funded else a.cc)", "(a.cf if funded else W.cc(a, t0)) and p[\"eff\"][i] < (a.cf if funded else W.cc(a, t0))")
exec(x, N.__dict__)
C.World.cc = lambda self, a, t0: 0. if self.first and self.paid < np.inf else a.cc
C.World.first = False
A = {"table (challenge 1.7%)": (.017, 0.), "A every morning 1.4%": (.014, 0.), "B clean only 1.4%": (.014, .5), "C clean to 1st payout": (.014, .5)}


def job(j):
    k, q, s = j
    a = V if k.startswith("table") else replace(V, er=A[k][0], rf00=.014, cc=A[k][1])
    out = []
    for p in N.paths(q, s):
        w = C.World(p, None, a, "66", None)
        w.first = k.startswith("C")
        e = w.run()
        v, d = np.array([y for _, y in e[0]]), np.array([(m - e[2]) // N.DAY for m, _ in e[0]])
        z = np.flatnonzero(np.cumsum(v) < -154.5)
        v, d = (v[:z[0]], d[:z[0]]) if len(z) else (v, d)
        g = np.flatnonzero(v > 0)
        out.append((*N.stats(e), len(g) > 0, d[g[0]] if len(g) else np.nan, v[d <= 365].sum()))
    return j, np.array(out, float)


if __name__ == "__main__":
    assert C.COSTLIM
    C.R.load()
    SS = range(2021, 2027) if ARGS else range(871, 877)
    V = C.arms()[C.FP][1]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(k, q, s) for k in A for q in N.POOLS for s in SS]))
    for q in N.POOLS:
        for k in A:
            o = np.concatenate([r[k, q, s] for s in SS])
            print(f"{q} {k:24s} {o[:, 0].mean():6,.0f}/yr | first money day {N.med(o[:, 2]):3.0f} | own cash {N.med(o[:, 3]):4.0f} / bad {N.med(o[:, 3], .95):4.0f} | fees {o[:, 5].mean():5,.0f}/yr | first 365 days average {o[:, 4].mean():6,.0f} | with $154: payout {o[:, -3].mean():.1%} day {np.nanmedian(o[:, -2]):.0f}, after a year {o[:, -1].mean():6,.0f}")
