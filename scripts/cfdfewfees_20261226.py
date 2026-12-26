"""CFDFEWFEES (docs/PREREG_CFDFEWFEES_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdfewfees_20261226 check | s1 | s2 SIZE,L"""
import itertools
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdbest_20261226 as B

C, N, X, sub = B.C, B.N, B.X, B.sub
B.TG = (1, 1.5, 2, 3, 4, 5, 6, 8)
s = sub(B.SRC, "def run_o(", "def run_f(")
s = sub(s, "        on = OPT[0] and first_chain and t0 <= paid\n", "        on = OPT[0] and not funded and not three\n")
s = sub(s, "            if not (OPT[0] and first_chain and t0 <= paid) and bal - base", "            if bal - base")
exec(s, N.__dict__)


def solve(g):
    rk, L = g
    acts = [(0., 8)] + [(rk, t) for t in B.TG]
    B.ACT[:] = acts
    R, w = B.tables()
    P, fl, tp = R["c"]
    G, v0, V = B.GRID, 40., np.full(len(B.GRID), 40.)
    for it in range(3000):
        q = P @ V.astype(np.float32) + fl * (v0 + L * .9)
        V = 1.4 + w[0] * q[0].min(0) + w[1] * q[1].min(0)
        n = float(np.interp(0., G, V))
        if it > 60 and abs(n - v0) < 1e-4:
            break
        v0 = n
    return g, (acts, q.argmin(1), v0, it)


def act(funded, bal, K, clean, due, t0):
    acts, k = B.OPT[0][:2]
    b = int(np.clip(np.floor((bal / K - B.LO) / B.H + 1e-6), 0, len(B.GRID) - 1))
    return acts[k[clean][b]]


def job(j):
    g, z, e, q, sd = j
    N.__dict__["act"] = act
    B.OPT[0] = POL.get(g)
    return j, np.array([N.stats(N.run_f(p, C.ends(None, B.V, z), e)) for p in N.paths(q, sd)])


def many(f, jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, jobs, chunksize=1))


day = B.day
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} mean {o[:, 3].mean():4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | fees/yr {o[:, 5].mean():4.0f}"


def policy(o):
    f = lambda c, b: (lambda a: "skip" if not a[0] else f"{a[1]:g}")(o[0][o[1][c][int(round((b - B.LO) / B.H))]])
    return "target clean/messy: " + ", ".join(f"{b:+.0%} {f(1, b)}/{f(0, b)}" for b in (-.1, -.07, -.04, -.017, 0, .02, .04, .06, .08, .1))


if __name__ == "__main__":
    C.R.load()
    B.V, POL = C.arms()[C.FP][1], {}
    if ARGS[0] == "check":
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                assert np.allclose(N.stats(C.World(p, None, B.V, "66", None).run()), N.stats(N.run_f(p, B.V, "66")), equal_nan=True)
        print("rule off equals the plan on 80 histories")
    if ARGS[0] == "s1":
        G, SS = list(itertools.product((.012, .014, .0155, .017), (6, 15, 40))), (1541, 1542, 1543)
        POL = many(solve, G)
        r = many(job, [(g, 0, "66", "16-23", x) for g in [None] + G for x in SS])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in SS])
        o, ok = al(None), []
        print("plan".ljust(14), show(o))
        for g in G:
            w = al(g)
            cut = w[:, 3].mean() / o[:, 3].mean() - 1
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(f"{g[0]:.2%} L {g[1]}".ljust(14), show(w), "|", f"profit {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} cash {cut:+.1%} {day(w) - day(o):+.1f} days", bad or "not worse")
            print("              ", policy(POL[g]))
            ok += [(w[:, 3].mean(), g)] if not bad and cut <= -.05 else []
        print("PICK", min(ok)[1] if ok else "none")
    if ARGS[0] == "s2":
        a, b = ARGS[1].split(",")
        g, SS, fail = (float(a), int(b)), range(1551, 1555), []
        POL = dict([solve(g)])
        r = many(job, [(k, z, e, q, y) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for y in SS])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, z, e, q, y)] for y in SS]) for k in (None, g))
            gain, cut = w[:, 0].mean() / o[:, 0].mean() - 1, w[:, 3].mean() / o[:, 3].mean() - 1
            bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["cash"] if cut >= 0 else [])) if e == "66" else ["profit"] if gain < -.01 else []
            fail += bad
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} cash {cut:+.1%} {day(w) - day(o):+.1f} days", bad or "ok")
        print(g, "FAIL" if fail else "PASS", sorted(set(fail)))
