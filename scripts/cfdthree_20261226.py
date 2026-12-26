"""CFDTHREE (docs/PREREG_CFDTHREE_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdthree_20261226 check | s1 | s2 mode,er,rf ..."""
import inspect
import itertools
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, X, sub = C.N, C.X, C.sub
ALW = [False]
s = sub(inspect.getsource(N.run), "def run(", "def run_3(")
s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
s = sub(s, "            elif not first_chain or three:\n", "            elif ALW[0] and first_chain and three and t1 < paid:\n                pass\n            elif not first_chain or three:\n")
s = sub(s, "            er = a.er3 if three else a.er\n", "            er = (a.first3 if ALW[0] and first_chain and three else a.er3) if three else a.er\n")
N.__dict__["ALW"] = ALW
exec(s, N.__dict__)


def job(j):
    g, z, e, q, sd = j
    a = C.ends(None, V, z)
    ALW[0] = bool(g) and g[0] == "always"
    if g:
        a = replace(a, first3=g[1], rf00=g[2])
    return j, np.array([N.stats(N.run_3(p, a, e)) for p in N.paths(q, sd)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} mean {o[:, 3].mean():4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | first {np.nanmedian(o[:, 6]):4.0f}"

if __name__ == "__main__":
    C.R.load()
    V = C.arms()[C.FP][1]
    if ARGS[0] == "check":
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                assert np.allclose(N.stats(C.World(p, None, V, "66", None).run()), N.stats(N.run_3(p, V, "66")), equal_nan=True)
        print("arms off equals the plan on 80 histories; prices", N.FEE2, N.FEE3)
    if ARGS[0] == "s1":
        G = list(itertools.product(("once", "always"), (.02, .022, .024, .026), (.014, .017, .02, .024)))
        r = many([(g, 0, "66", "16-23", x) for g in [None] + G for x in (1491, 1492)])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in (1491, 1492)])
        o, ok = al(None), []
        print("plan".ljust(26), show(o))
        for g in G:
            w = al(g)
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(f"{g[0]} {g[1]:.1%} funded {g[2]:.1%}".ljust(26), show(w), "|", f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {day(w) - day(o):+.1f} days", bad or "not worse")
            if not bad and day(w) - day(o) <= -3:
                ok.append((day(w), g))
        print("PICK", min(ok)[1] if ok else "none")
    if ARGS[0] == "s2":
        for x in ARGS[1:]:
            m, a, b = x.split(",")
            g, SS, fail = (m, float(a), float(b)), range(1501, 1505), []
            r = many([(k, z, e, q, y) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for y in SS])
            for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
                o, w = (np.concatenate([r[(k, z, e, q, y)] for y in SS]) for k in (None, g))
                gain, dd = w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o)
                bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["days"] if dd > -3 else [])) if e == "66" else ["profit"] if gain < -.01 else []
                fail += bad
                print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} {dd:+.1f} days", bad or "ok")
            print(g, "FAIL" if fail else "PASS", sorted(set(fail)), flush=True)
