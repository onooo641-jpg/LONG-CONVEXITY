"""CFD154B (docs/PREREG_CFD154B_20261226.md): COSTLIM=1 uv run python -m scripts.fp_budget154b_20261226 a | b | s2 ER,RF | near"""
import itertools
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, CAP, BASE = C.N, 154.5, (.014, .014)


def job(j):
    q, s, z, e, n, g = j
    F, a = V[n]
    if F is None:
        a = replace(a, er=g[0], rf00=g[1])
    else:
        a = replace(a, er=a.er * g, tab=tuple(tuple(x * g for x in t) for t in a.tab))
    a, out = C.ends(F, a, z), []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, F, a, e, None).run()
        x, d = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        stop = np.flatnonzero(np.cumsum(x) < -CAP)
        x, d = (x[:stop[0]], d[:stop[0]]) if len(stop) else (x, d)
        w = np.flatnonzero(x > 0)
        out.append((len(w) > 0, d[w[0]] if len(w) else np.nan, x[w[0]] if len(w) else np.nan, x[d <= 365].sum()))
    return j, np.array(out, float)


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


show = lambda o: f"payout {o[:, 0].mean():5.1%} | by day 60 {np.mean(o[:, 1] <= 60):4.0%}, 90 {np.mean(o[:, 1] <= 90):4.0%} | typical day {np.nanmedian(o[:, 1]):3.0f}, ${np.nanmedian(o[:, 2]):4.0f} | year 1 average ${o[:, 3].mean():6,.0f}, typical ${np.median(o[:, 3]):6,.0f}, below zero {np.mean(o[:, 3] < 0):4.0%}"
lab = lambda n, g: f"FundingPips {g[0]:.1%} / {g[1]:.1%}" if n == C.FP else f"{n} x{g:g}"

if __name__ == "__main__":
    C.R.load()
    V = C.arms()
    if ARGS[0] in "ab":
        G = [(C.FP, BASE)] + ([(C.FP, g) for g in itertools.product((.012, .013, .014, .015), (.008, .011, .014, .017)) if g != BASE] if ARGS[0] == "a" else [(n, g) for n in V if n != C.FP for g in (1., .8)])
        r = many([(q, s, 0, "66", *g) for g in G for q in N.POOLS for s in (1591, 1592)])
        al = lambda g, q: np.concatenate([r[(q, s, 0, "66", *g)] for s in (1591, 1592)])
        ok = []
        for g in G:
            c = [(al(g, q), al(G[0], q)) for q in N.POOLS]
            good = all(x[:, 3].mean() >= o[:, 3].mean() and x[:, 0].mean() >= o[:, 0].mean() for x, o in c)
            for q, (x, _) in zip(N.POOLS, c):
                print(f"{lab(*g):32s} {q} {show(x)}", "| goes on" if good and g != G[0] else "")
            ok += [(sum(x[:, 3].mean() for x, _ in c), g)] if good and g != G[0] else []
        print("PICK", max(ok)[1] if ok else "none")
    if ARGS[0] == "near":                                                    # description only: $160 lets the $79 firms try twice
        CAP = 160.
        G = [(C.FP, BASE)] + [(n, 1.) for n in V if n.startswith(("AIFO", "WSF", "Audacity"))]
        r = many([(q, s, 0, "66", *g) for g in G for q in N.POOLS for s in (1591, 1592)])
        for g, q in itertools.product(G, N.POOLS):
            print(f"$160 | {lab(*g):32s} {q} {show(np.concatenate([r[(q, s, 0, '66', *g)] for s in (1591, 1592)]))}")
    if ARGS[0] == "s2":
        g, SS, fail = tuple(float(x) for x in ARGS[1].split(",")), range(1601, 1605), []
        r = many([(q, s, z, e, C.FP, k) for k in (BASE, g) for q in N.POOLS for s in SS for z in (0, 1) for e in ("66", "full", "bad")])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(q, s, z, e, C.FP, k)] for s in SS]) for k in (BASE, g))
            bad = w[:, 3].mean() < o[:, 3].mean() or e == "66" and w[:, 0].mean() < o[:, 0].mean()
            fail += [bad]
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), "| FAIL" if bad else "| ok")
        print("RESULT", g, "FAIL" if any(fail) else "PASS")
