"""JOINT (docs/PREREG_JOINT_20270102.md): plan C's settings chosen together.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.joint_20270102 check | c1 PART(0-3) | pick1 | c2 | judge ARM main|stress | unseen ARM | sub ARM      ARM = mode,wait,r1,er,r2,pause e.g. L3,.03,.014,.014,.0155,.05"""
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.afterpay_20270101 as P
import scripts.guard_20270102 as U

F, Q, K = U.F, U.Q, U.K
SCR = "/tmp/claude-0/s/310140017339/scratchpad"
MODES = [("no", .03), ("no", .01), ("L3", .03), ("L3", .01), ("L5", .03), ("L5", .01), ("G4", .01), ("G6", .01)]
R1, ER, R2, PN = (.014, .0155), (.014, .0155), (.011, .0155), (.03, .05, 9.)
TODAY = ("no", .03, .014, .014, .011, .03)
ARMS = [(*m, *x) for m in MODES for x in itertools.product(R1, ER, R2, PN)]


def hook(arm, e):
    U.hook((int(arm[0][1]) / 100 if arm[0][0] == "G" else None, 0, 0), e)   # compiles the engine with the moved stop ...
    x = Q.G.E.sub(Q.A.T.x, "        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n",
                  "        if GUARD and funded and not three and W.chain and t0 <= W.paid:\n            net, mae = GUARD(i, u, cost, net, mae, bal, K)\n        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n")
    x = Q.G.E.sub(x, "            if hold and not (a.open and t0 >= due):\n", "            if (bal - base >= PN * K if not three and t0 > W.paid else hold) and not (a.open and t0 >= due):\n")   # ... and with its own waiting level after the first payout
    Q.N.__dict__["PN"] = arm[5]
    exec(x, Q.N.__dict__)


def plan(arm, z):
    m, w, r1, er, r2, _ = arm
    l = int(m[1]) / 100 if m[0] == "L" else 0.
    return replace(Q.G.T.V[Q.G.C.FP][1], er=er, rf00=r1, rf0=r2, cc=.5, L1=l, pause=min(w, l or 9.), p2=.03, **(Q.N.QUICK if z else {}))


def one(p, arm, z):
    w = Q.G.Leave(p, None, plan(arm, z), "66", None)
    w.first, w.rule, w.ea, w.quit = True, None, .014, Q.A.never             # challenges after the first payout: 1.4%, as today
    ev, _, lo = w.run()
    pay = next((float(x) for _, x in ev if x > 0 and not isinstance(x, Q.N.Back)), 0.)
    return (*Q.A.totals(ev, lo, 154.5), pay)


def job(j):
    arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    hook(arm, e)
    return j, np.array([one(p, arm, z) for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def key(y):
    d = np.sort(np.where(y[:, 1] < 366, y[:, 1], 9999.))
    return {**K.key(y), "d50": float(np.median(d)), "first": float(np.median(y[y[:, 4] > 0, 4]))}


def inside(v, o, m=0., p=0., c=0.):
    """the limits of the choice; m, p, c = how much looser"""
    return [n for n, x in (("average", v["avg"] < (1 - m) * o["avg"]), ("two years", v["two"] < (1 - m) * o["two"]), ("typical", v["typ"] < (.99 - m) * o["typ"]), ("paid", v["paid"] < o["paid"] + .01 - p),
                           ("below zero", v["loss"] > o["loss"] + p), ("cash", v["cash"] > (1 + c) * o["cash"])) if x]


name = lambda a: ",".join(str(x) for x in a)
parse = lambda s: (s.split(",")[0], *(float(x) for x in s.split(",")[1:]))


def show(a, y, o=None):
    v = key(y)
    print(f"{name(a):36s} first year {v['avg']:5,.0f} (typical {v['typ']:5,.0f}) | two years {v['two']:6,.0f} | paid {v['paid']:.1%} | half of all paid by day {v['d50']:.0f}, typical day {v['tday']:.0f} | by 45/60/90 {v['by45']:.0%}/{v['by60']:.0%}/{v['by90']:.0%} | own cash {v['cash']:5.1f} | "
          f"below zero {v['loss']:.1%} | first payout {v['first']:.0f}" + ("" if o is None else f" | average {v['avg'] / o['avg'] - 1:+.1%}, typical {v['typ'] / o['typ'] - 1:+.1%}, two years {v['two'] / o['two'] - 1:+.1%}, paid {v['paid'] - o['paid']:+.1%}, half {v['d50'] - o['d50']:+.0f} days"), flush=True)
    return v


def judge(a, cells, sd, main=True):
    r = many([(x, *c, s, 1000) for c in cells for s in sd for x in (TODAY, a)])
    fail, M, T, D, C = [], [], [], [], []
    for c in cells:
        y = {x: np.concatenate([r[x, *c, s, 1000] for s in sd]) for x in (TODAY, a)}
        print(c[0], "quick" if c[1] else "slow", c[2])
        o = show(TODAY, y[TODAY])
        v = show(a, y[a], o)
        if main:
            M.append(v["avg"] / o["avg"] - 1), T.append(v["typ"] / o["typ"] - 1), D.append(v["d50"] - o["d50"]), C.append(v["paid"] - o["paid"])
            bad = [n for n, x in (("average", M[-1] < -.005), ("two years", v["two"] < .995 * o["two"]), ("typical", T[-1] < -.01), ("paid", C[-1] < .01), ("half of all", D[-1] > -2), ("typical day", v["tday"] > o["tday"]),
                                  ("below zero", v["loss"] > o["loss"] + .002), ("cash", v["cash"] > 1.002 * o["cash"])) if x]
        else:
            bad = [n for n, x in (("average", v["avg"] < .99 * o["avg"]), ("paid", v["paid"] < o["paid"])) if x]
        print("   OK" if not bad else "   FAIL: " + ", ".join(bad), flush=True)
        fail += bad
    if main:
        print(f"over the cells: average {np.mean(M):+.1%}, typical {np.mean(T):+.1%}, half of all paid {np.mean(D):+.1f} days, paid {np.mean(C):+.1%}")
        fail += [n for n, x in (("average over cells", np.mean(M) < 0), ("typical over cells", np.mean(T) < 0), ("days over cells", np.mean(D) > -3), ("paid over cells", np.mean(C) < .02)) if x]
    print("PASS" if not fail else "FAIL: " + ", ".join(sorted(set(fail))))


if __name__ == "__main__":
    U.setup()
    PO = tuple(Q.N.POOLS)
    if ARGS[0] == "check":
        cells = [(q, z) for q in PO for z in (False, True)]
        A = [TODAY, ("L3", .03, .014, .014, .0155, .03), ("G4", .01, .014, .014, .011, .03), ("no", .03, .014, .014, .0155, 9.)]
        r = many([(a, q, z, "66", 3271, 60) for a in A for q, z in cells])
        import scripts.safefirst_20270102 as SF
        sf = SF.many([((.03, .014, .0155), q, z, "66", 3271, 60) for q, z in cells])
        gd = U.many([((.04, .01, .011), q, z, "66", 3271, 60) for q, z in cells])
        ap = P.many([("1.55/none", q, z, "66", 3271, 60) for q, z in cells])
        pc = K.many([("plan", q, z, "66", 3271, 60) for q, z in cells])
        d = lambda x, y: int((abs(x[:, :4] - y[:, :4]) > 1e-6).any(1).sum())
        for q, z in cells:
            c = (q, z, "66", 3271, 60)
            print(q, "quick" if z else "slow", "| histories of 60 that differ: today = plan C", d(r[TODAY, *c], pc["plan", *c]), "| close at 3% then 1.55% = SAFEFIRST", d(r[A[1], *c], sf[(.03, .014, .0155), *c]), "| moved stop = GUARD", d(r[A[2], *c], gd[(.04, .01, .011), *c]),
                  "| 1.55% and no waiting = AFTERPAY", d(r[A[3], *c], ap["1.55/none", *c]))
    if ARGS[0] == "c1":
        k = int(ARGS[1])
        A = ([TODAY] if k else []) + ARMS[k::4]
        r = many([(a, q, False, "66", 3271, 1000) for a in A for q in PO])
        pickle.dump({(a, q): r[a, q, False, "66", 3271, 1000] for a in A for q in PO}, open(f"{SCR}/joint_c1_{k}.pkl", "wb"))
        print("saved", k, len(A))
    if ARGS[0] in ("pick1", "c2"):
        y = {}
        for k in range(4):
            y |= pickle.load(open(f"{SCR}/joint_c1_{k}.pkl", "rb"))
        o, v = {q: key(y[TODAY, q]) for q in PO}, {(a, q): key(y[a, q]) for a in ARMS for q in PO}
        ok = [a for a in ARMS if a != TODAY and not any(inside(v[a, q], o[q], .015, .01, .01) for q in PO)]
        top = sorted(ok, key=lambda a: sum(v[a, q]["d50"] for q in PO))[:24]
        print(f"step 1: {len(ok)} of {len(ARMS) - 1} arms inside the loose limits; today's D50 " + " / ".join(f"{o[q]['d50']:.0f}" for q in PO))
        if ARGS[0] == "pick1":
            for i, n in enumerate(("mode", "wait", "r1", "er", "r2", "pause")):        # main effects, for the reader
                for u in dict.fromkeys(a[i] for a in ARMS):
                    g = [a for a in ARMS if a[i] == u]
                    print(f"   {n} {u}: " + " | ".join(f"{q}: average {np.mean([v[a, q]['avg'] for a in g]) / o[q]['avg'] - 1:+.1%}, two years {np.mean([v[a, q]['two'] for a in g]) / o[q]['two'] - 1:+.1%}, paid {np.mean([v[a, q]['paid'] for a in g]) - o[q]['paid']:+.1%}, half {np.mean([v[a, q]['d50'] for a in g]) - o[q]['d50']:+.1f} days, "
                                                       f"below zero {np.mean([v[a, q]['loss'] for a in g]) - o[q]['loss']:+.1%}, cash {np.mean([v[a, q]['cash'] for a in g]) / o[q]['cash'] - 1:+.1%}" for q in PO))
        else:
            sd = range(3272, 3276)
            r = many([(a, q, False, "66", s, 1000) for a in (TODAY, *top) for q in PO for s in sd])
            w = {(a, q): np.concatenate([r[a, q, False, "66", s, 1000] for s in sd]) for a in (TODAY, *top) for q in PO}
            pickle.dump(w, open(f"{SCR}/joint_c2.pkl", "wb"))
            o2, good = {q: key(w[TODAY, q]) for q in PO}, []
            for a in (TODAY, *top):
                for q in PO:
                    print(q, end=" ")
                    show(a, w[a, q], None if a == TODAY else o2[q])
                if a != TODAY:
                    bad = {q: inside(key(w[a, q]), o2[q]) for q in PO}
                    print("      ", "INSIDE" if not any(bad.values()) else "out: " + "; ".join(f"{q} {', '.join(b)}" for q, b in bad.items() if b))
                    good += [] if any(bad.values()) else [(sum(key(w[a, q])["d50"] for q in PO), -sum(key(w[a, q])["avg"] / o2[q]["avg"] for q in PO), a)]
            if not good:
                print("KILL")
            else:
                a = min(good)[2]
                S = (MODES, None, R1, ER, R2, PN)
                near = [b for b in ARMS if b != a and sum(x != w_ for x, w_ in zip((b[:2], *b[2:]), (a[:2], *a[2:]))) == 1]
                low = [(name(b), q, round(v[b, q]["avg"] / o[q]["avg"] - 1, 3)) for b in near for q in PO if v[b, q]["avg"] < .98 * o[q]["avg"]]
                print("CHOSEN", name(a), "| neighbours below 98%:", low or "none")
    if ARGS[0] == "judge":
        a = parse(ARGS[1])
        P.stress()
        if ARGS[2] == "main":
            judge(a, [(q, z, "66") for q in PO for z in (False, True)], range(3276, 3292))
        else:
            judge(a, [(q, False, e) for q in PO for e in ("full", "weak", "stops")], range(3276, 3284), False)
