"""LATELOCK (docs/PREREG_LATELOCK_20270102.md): close the funded trade early only when the first payout date is near.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.latelock_20270102 check | s1 [HISTORIES] | s2 D L RISK [HISTORIES] [main|edge]"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F
import scripts.lockc_20270102 as K

Q = F.Q
DD, LL, RISKS = (0, 2, 4, 7), (.012, .02, .03), (.014, .011)
line, key = K.line, K.key


def patch(x):
    """LATE = (days before the request date, level) or None; only the 2% account and only until the first payout has been requested"""
    E = Q.G.E
    x = E.sub(x, "            hold = bal - base >= (", "            near = LATE is not None and W.chain and not three and t0 <= W.paid and due - t0 <= LATE[0] * DAY\n            hold = bal - base >= (min(LATE[1], a.pause) if near else ")
    return E.sub(x, "        if lk and lk * K > bal:\n", "        if LATE is not None and funded and W.chain and not three and t0 <= W.paid and due - t0 <= LATE[0] * DAY:\n            lk = LATE[1]\n        if lk and lk * K > bal:\n")


def job(j):
    arm, q, z, e, s, k = j
    N = Q.N
    Q.use(*F.TAB["now", e])
    exec(patch(Q.A.T.x), N.__dict__)
    N.LATE = arm[:2] if arm else None
    b = K.plan(None, z)
    b = replace(b, rf00=arm[2]) if arm else b
    out = []
    for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS):
        w = Q.G.Leave(p, None, b, "66", None)
        w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
        ev, _, lo = w.run()
        out.append(Q.A.totals(ev, lo, 154.5))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


lab = lambda a: "today" if a is None else f"{a[0]} days, +{a[1]:.1%}, {a[2]:.1%}"


if __name__ == "__main__":
    F.setup()
    if ARGS[0] == "check":
        J = [(a, q, z, "66", 3231, 60) for a in (None, (0, 9., .014), (99, .03, .014), (4, .02, .014)) for q in Q.N.POOLS for z in (False, True)]
        r, old = many(J), K.many([(a, q, z, "66", 3231, 60) for a in ("plan", (.03, .014)) for q in Q.N.POOLS for z in (False, True)])
        for q in Q.N.POOLS:
            for z in (False, True):
                f = lambda a, o: int((abs(r[a, q, z, "66", 3231, 60] - old[o, q, z, "66", 3231, 60]) > 1e-6).any(1).sum())
                print(q, "quick" if z else "slow", "| histories of 60 that differ: no lock = plan C", f(None, "plan"), "| level never reached = plan C", f((0, 9., .014), "plan"), "| all 14 days at 3% = the old lock", f((99, .03, .014), (.03, .014)), "| 4 days, 2% (must differ from plan C)", f((4, .02, .014), "plan"))
    if ARGS[0] == "s1":
        k = int(ARGS[1]) if len(ARGS) > 1 else 500
        A = [None, *((d, l, r) for r in RISKS for d in DD for l in LL)]
        r = many([(a, "16-23", False, "66", s, k) for a in A for s in range(3231, 3235)])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in range(3231, 3235)]) for a in A}
        o, good = key(y[None]), []
        avg = {a: key(y[a])["avg"] for a in A}
        for a in A:
            v = key(y[a])
            bad = [n for n, c in (("average", v["avg"] < o["avg"]), ("typical", v["typ"] < o["typ"]), ("paid", v["paid"] < o["paid"] + .02), ("losing", v["loss"] > o["loss"]), ("cash", v["cash"] > o["cash"]), ("day", v["day"] > o["day"] - 3)) if c]
            if a and not bad:
                i, l = DD.index(a[0]), LL.index(a[1])
                near = [(DD[x], LL[w], a[2]) for x, w in ((i - 1, l), (i + 1, l), (i, l - 1), (i, l + 1)) if 0 <= x < len(DD) and 0 <= w < len(LL)]
                bad += ["neighbour"] if any(avg[n] < .99 * o["avg"] for n in near) else []
            good += [(v["avg"], a)] if a and not bad else []
            print(f"{lab(a):20s} {line(y[a])}" + ("" if a is None else f" | {v['avg'] / o['avg'] - 1:+.1%} " + ("OK" if not bad else "no: " + ", ".join(bad))))
        print("CHOSEN", max(good)[1]) if good else print("KILL")
    if ARGS[0] == "s2":
        a, k = (int(ARGS[1]), float(ARGS[2]), float(ARGS[3])), int(ARGS[4]) if len(ARGS) > 4 else 500
        cells = [(q, z, "66") for q in Q.N.POOLS for z in (False, True)] + [(q, False, e) for q in Q.N.POOLS for e in ("full", "weak")]
        if len(ARGS) > 5:
            cells = cells[:4] if ARGS[5] == "main" else cells[4:]
        r = many([(x, *c, s, k) for x in (None, a) for c in cells for s in range(3235, 3243)])
        allbad, more = [], []
        for c in cells:
            o, v = (np.concatenate([r[x, *c, s, k] for s in range(3235, 3243)]) for x in (None, a))
            i, n = key(o), key(v)
            pt, rel = .0025, .005
            if c[2] == "66":
                more.append(n["paid"] - i["paid"])
                bad = [t for t, x in (("average", n["avg"] < i["avg"] * (1 - rel)), ("typical", n["typ"] < i["typ"] * (1 - rel)), ("paid", n["paid"] < i["paid"] - pt), ("losing", n["loss"] > i["loss"] + pt), ("cash", n["cash"] > i["cash"] * (1 + rel)),
                                      ("average day", n["day"] >= i["day"]), ("typical day", n["tday"] > i["tday"]), ("two years", n["two"] < .99 * i["two"])) if x]
            else:
                bad = [t for t, x in (("average", n["avg"] < .99 * i["avg"]), ("average day", n["day"] >= i["day"])) if x]
            allbad += bad
            print(f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}\n   today {line(o)}\n   new   {line(v)} | {n['avg'] / i['avg'] - 1:+.1%} {'OK' if not bad else 'FAIL: ' + ', '.join(bad)}", flush=True)
        if more:
            print(f"chance on average {np.mean(more):+.1%} (at least +2 points)")
            allbad += ["chance"] if np.mean(more) < .02 else []
        print("PASS" if not allbad else "FAIL")
