"""LOCKC (docs/PREREG_LOCKC_20270102.md): plan C closes the funded trade once the first payout is safe.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lockc_20270102 check | s1 [HISTORIES] | s2 L RISK [HISTORIES] | choice"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
LEVELS, RISKS = (.0105, .015, .02, .03, .04, .05), (.011, .014, .0155)


def plan(arm, z):
    """plan C's settings; arm = (L, risk until the first payout) or None"""
    b = replace(Q.G.T.V[Q.G.C.FP][1], er=.014, rf00=.014, cc=.5, **(Q.N.QUICK if z else {}))
    if arm and not arm[0]:                                                  # no lock, only another size
        return replace(b, rf00=arm[1])
    return replace(b, L1=arm[0], rf00=arm[1], pause=min(arm[0], .03), p2=.03) if arm else b


def job(j):
    arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    exec(Q.A.T.x, Q.N.__dict__)
    out = []
    for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS):
        if arm == "plan":
            ev, _, lo = Q.G.first(Q.G.FP, p, "66", z, Q.A.never)
        else:
            w = Q.G.Leave(p, None, plan(arm, z), "66", None)
            w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
            ev, _, lo = w.run()
        out.append(Q.A.totals(ev, lo, 154.5))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def key(y):
    d = np.minimum(y[:, 1], 730)
    ok = d < 366
    return dict(avg=y[:, 0].mean(), typ=np.median(y[:, 0]), paid=ok.mean(), loss=np.mean(y[:, 0] < 0), cash=y[:, 2].mean(), day=d.mean(), tday=np.median(d[ok]), two=y[:, 3].mean(), slow=np.percentile(d[ok], 90), by45=np.mean(d <= 45), by60=np.mean(d <= 60), by90=np.mean(d <= 90))


def line(y):
    k = key(y)
    return (f"first year {k['avg']:5,.0f} (typical {k['typ']:5,.0f}) | paid {k['paid']:.1%} | day typical {k['tday']:3.0f}, 1 in 10 after {k['slow']:3.0f}, average with the unpaid {k['day']:5.1f} | by 45/60/90 {k['by45']:.0%}/{k['by60']:.0%}/{k['by90']:.0%} | "
            f"own cash {k['cash']:5.1f} | below zero {k['loss']:.1%} | two years {k['two']:6,.0f}")


if __name__ == "__main__":
    F.setup()
    if ARGS[0] == "check":
        r = many([(a, q, z, "66", 3211, 60) for a in ("plan", None, (.03, .014)) for q in Q.N.POOLS for z in (False, True)])
        for q in Q.N.POOLS:
            for z in (False, True):
                o = r["plan", q, z, "66", 3211, 60]
                f = lambda a: int((abs(r[a, q, z, "66", 3211, 60] - o) > 1e-6).any(1).sum())
                print(q, "quick" if z else "slow", "| histories of 60 that differ from plan C: no lock (must be 0)", f(None), "| lock at 3%", f((.03, .014)))
    if ARGS[0] == "s1":
        k = int(ARGS[1]) if len(ARGS) > 1 else 500
        A = [None, *((l, r) for l in LEVELS for r in RISKS)]
        r = many([(a, "16-23", False, "66", s, k) for a in A for s in range(3211, 3215)])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in range(3211, 3215)]) for a in A}
        o, good = key(y[None]), []
        for a in A:
            v = key(y[a])
            bad = [n for n, c in (("average", v["avg"] < o["avg"]), ("typical", v["typ"] < o["typ"]), ("paid", v["paid"] < o["paid"]), ("losing", v["loss"] > o["loss"]), ("cash", v["cash"] > o["cash"]), ("day", v["day"] > o["day"] - 3)) if c]
            good += [(v["tday"], -v["avg"], a)] if a and not bad else []
            print(f"{'today' if a is None else f'L {a[0]:.2%} risk {a[1]:.2%}':22s} {line(y[a])}" + ("" if a is None else "  OK" if not bad else "  no: " + ", ".join(bad)))
        if good:
            m = min(g[0] for g in good)
            print("CHOSEN", min((g for g in good if g[0] <= m + 1), key=lambda g: g[1])[2])
        else:
            print("KILL")
    if ARGS[0] == "s2":
        a, k = (float(ARGS[1]), float(ARGS[2])), int(ARGS[3]) if len(ARGS) > 3 else 500
        cells = [(q, z, "66") for q in Q.N.POOLS for z in (False, True)] + [(q, False, e) for q in Q.N.POOLS for e in ("full", "weak")]
        if len(ARGS) > 4:
            cells = cells[:4] if ARGS[4] == "main" else cells[4:]
        r = many([(x, *c, s, k) for x in (None, a) for c in cells for s in range(3215, 3223)])
        allbad = []
        for c in cells:
            o, v = (np.concatenate([r[x, *c, s, k] for s in range(3215, 3223)]) for x in (None, a))
            i, n = key(o), key(v)
            pt, rel = .0025, .005
            if c[2] == "66":
                bad = [t for t, x in (("average", n["avg"] < i["avg"] * (1 - rel)), ("typical", n["typ"] < i["typ"] * (1 - rel)), ("paid", n["paid"] < i["paid"] - pt), ("losing", n["loss"] > i["loss"] + pt), ("cash", n["cash"] > i["cash"] * (1 + rel)),
                                      ("average day", n["day"] >= i["day"]), ("typical day", n["tday"] >= i["tday"]), ("two years", n["two"] < .99 * i["two"])) if x]
            else:
                bad = [t for t, x in (("average", n["avg"] < .99 * i["avg"]), ("average day", n["day"] >= i["day"])) if x]
            allbad += bad
            print(f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}\n   today {line(o)}\n   lock  {line(v)} | {n['avg'] / i['avg'] - 1:+.1%} {'OK' if not bad else 'FAIL: ' + ', '.join(bad)}", flush=True)
        print("PASS" if not allbad else "FAIL")
    if ARGS[0] == "choice":
        A = [None, (0, .006), (.015, .011), (.02, .011), (.03, .011), (.02, .014)]
        cells, sd = [(q, z) for q in Q.N.POOLS for z in (False, True)], range(3215, 3219)
        r = many([(a, q, z, "66", s, 500) for a in A for q, z in cells for s in sd])
        y = {(a, *c): np.concatenate([r[a, *c, "66", s, 500] for s in sd]) for a in A for c in cells}
        nm = lambda a: "today" if a is None else f"{a[1]:.1%}, no lock (E)" if not a[0] else f"close at +{a[0]:.1%}, {a[1]:.1%}"
        for c in cells:
            print(c[0], "quick" if c[1] else "slow")
            for a in A:
                print(f"   {nm(a):22s} {line(y[a, *c])}")
        m = lambda a, k: np.mean([key(y[a, *c])[k] for c in cells])
        print("average of the four cells against today")
        for a in A:
            fp = np.mean([np.mean(y[a, *c][:, 0] < 0) for c in cells])
            print(f"   {nm(a):22s} first year {m(a, 'avg') / m(None, 'avg') - 1:+.1%} (typical {m(a, 'typ') / m(None, 'typ') - 1:+.1%}) | two years {m(a, 'two') / m(None, 'two') - 1:+.1%} | paid {m(a, 'paid'):.1%} | typical day {m(a, 'tday'):.1f} | losing {fp:.1%} | own cash {m(a, 'cash'):.1f}")
        ok = [a for a in A[1:] if m(a, "avg") >= .97 * m(None, "avg") and m(a, "two") >= .99 * m(None, "two")]
        e = (0, .006)
        ok = [a for a in ok if a[0] and m(a, "paid") >= m(e, "paid") - .01 and m(a, "tday") < m(e, "tday")]
        print("OFFERED:", nm(max(ok, key=lambda a: m(a, "paid"))) if ok else "none, E stays")
