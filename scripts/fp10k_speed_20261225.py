"""CFDRULES2 part 2 (docs/PREREG_CFDRULES2_20261225.md): a faster first payout. Run through scripts.fp10k_20261225 stage1 | stage2."""
import sys
from dataclasses import replace
from itertools import product

import numpy as np

import scripts.fp10k_20261225 as N

TODAY = N.Arm(open=False)                                                   # the adopted plan as run today, official rules, a missed date is lost
ALL = lambda r, a, e, q, ss: np.concatenate([r[(a, e, q, s)] for s in ss])


def grid():
    ch = [dict(er=x) for x in (.0125, .015, .017)] + [dict(first3=x) for x in (.02, .022, .025)]
    return [N.Arm(**c, rf00=f, lv00=5. if f == .009 else 15.84, m1=a, m2=b) for c in ch for f in (.009, .008, .010, .012, .014) for a, b in product((.01, .02, .03, .05), repeat=2)]


def checks(o, b, bad, bbad):
    """empty = passes: profit, typical and 95% own cash, red share, first year, bad stops"""
    m = N.med
    f = []
    f += ["profit"] if o[:, 0].mean() < b[:, 0].mean() else []
    f += ["own cash typical"] if m(o[:, 3]) > m(b[:, 3]) + .5 else []
    f += ["own cash 95%"] if m(o[:, 3], .95) > m(b[:, 3], .95) + .5 else []
    f += ["red"] if np.mean(o[:, 4] < 0) > np.mean(b[:, 4] < 0) + .01 else []
    f += ["first year"] if np.median(o[:, 4]) < np.median(b[:, 4]) else []
    f += ["bad stops"] if bad is not None and bad[:, 0].mean() < bbad[:, 0].mean() else []
    return f


def stage1():
    G, Q, SS = grid(), "16-23", (201, 202, 203)
    r = N.many([(a, "66", Q, s) for a in [TODAY, N.Arm(), *G] for s in SS])
    b = ALL(r, TODAY, "66", Q, SS)
    print("today, official rules, lost dates |", N.line(b))
    print("today, official rules, open dates |", N.line(ALL(r, N.Arm(), "66", Q, SS)))
    print("arms", len(G), "| arms per failed check:", {k: sum(k in checks(ALL(r, a, "66", Q, SS), b, None, None) for a in G) for k in ("profit", "own cash typical", "own cash 95%", "red", "first year")})
    ok = [a for a in G if not checks(ALL(r, a, "66", Q, SS), b, None, None)]
    key = lambda a: (lambda o: (N.med(o[:, 2]), -o[:, 0].mean()))(ALL(r, a, "66", Q, SS))
    ok = sorted(ok, key=key)
    g = N.many([(a, "bad", Q, s) for a in [TODAY, *ok[:12]] for s in SS])
    ok = [a for a in ok[:12] if not checks(ALL(r, a, "66", Q, SS), b, ALL(g, a, "bad", Q, SS), ALL(g, TODAY, "bad", Q, SS))]
    show = lambda a: f"challenge {a.first3 or a.er:.2%}{' (3% version)' if a.first3 else ''}, funded {a.rf00:.1%}, requests {a.m1:.0%} / {a.m2:.0%}"
    for a in ok[:8]:
        print("passes |", show(a), "|", N.line(ALL(r, a, "66", Q, SS)))
    print("fastest whatever the other checks:")
    for a in sorted(G, key=key)[:5]:
        print("  ", show(a), "|", N.line(ALL(r, a, "66", Q, SS)), "| fails", checks(ALL(r, a, "66", Q, SS), b, None, None))
    print("chosen", ok[0] if ok else None)


def stage2(a=None, SS=range(231, 243)):
    a = a or eval("N.Arm(" + sys.argv[2] + ")")
    if len(sys.argv) > 3:                                                   # quick end of the official times
        a, T = replace(a, **N.QUICK), replace(TODAY, **N.QUICK)
    else:
        T = TODAY
    g = replace(a, open=False)
    E = ("66", "full", "half", "bad")
    r = N.many([(x, e, q, s) for x in (T, a, g) for e in E for q in N.POOLS for s in SS])
    for nm, x in (("date stays open", a), ("date lost", g)):
        bad = []
        for e in E:
            for q in N.POOLS:
                o, b = ALL(r, x, e, q, SS), ALL(r, T, e, q, SS)
                print(f"{nm} | {e} | {q} | today {N.line(b)}\n{'':>28s}new   {N.line(o)} | profit {o[:, 0].mean() / b[:, 0].mean() - 1:+.0%}")
                bad += [f"{e} {q} {c}" for c in checks(o, b, None, None) if e == "66" or c == "profit"]
                bad += [f"{q} days"] if e == "66" and (N.med(o[:, 2]) >= N.med(b[:, 2]) if x is a else N.med(o[:, 2]) > N.med(b[:, 2])) else []
        print(f"RESULT {nm}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


def follow():
    """Amendment 2"""
    G = [N.Arm(er=e, rf00=f, lv00=5. if f == .009 else 15.84, m2=b, pause=c, nwait=True) for e in (.015, .016, .017) for f in (.009, .010, .012, .014) for b in (.01, .05) for c in (.03, .05)]
    Q, SS = "16-23", range(221, 227)
    r = N.many([(a, e, Q, s) for a in [TODAY, *G, replace(TODAY, nwait=True)] for e in ("66", "bad") for s in SS])
    b, bb = (ALL(r, TODAY, e, Q, SS) for e in ("66", "bad"))
    print("today            |", N.line(b))
    print("today + news wait|", N.line(ALL(r, replace(TODAY, nwait=True), "66", Q, SS)))
    ok = []
    for a in sorted(G, key=lambda a: (N.med(ALL(r, a, "66", Q, SS)[:, 2]), -ALL(r, a, "66", Q, SS)[:, 0].mean())):
        o = ALL(r, a, "66", Q, SS)
        c = checks(o, b, ALL(r, a, "bad", Q, SS), bb)
        ok += [a] if not c else []
        print(f"{a.er:.1%} / {a.rf00:.1%} / later {a.m2:.0%} / pause {a.pause:.0%} |", N.line(o), "|", c or "PASSES")
    print("chosen", ok[0] if ok else None)
