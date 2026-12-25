"""CFDLOCK (docs/PREREG_CFDLOCK_20261225.md). uv run python -u -m scripts.cfdlock_20261225 check | stage1 | stage2 ARM [quick]"""
import sys
from dataclasses import replace
from itertools import product

import numpy as np

import scripts.fp10k_20261225 as N
from scripts.cfdmore_20261225 import BASE as B0
from scripts.fp10k_speed_20261225 import ALL, checks

BASE = replace(B0, p3=.12, rf3=.024, er3=.024, m3=.01)
Q = "16-23"
KEYS = ("L1", "L2", "rf00", "lv00", "first3", "rq")


def show(a):
    return ", ".join(f"{k}={getattr(a, k):g}" for k in KEYS if getattr(a, k) != getattr(BASE, k)) or "today"


def fails(o, b, bad=None, bbad=None):
    return checks(o, b, bad, bbad) + (["days"] if N.med(o[:, 2]) > N.med(b[:, 2]) else [])


def row(a, o, b, c):
    return f"{o[:, 0].mean() / b[:, 0].mean() - 1:+6.1%} | {show(a):48s} | {N.line(o)} | {c or 'ok'}"


def check():
    p, r = N.load(), N.load()["real"]
    top = np.array([x[3] for x in p["pth"]])
    k = r.mfe.to_numpy() > .3 * r.S.to_numpy()
    q = top[k] / r.mfe.to_numpy()[k]
    print(f"best price from 1-minute bars / table: median {np.median(q):.3f}, 5-95% {np.percentile(q, 5):.2f}-{np.percentile(q, 95):.2f}")
    print("losers' best price cut by", {e: sorted(set(np.round(c, 3))) for e, c in p["cut"].items()})
    S = r.S.to_numpy()
    for z in (1, 2, 3):
        m = [next((t for f, t in zip(x[0], x[1]) if f * x[3] >= z * s), None) for x, s in zip(p["pth"], S)]
        m = np.array([t for t in m if t])
        w = ((m >= 580) & (m <= 590)) | ((m >= 595) & (m <= 605))
        print(f"{z}x the stop: reached in {len(m) / len(S):.0%} of trades, middle time {int(np.median(m)) // 60}:{int(np.median(m)) % 60:02d}, inside a news window {w.mean():.0%}")


def stage1():
    G = [replace(BASE, L1=l, rf00=f, lv00=5. if f == .009 else 15.84, first3=c, L2=m, rq=q)
         for l, f, c, m, q in product((0., .013, .015, .02, .03, .04), (.009, .012, .014, .017), (0., .02, .024), (0., .03, .05), (False, True))]
    SS, S2 = (501, 502, 503), range(504, 510)
    r = N.many([(a, "66", Q, s) for a in {BASE, *G} for s in SS])
    b = ALL(r, BASE, "66", Q, SS)
    P = lambda a: ALL(r, a, "66", Q, SS)
    print("today", N.line(b))
    for l in (0., .013, .015, .02, .03, .04):                                  # the lock level alone
        a = replace(BASE, L1=l)
        print(row(a, P(a), b, fails(P(a), b)))
    key = lambda o: (N.med(o[:, 2]), -o[:, 0].mean())
    print("fastest whatever the checks:")
    for a in sorted(G, key=lambda a: key(P(a)))[:6]:
        print("  ", row(a, P(a), b, fails(P(a), b)))
    ok = sorted((a for a in G if not fails(P(a), b)), key=lambda a: key(P(a)))
    print("passing", len(ok), "of", len(G))
    pick = [*dict.fromkeys(ok[:8] + sorted(ok, key=lambda a: -P(a)[:, 0].mean())[:4])]
    r2 = N.many([(a, e, Q, s) for a in [BASE, *pick] for e in ("66", "bad") for s in S2])
    b, bb = (ALL(r2, BASE, e, Q, S2) for e in ("66", "bad"))
    print("again on new shuffles: today", N.line(b))
    for a in sorted(pick, key=lambda a: key(ALL(r2, a, "66", Q, S2))):
        o = ALL(r2, a, "66", Q, S2)
        print(row(a, o, b, fails(o, b, ALL(r2, a, "bad", Q, S2), bb)))


def stage2(a, quick, SS=range(511, 523)):
    A, B = (replace(x, **(N.QUICK if quick else {})) for x in (a, BASE))
    E = ("66", "full", "half", "bad")
    J = {(o, n): replace(x, open=o) for o in (True, False) for n, x in (("new", A), ("today", B))}
    r = N.many([(x, e, q, s) for x in J.values() for e in E for q in N.POOLS for s in SS])
    for o in (True, False):
        bad = []
        for e in E:
            for q in N.POOLS:
                x, b = (ALL(r, J[(o, n)], e, q, SS) for n in ("new", "today"))
                print(f"{'quick' if quick else 'slow'} {'open' if o else 'lost'} | {e} | {q} | today {N.line(b)}\n{'':>28s}new   {N.line(x)} | profit {x[:, 0].mean() / b[:, 0].mean() - 1:+.1%}")
                bad += [f"{e} {q} {c}" for c in checks(x, b, None, None) if e == "66" or c == "profit"]
                bad += [f"{q} days"] if e == "66" and N.med(x[:, 2]) >= N.med(b[:, 2]) else []
        print(f"RESULT {'quick' if quick else 'slow'} {'open' if o else 'lost'}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


if __name__ == "__main__":
    MODE, REST = sys.argv[1], sys.argv[2:]
    N.load()
    if MODE == "check":
        check()
    elif MODE == "stage1":
        stage1()
    else:
        stage2(replace(BASE, **eval("dict(" + REST[0] + ")")), len(REST) > 1)
