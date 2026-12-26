"""CFDTHREE part B: COSTLIM=1 uv run python -u -m scripts.cfdthreeb_20261226 fit FILE | s1 FILE | s2 FILE L,M ... | info slow|quick | even"""
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdbest_20261226 as B

C, N, X, sub = B.C, B.N, B.X, B.sub
B.RK = (0., .005, .008, .01, .014, .017, .02, .024, .026)
B.ACT[:] = [(0., 8)] + [(r, t) for r in B.RK[1:] for t in B.TG]
B.LIM[0] = .03
s = sub(B.SRC, "def run_o(", "def run_b(")
s = sub(s, "            elif not first_chain or three:\n", "            elif OPT[0] and first_chain and three and t1 < paid:\n                pass\n            elif not first_chain or three:\n")
exec(s, N.__dict__)


def job(j):
    g, z, e, q, sd = j
    a = C.ends(None, B.V, z)
    B.OPT[0], B.CAPX[0] = POL.get(g), 40 / 3 if g else None
    if g:
        a = replace(a, first3=.024)
    return j, np.array([N.stats(N.run_b(p, a, e)) for p in N.paths(q, sd)])


def even(j):
    k, z, q, y = j
    a, out = C.ends(None, B.V, z), []
    B.OPT[0], B.CAPX[0] = k or None, 40 / 3 if k else None
    a = replace(a, first3=.024) if k else a
    for p in N.paths(q, y):
        ev, _, lo = N.run_b(p, a, "66")
        x, d = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        c, w = np.cumsum(x), np.flatnonzero(x > 0)
        e = np.flatnonzero(c > 0)
        out.append((d[e[0]] if len(e) else np.inf, *(x[w[i]] if len(w) > i else np.nan for i in (0, 1)), d[w[1]] if len(w) > 1 else np.inf, *(x[d <= n].sum() for n in (30, 60, 90, 120, 180, 365))))
    return j, np.array(out)


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


def fixed(funded, bal, K, clean, due, t0):
    if not funded:
        return .024, 8
    need = .0108 * K - bal
    return (0., 8) if bal >= .0102 * K else (.008, min(8., need / (.008 * K)))


day, show = B.day, B.show
CASH = {"own cash", "bad-case cash", "mean cash"}

if __name__ == "__main__":
    C.R.load()
    B.V, POL = C.arms()[C.FP][1], {}
    if ARGS[0] == "even":                                                   # day the payouts received first cover all fees paid, and money in hand by day
        N.__dict__["act"] = fixed
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(even, [(k, z, q, y) for k in (0, 1) for z in (0, 1) for q in N.POOLS for y in range(1531, 1535)]))
        for z, q, k in itertools.product((0, 1), N.POOLS, (0, 1)):
            x = np.concatenate([r[(k, z, q, y)] for y in range(1531, 1535)])
            print(q, ("slow", "quick")[z], ("plan ", "fixed")[k], f"fees covered: typical day {N.med(x[:, 0]):3.0f}, 1 in 10 {N.med(x[:, 0], .9):3.0f} | first payout ${np.nanmedian(x[:, 1]):.0f}, second ${np.nanmedian(x[:, 2]):.0f} on day {N.med(x[:, 3]):.0f} | money after fees, average: "
                  + ", ".join(f"day {d} ${v:,.0f}" for d, v in zip((30, 60, 90, 120, 180, 365), x[:, 4:].mean(0))) + f" | losing after a year {np.mean(x[:, 9] < 0):.1%}")
        sys.exit()
    if ARGS[0] == "info":                                                   # info slow|quick
        N.__dict__["act"], POL = fixed, {"fixed": 1}
        z, SS = ("slow", "quick").index(ARGS[1]), range(1531, 1535)
        r = many([(k, z, e, q, y) for k in (None, "fixed") for e in ("66", "full", "bad") for q in N.POOLS for y in SS])
        for q, e in itertools.product(N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, z, e, q, y)] for y in SS]) for k in (None, "fixed"))
            by = lambda x: " ".join(f"{d}:{np.mean(x[:, 2] <= d):.0%}" for d in (30, 40, 50, 60, 90))
            print(q, ARGS[1], e.ljust(4), "plan ", show(o), by(o), "\n".ljust(17), "fixed", show(w), by(w), f"| {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {day(w) - day(o):+.1f} days", X.worse(o, w))
        sys.exit()
    if ARGS[0] == "fit":
        B.CAPX[0] = 40 / 3
        B.TAB[0] = B.tables()
        pickle.dump(B.solves(list(itertools.product((0, 4, 8, 14), (0, 2, 4)))), open(ARGS[1], "wb"))
    else:
        POL = pickle.load(open(ARGS[1], "rb"))
    if ARGS[0] == "s1":
        r = many([(g, 0, "66", "16-23", x) for g in [None, *POL] for x in (1511, 1512)])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in (1511, 1512)])
        o, ok, pay = al(None), [], []
        print("plan".ljust(10), show(o))
        for g in POL:
            w = al(g)
            dd = day(w) - day(o)
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(f"L {g[0]} M {g[1]}".ljust(10), show(w), "|", f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {dd:+.1f} days", bad or "not worse")
            print("          ", "calculated value", round(POL[g]["v"], 1), B.policy(POL[g]))
            ok += [(day(w), g)] if not bad and dd <= -3 else []
            pay += [(day(w), g)] if bad and set(bad) <= CASH and dd <= -7 else []
        print("PICK", min(ok)[1] if ok else "none", "| paid choice", min(pay)[1] if pay else "none")
    if ARGS[0] == "s2":
        for x in ARGS[2:]:
            g, SS, fail = tuple(int(v) for v in x.split(",")), range(1521, 1525), []
            r = many([(k, z, e, q, y) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for y in SS])
            for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
                o, w = (np.concatenate([r[(k, z, e, q, y)] for y in SS]) for k in (None, g))
                gain, dd = w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o)
                bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["days"] if dd > -7 else [])) if e == "66" else ["profit"] if gain < -.01 else []
                fail += bad
                print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} {dd:+.1f} days", bad or "ok")
            print(g, "holds" if set(fail) <= CASH else "FAIL", sorted(set(fail)), flush=True)
