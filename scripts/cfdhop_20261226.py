"""CFDHOP (docs/PREREG_CFDHOP_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdhop_20261226 check | s1 | s2 "firm:M,..." """
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdstep_20261226 as T

C, R, N, X, FP, DAY = T.C, T.R, T.N, T.X, T.FP, T.DAY
SECOND = {"AIFO": "AIFO 2-Step 10K", "Finotive": "Finotive 1-Phase 10K", "Blueberry Prime": "Blueberry Prime 10K", "WSFunded": "WSFunded Ultra 10K"}


def job(j):
    key, n, M, z, e, q, s, com, *first = j
    f = lambda x: (x[0], C.ends(*x, z))
    up = T.B[FP if n is None else SECOND[n]]
    if com:                                                                 # dollars a lot of $1 a point, round trip, as index points
        up = [(F, replace(a, com=com)) for F, a in up]
    out = []
    for p in N.paths(q, s):
        w = T.Step(p, [f(T.V[first[0] if first else FP]), *map(f, up)], e, M)
        ev, req, lo = w.run()
        c = np.cumsum([v for _, v in ev])
        out.append((*N.stats((ev, req, lo)), w.nbig / N._P["YRS"], w.big_days / w.days, (np.maximum.accumulate(c) - c).max(), sum(v for t, v in ev if 365 < (t - lo) // DAY <= 730)))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


line = lambda o: f"{T.show(o)} | year 2 {np.median(o[:, 11]):6,.0f}"

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    T.V, T.B = C.arms(), None
    T.B = T.big()
    if ARGS[0] == "check":                                                  # nothing bigger bought = the present FundingPips account; and never two accounts at once
        for n in SECOND:
            bad = two = 0
            for p in N.paths("16-23", 7, 40):
                rungs = [T.V[FP], *T.B[SECOND[n]]]
                bad += not np.allclose(N.stats(T.Step(p, rungs, "66", None).run()), N.stats(N.run(p, T.V[FP][1])), equal_nan=True) if not C.COSTLIM else not np.allclose(
                    N.stats(T.Step(p, rungs, "66", None).run()), N.stats(C.World(p, None, T.V[FP][1], "66", None).run()), equal_nan=True)
                w = T.Step(p, rungs, "66", 8)
                w.run()
                sold = sum(v < 0 for b in w.b.values() for _, v in b.ev)
            print(n, "different", bad, "of 40 | bigger sizes:", [(F.size, F.fee) for F, _ in T.B[SECOND[n]]], "| purchases in the last history", sold, flush=True)
    G = [(None, None), (None, 8)] + [(n, M) for n in SECOND for M in (4, 8)]
    if ARGS[0] == "s1":
        SS = (441, 442)
        r = many([((*g, s), *g, 0, "66", "16-23", s, 0.) for g in G for s in SS])
        al = lambda g: np.concatenate([r[(*g, s)] for s in SS])
        o, ok = al(G[0]), {}
        for g in G:
            w = al(g)
            bad, up = X.worse(o, w), w[:, 0].mean() / o[:, 0].mean() - 1
            print(f"{'FundingPips' if g[0] is None else 'then ' + g[0]:20s} M={g[1]!s:4s} {line(w)} | {up:+.0%} {bad or 'not worse'} | below always-$10K {np.mean(w[:, 0] < o[:, 0]):.0%}", flush=True)
            if g[0] and not bad and up >= .25:
                ok[g] = up
        print("PICK", ",".join(f"{n}:{M}" for n, M in sorted(ok, key=ok.get, reverse=True)[:2]) or "none")
    if ARGS[0] == "s2":
        SS, P = range(443, 447), [(x.split(":")[0], int(x.split(":")[1])) for x in ARGS[1].split(",")]
        J = [((*g, z, e, q, s), *g, z, e, q, s, 0.) for g in [(None, None), *P] for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS]
        r = many(J)
        al = lambda g, *k: np.concatenate([r[(*g, *k, s)] for s in SS])
        for g in P:
            fail = []
            for z, t in enumerate(("slow", "quick")):
                for q in N.POOLS:
                    o, w = al((None, None), z, "66", q), al(g, z, "66", q)
                    bad, up = X.worse(o, w), w[:, 0].mean() / o[:, 0].mean() - 1
                    print(f"{t:5s} {q} always $10K        {line(o)}\n{t:5s} {q} then {g[0]} M={g[1]}   {line(w)} | {up:+.0%} {bad or 'not worse'} | below always-$10K {np.mean(w[:, 0] < o[:, 0]):.0%}")
                    fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if up < .25 else [])
                    for e in ("full", "bad"):
                        x, y = al((None, None), z, e, q)[:, 0].mean(), al(g, z, e, q)[:, 0].mean()
                        print(f"        edge {e:4s} {x:6,.0f} -> {y:6,.0f}")
                        fail += [f"{t} {q} {e} profit"] if y < x else []
            print(f"RESULT then {g[0]} M={g[1]}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
    if ARGS[0] == "com":                                                    # AIFO's commission is not published: what if it is $5 or $10 a lot
        SS = range(443, 447)
        J = [((c, z, q, s), "AIFO", 4, z, "66", q, s, float(c)) for c in (0, 5, 10) for z in (0,) for q in N.POOLS for s in SS] + [((None, z, q, s), None, None, z, "66", q, s, 0.) for z in (0,) for q in N.POOLS for s in SS]
        r = many(J)
        for q in N.POOLS:
            al = lambda c: np.concatenate([r[c, 0, q, s] for s in SS])
            for c in (None, 0, 5, 10):
                print(f"{q} {'always $10K' if c is None else f'AIFO at ${c} a lot':20s} {line(al(c))} | {X.worse(al(None), al(c)) or 'not worse'}", flush=True)
    if ARGS[0] == "all":                                                    # the same plan from every starting firm
        SS = range(443, 447)
        r = many([((n, M, q, s), "AIFO", M, 0, "66", q, s, 0., n) for n in T.V for M in (None, 4) for q in N.POOLS for s in SS])
        for n in T.V:
            for q in N.POOLS:
                o, w = (np.concatenate([r[n, M, q, s] for s in SS]) for M in (None, 4))
                print(f"{n:24s} {q} always {line(o)}\n{n:24s} {q} AIFO   {line(w)} | {X.worse(o, w) or 'not worse'}", flush=True)
