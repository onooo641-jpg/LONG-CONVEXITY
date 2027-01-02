"""SAFEFIRST (docs/PREREG_SAFEFIRST_20270102.md): close early until the first payout, the larger size right after it.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.safefirst_20270102 check | s1 [HISTORIES] | s2 L R1 R2 [main|stress] [HISTORIES]"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.afterpay_20270101 as P
import scripts.lockc_20270102 as K

F, Q = K.F, K.Q
line, key = K.line, K.key
TODAY = (None, .014, .011)
ARMS = [(l, a, b) for l in (.02, .03) for a in (.011, .014) for b in (.014, .0155)]
HALF = [(.02, .011, .011), (None, .014, .0155)]


def plan(arm, z):
    l, a, b = arm
    x = replace(Q.G.T.V[Q.G.C.FP][1], er=.014, rf00=a, rf0=b, cc=.5, **(Q.N.QUICK if z else {}))
    return replace(x, L1=l, pause=min(l, .03), p2=.03) if l else x


def job(j):
    arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    exec(Q.A.T.x, Q.N.__dict__)
    out = []
    for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS):
        w = Q.G.Leave(p, None, plan(arm, z), "66", None)
        w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
        ev, _, lo = w.run()
        pay = min((x for x in ev if x[1] > 0 and not isinstance(x[1], Q.N.Back)), default=(0, 0.))
        out.append((*Q.A.totals(ev, lo, 154.5), pay[1]))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


lab = lambda a: "today" if a == TODAY else f"{'close at +' + format(a[0], '.0%') if a[0] else 'no early close'}, {a[1]:.1%}, then {a[2]:.2%}"
first = lambda y: np.median(y[y[:, 4] > 0, 4])


def against(y, arms, c=""):
    o = key(y[TODAY])
    for a in arms:
        v = key(y[a])
        print(f"{c}{lab(a):34s} {line(y[a])} | first payout {first(y[a]):.0f}" + ("" if a == TODAY else f" | average {v['avg'] / o['avg'] - 1:+.1%}, typical {v['typ'] / o['typ'] - 1:+.1%}"), flush=True)


if __name__ == "__main__":
    F.setup()
    if ARGS[0] == "check":
        cells = [(q, z) for q in Q.N.POOLS for z in (False, True)]
        r = many([(a, q, z, "66", 3243, 60) for a in (TODAY, *HALF, (.02, .011, .0155)) for q, z in cells])
        a = K.many([(x, q, z, "66", 3243, 60) for x in ("plan", (.02, .011)) for q, z in cells])
        b = P.many([("1.55/3", q, z, "66", 3243, 60) for q, z in cells])
        d = lambda x, y: int((abs(x[:, :4] - y[:, :4]) > 1e-6).any(1).sum())
        for q, z in cells:
            c = (q, z, "66", 3243, 60)
            print(q, "quick" if z else "slow", "| histories of 60 that differ: today = plan C", d(r[TODAY, *c], a["plan", *c]), "| first half = LOCKC", d(r[HALF[0], *c], a[(.02, .011), *c]), "| second half = AFTERPAY", d(r[HALF[1], *c], b["1.55/3", *c]),
                  "| both together differ from today (must not be 0)", d(r[(.02, .011, .0155), *c], r[TODAY, *c]))
    if ARGS[0] == "s1":
        k, sd = int(ARGS[1]) if len(ARGS) > 1 else 1000, range(3243, 3247)
        A = [TODAY, *HALF, *ARMS]
        r = many([(a, "16-23", False, "66", s, k // 2) for a in A for s in (*sd, *(x + 1000 for x in sd))])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k // 2] for s in (*sd, *(x + 1000 for x in sd))]) for a in A}
        against(y, A)
        o, good = key(y[TODAY]), []
        for a in ARMS:
            v = key(y[a])
            bad = [n for n, c in (("average", v["avg"] < o["avg"]), ("two years", v["two"] < o["two"]), ("typical", v["typ"] < .99 * o["typ"]), ("paid", v["paid"] < o["paid"] + .04), ("day", v["tday"] > o["tday"] - 1),
                                  ("below zero", v["loss"] > o["loss"] - .02), ("cash", v["cash"] >= o["cash"])) if c]
            print(f"   {lab(a):34s} {'GOES ON' if not bad else 'no: ' + ', '.join(bad)}")
            good += [] if bad else [(v["avg"], a)]
        print("CHOSEN", *max(good)[1]) if good else print("KILL")
    if ARGS[0] == "s2":
        a = tuple(float(x) for x in ARGS[1:4])
        k = int(ARGS[5]) if len(ARGS) > 5 else 1000
        P.stress()
        main = [(q, z, "66") for q in Q.N.POOLS for z in (False, True)]
        cells = main if ARGS[4] == "main" else [(q, False, e) for q in Q.N.POOLS for e in ("full", "weak", "stops")]
        r = many([(x, *c, s, k) for c in cells for s in range(3247, 3255) for x in (TODAY, a)])
        allbad, T, D = [], [], []
        for c in cells:
            y = {x: np.concatenate([r[x, *c, s, k] for s in range(3247, 3255)]) for x in (TODAY, a)}
            o, v = key(y[TODAY]), key(y[a])
            if c[2] == "66":
                T.append(v["typ"] / o["typ"] - 1)
                D.append(v["tday"] - o["tday"])
                bad = [n for n, t in (("average", v["avg"] < o["avg"]), ("two years", v["two"] < o["two"]), ("typical", v["typ"] < .99 * o["typ"]), ("paid", v["paid"] < o["paid"] + .02), ("day", v["tday"] > o["tday"]),
                                      ("below zero", v["loss"] > o["loss"]), ("cash", v["cash"] > o["cash"])) if t]
            else:
                bad = [n for n, t in (("average", v["avg"] < .98 * o["avg"]), ("paid", v["paid"] < o["paid"])) if t]
            allbad += bad
            print(f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}: {'OK' if not bad else 'FAIL: ' + ', '.join(bad)}")
            against(y, (TODAY, a), "   ")
        if T:
            print(f"typical on average {np.mean(T):+.1%} (not below 0), typical day on average {np.mean(D):+.1f} (at most -1)")
            allbad += (["typical on average"] if np.mean(T) < 0 else []) + (["day on average"] if np.mean(D) > -1 else [])
        print("PASS" if not allbad else "FAIL")
