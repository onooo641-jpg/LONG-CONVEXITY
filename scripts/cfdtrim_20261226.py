"""CFDTRIM (docs/PREREG_CFDTRIM_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdtrim_20261226 stage1 | stage2 "account:c:f,..." """
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdhidden2_20261226 as H
from scripts.cfdfair_20261225 import worse

R, N, C = H.R, H.N, H.C
SZ = (1., .94, .88)


def cut(n, c, f):
    F, a = V[n]
    if F is None:
        return F, replace(a, er=a.er * c, er3=a.er3 * c, rf00=a.rf00 * f, rf0=a.rf0 * f, rf1=a.rf1 * f, rf3=a.rf3 * f)
    return F, replace(a, er=a.er * c, tab=tuple(tuple(x * c for x in t) for t in a.tab), rf=a.rf * f)


def job(j):
    n, c, f, z, e, q, s, sl = j
    F, a = cut(n, c, f)
    F, a = C.ends(F, a, z)
    R.STEP, R.SLIP, N.SLIP = 0., sl, sl
    return j, np.array([N.stats(R.run_e(p, F, a, e) if F else N.run_e(p, a, e)) for p in N.paths(q, s)])


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=2))


g = lambda o, w: w[:, 0].mean() / o[:, 0].mean() - 1

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    if ARGS[0] == "stage1":
        SS, V1 = (341, 342), [n for n in V if len(ARGS) < 2 or any(n.startswith(x) for x in ARGS[1].split(","))]
        r = many([(n, c, f, 0, "66", "16-23", s, sl) for n in V1 for c in SZ for f in SZ for s in SS for sl in (0., .2)])
        for n in V1:
            al = lambda c, f, sl: np.concatenate([r[n, c, f, 0, "66", "16-23", s, sl] for s in SS])
            o, ob, best = al(1., 1., 0.), al(1., 1., .2), None
            for c in SZ:
                for f in SZ:
                    if c == f == 1.:
                        continue
                    w, wb = al(c, f, 0.), al(c, f, .2)
                    a, b, bad = g(o, w), g(ob, wb), worse(o, w)
                    ok = not bad and a >= 0 and (a + b) / 2 >= .02
                    print(f"{n:24s} challenge x{c:.2f} funded x{f:.2f} | normal {a:+.1%}, bad stops {b:+.1%} | day {N.med(w[:, 2]):.0f} ({N.med(o[:, 2]):.0f}) cash {N.med(w[:, 3]):.0f} ({N.med(o[:, 3]):.0f}) | {bad or ('ok' if ok else 'too little')}")
                    if ok and (best is None or a + b > best[0]):
                        best = (a + b, c, f)
            print(f"BEST {n}:" + (f"{best[1]}:{best[2]}" if best else " none"), flush=True)
    else:
        SS = eval(ARGS[2]) if len(ARGS) > 2 else range(343, 347)
        for x in ARGS[1].split(","):
            n, c, f = x.split(":")[0], *map(float, x.split(":")[1:])
            J = [(n, a, b, z, e, q, s, sl) for a, b in ((1., 1.), (c, f)) for z in (0, 1) for q in N.POOLS for s in SS for e, sl in (("66", 0.), ("66", .2), ("full", 0.), ("bad", 0.))]
            r, fail, nm, bs = many(J), [], [], []
            for z in (0, 1):
                for q in N.POOLS:
                    al = lambda a, b, e, sl: np.concatenate([r[n, a, b, z, e, q, s, sl] for s in SS])
                    o, w = al(1., 1., "66", 0.), al(c, f, "66", 0.)
                    nm.append(g(o, w)), bs.append(g(al(1., 1., "66", .2), al(c, f, "66", .2)))
                    fail += worse(o, w) + (["profit"] if nm[-1] < 0 else []) + [e for e in ("full", "bad") if al(c, f, e, 0.)[:, 0].mean() < al(1., 1., e, 0.)[:, 0].mean() - .01 * abs(al(1., 1., e, 0.)[:, 0].mean())]
                    print(f"{n} {('slow', 'quick')[z]} {q} now {N.line(o)}\n{n} {('slow', 'quick')[z]} {q} new {N.line(w)} | normal {nm[-1]:+.1%}, bad stops {bs[-1]:+.1%} | {fail}")
            if max(np.mean(nm) / .03, np.mean(bs) / .05) < 1:
                fail.append("gain")
            print(f"RESULT {n} x{c} x{f}: {'PASS' if not fail else 'FAIL'} {fail} | normal {np.mean(nm):+.1%}, bad stops {np.mean(bs):+.1%}", flush=True)
