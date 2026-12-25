"""CFDMORE (docs/PREREG_CFDMORE_20261225.md). uv run python -u -m scripts.cfdmore_20261225 a | b | c | stage2 ARM [quick]"""
import sys
from dataclasses import replace

import numpy as np

import scripts.fp10k_20261225 as N
from scripts.fp10k_speed_20261225 import ALL, checks

BASE = N.Arm(er=.017, m2=.01, pause=.03, nwait=True, levc=15.8)
V = dict(p2=(.05, .08, .12), p3=(.05, .08, .12), m2=(.03, .05), n1=(1., 2.), rf1=(.017,), n3=(4., 6.), rf3=(.025,), er3=(.024,), er=(.018, .019))
DROP = [dict(zip(("qc", "qf", "qg"), x)) for q in (-.06, -.08, -.10) for g in (2., 4., 8.) for x in ((q, -9., g), (-9., q, g), (q, q, g))] + [dict(qc=q, qg=-1e9) for q in (-.06, -.08, -.10)]
Q = "16-23"


def fix(a):
    lo = min(a.p2 or a.pause, a.p3 or a.pause)
    return replace(a, m2=min(a.m2, lo))


def show(a):
    return ", ".join(f"{k}={getattr(a, k):g}" for k in (*V, "m3", "qc", "qf", "qg") if getattr(a, k) != getattr(BASE, k)) or "today"


def row(a, o, b, c):
    return f"{o[:, 0].mean() / b[:, 0].mean() - 1:+6.1%} | {show(a):60s} | {N.line(o)} | {c or 'ok'}"


def part_a():
    G = [fix(replace(BASE, **{k: v})) for k, vs in V.items() for v in vs] + [fix(replace(BASE, m2=m, p2=p, p3=p)) for m in (.03, .05) for p in (.05, .08)] + [replace(BASE, **d) for d in DROP]
    SS = (401, 402, 403)
    r = N.many([(a, "66", Q, s) for a in [BASE, *G] for s in SS])
    b = ALL(r, BASE, "66", Q, SS)
    print("today", N.line(b))
    for a in G:
        o = ALL(r, a, "66", Q, SS)
        print(row(a, o, b, checks(o, b, None, None)))


def part_c():
    """Amendment 1: only what acts once 8 fees ahead"""
    from itertools import product
    G = [replace(BASE, p3=p, m3=m, rf3=r, er3=e, **d) for p, m, r, e, d in product((.03, .08, .12), (.01, .03, .05), (.022, .025, .027), (.02, .024, .026), ({}, dict(qc=-.1, qg=8.))) if m <= p]
    part_b(None, None, G, (431, 432, 433), range(434, 440))


def part_b(good, drops, G=None, SS=(401, 402, 403), S2=range(404, 410)):
    g, G = np.random.default_rng(1), G or {}
    while good and len(G) < 200:
        k = {x: float(g.choice((getattr(BASE, x), *vs))) for x, vs in good.items()}
        k.update(drops[g.integers(len(drops))])
        G[fix(replace(BASE, **k))] = 1
    r = N.many([(a, "66", Q, s) for a in [BASE, *G] for s in SS])
    b = ALL(r, BASE, "66", Q, SS)
    P = lambda a: ALL(r, a, "66", Q, SS)
    late = lambda o, b: ["days"] if N.med(o[:, 2]) > N.med(b[:, 2]) else []
    ok = sorted((a for a in G if not checks(P(a), b, None, None) + late(P(a), b)), key=lambda a: -P(a)[:, 0].mean())[:12]
    print("today", N.line(b), "| passing", len(ok))
    r2 = N.many([(a, e, Q, s) for a in [BASE, *ok] for e in ("66", "bad") for s in S2])
    b, bb = (ALL(r2, BASE, e, Q, S2) for e in ("66", "bad"))
    print("again on new shuffles: today", N.line(b))
    for a in sorted(ok, key=lambda a: -ALL(r2, a, "66", Q, S2)[:, 0].mean()):
        o = ALL(r2, a, "66", Q, S2)
        print(row(a, o, b, checks(o, b, ALL(r2, a, "bad", Q, S2), bb) + late(o, b)))


def stage2(a, quick, SS=range(441, 453)):   # seeds 411-422 for the 2.6 / 2.5% version
    A, B = (replace(x, **(N.QUICK if quick else {})) for x in (a, BASE))
    E = ("66", "full", "half", "bad")
    J = {(o, n): replace(x, open=o) for o in (True, False) for n, x in (("new", A), ("today", B))}
    r = N.many([(x, e, q, s) for x in J.values() for e in E for q in N.POOLS for s in SS])
    for o in (True, False):
        bad = []
        for e in E:
            for q in N.POOLS:
                x, b = (ALL(r, J[(o, n)], e, q, SS) for n in ("new", "today"))
                gain = x[:, 0].mean() / b[:, 0].mean() - 1
                print(f"{'quick' if quick else 'slow'} {'open' if o else 'lost'} | {e} | {q} | today {N.line(b)}\n{'':>28s}new   {N.line(x)} | profit {gain:+.1%}")
                bad += [f"{e} {q} {c}" for c in checks(x, b, None, None) if e == "66" or c == "profit"]
                bad += [f"{q} days"] if e == "66" and N.med(x[:, 2]) > N.med(b[:, 2]) else []
                bad += [f"{q} gain {gain:+.1%}"] if e == "66" and gain < .10 else []
        print(f"RESULT {'quick' if quick else 'slow'} {'open' if o else 'lost'}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


def slip():
    A = {"today 2.0 / 2.2": BASE, "2.4 / 2.4": replace(BASE, p3=.12, rf3=.024, er3=.024, m3=.01), "2.6 / 2.5": replace(BASE, p3=.12, rf3=.025, er3=.026, m3=.01)}
    P, SS = (0., .02, .05, .10, .20), range(441, 445)
    r = N.many([(replace(a, slip=p), "66", q, s) for a in A.values() for p in P for q in N.POOLS for s in SS])
    for p in P:
        for n, a in A.items():
            o = [ALL(r, replace(a, slip=p), "66", q, SS) for q in N.POOLS]
            print(f"{p:4.0%} of losses fill 20% worse | {n:16s} | {o[0][:, 0].mean():5,.0f} / {o[1][:, 0].mean():5,.0f} a year | year 1 {np.median(o[0][:, 4]):5,.0f} / {np.median(o[1][:, 4]):5,.0f}")


if __name__ == "__main__":
    MODE, REST = sys.argv[1], sys.argv[2:]
    N.load()
    if MODE == "slip":
        slip()
    elif MODE == "a":
        part_a()
    elif MODE == "c":
        part_c()
    elif MODE == "b":
        part_b(*eval(REST[0]))
    else:
        stage2(replace(BASE, **eval("dict(" + REST[0] + ")")), len(REST) > 1)
