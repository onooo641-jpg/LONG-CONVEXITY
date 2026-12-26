"""CFDUPGRADE (docs/PREREG_CFDUPGRADE_20261226.md): paid upgrades at their published price; Audacity's 85% step; Finotive's real size limit.
uv run python -u -m scripts.cfdupgrade_20261226 a | s1 "<account>" | s2 "<account>" | d1, d2 "<account>" | cost | wsf"""
import itertools
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdfair_20261225 as X

C, R, N = X.C, X.R, X.N
OUT = "docs/jx_runs/cfdupgrade_{}_20261226.txt"
UP = {"BrightFunded 10K": dict(week=.25, days=.20, split=.20, back=.15), "CMC Direct 10K": dict(split=.20, days=.15), "AIFO 2-Step 10K": dict(fast=.10, split=.20), "Blueberry Prime 10K": dict(week=.20)}
AU, FI = "Audacity Ability One 10K", "Finotive 1-Phase 10K"


def firm(n, ups):
    q = F = R.FIRMS[n]
    k = 1 + sum(UP[n][u] for u in ups)
    F = replace(F, fee=q.fee * k, back=q.fee if q.refund else 0., reset=q.reset * k)
    if "split" in ups:
        F = replace(F, split=.9)
    if "back" in ups:
        F = replace(F, refund=True, back=q.fee)
    if "days" in ups:
        F = replace(F, evals=tuple((t, d, m, 0, 0) for t, d, m, _, _ in q.evals))
    if "week" in ups:
        F = replace(F, every=7, first=14)
    if "fast" in ups:
        F = replace(F, every=1, first=14)
    return F


def arms(n, a):
    """label -> (firm name, arm)"""
    o = {}
    if n == AU:
        for m, z in itertools.product((.02, .05, .10), (.05, .10, 9.)):
            if z >= m:
                o[json.dumps(dict(m=m, z=z))] = n, replace(a, m=m, pause=z, g2=(*a.g2[:2], z))
    elif n == FI:
        for lc, lf, c, g in itertools.product((12., 16., 20., 80 / 3), (12., 16., 20.), (.8, .9, 1., 1.15), (1., 1.2)):
            o[json.dumps(dict(lc=lc, lf=lf, c=c, g=g))] = n, replace(a, lv=(lc, lf), er=a.er * c, rf2=a.rf2 * g)
    else:
        for k in range(1, len(UP[n]) + 1):
            for ups in itertools.combinations(UP[n], k):
                v = n + " +" + "+".join(ups)
                R.FIRMS[v] = firm(n, ups)
                short = {"week", "fast"} & set(ups)
                for m, z in itertools.product((None, .01, .02, .03, .05, .08), (None, .05, .08, 9.)) if short else ((None, None),):
                    x = replace(a, m=a.m if m is None else m, pause=a.pause if z is None else z)
                    if x.pause >= x.m:
                        o.setdefault(json.dumps(dict(up=ups, m=m, z=z)), (v, x))
    if n in UP:
        for k in range(1, len(UP[n]) + 1):                                  # part D
            for ups in itertools.combinations(UP[n], k):
                for h in (1, 2, 4, 8, 16):
                    v = f"{n} later{h} +" + "+".join(ups)
                    R.FIRMS[v] = replace(R.FIRMS[n], up=(h, firm(n, ups)))
                    o[json.dumps(dict(later=h, up=ups))] = v, a
    return {k: v for k, v in o.items() if v != (n, a) and (MODE[0] != "d1" or "later" in k)}


def show(t, w, o=None):
    g = "" if o is None else f" | {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%}"
    print(f"{t:34s} {C.show(w)}{g}", flush=True)


def s1(n, now):
    A, SS = arms(n, now[n]), range(1371, 1375)
    r = R.many([(v, a, "66", "16-23", s) for v, a in [(n, now[n]), *A.values()] for s in SS])
    f = lambda v, a: np.concatenate([r[(v, a, "66", "16-23", s)] for s in SS])
    o, L = f(n, now[n]), []
    show(n + " today", o)
    for k, va in A.items():
        w = f(*va)
        L.append((X.gain(o, w)[0], k, w, X.worse(o, w)))
    L.sort(key=lambda t: -t[0])
    for t, ok in (("best without any drawback", lambda b: not b), ("best where only own cash is higher", lambda b: all("cash" in y for y in b))):
        c = [x for x in L if ok(x[3]) and x[0] >= .03]
        for i, (g, k, w, b) in enumerate(c[:4]):
            if not i and (MODE[0] != "d1" or not b):
                print(f"GO|{n}|{k}")
            show("  " + t[:26], w, o)
            print("     ", k, b)
        if not c:
            print("  none:", t)
    print("  top of all:")
    for g, k, w, b in L[:3]:
        show("  ", w, o)
        print("     ", k, b)


def s2(n, now):
    A, SS = arms(n, now[n]), range(1381, 1393)
    go = list(dict.fromkeys(l.strip().split("|")[2] for l in open(OUT.format("d1" if MODE[0] == "d2" else "s1")) if l.startswith(f"GO|{n}|") and ("later" in l) == (MODE[0] == "d2")))
    va = {"today": (n, now[n]), **{k: A[k] for k in go}}
    r = R.many([(v, replace(a, end=z), e, q, s) for v, a in va.values() for e in ("66", "full", "bad") for z in ((0, 1) if e == "66" else (0,)) for q in N.POOLS for s in SS])
    f = lambda k, z, e, q: np.concatenate([r[(va[k][0], replace(va[k][1], end=z), e, q, s)] for s in SS])
    for k in go:
        bad, G = [], []
        print(n, k)
        for e, z, q in [("66", z, q) for z in (0, 1) for q in N.POOLS] + [(e, 0, q) for e in ("full", "bad") for q in N.POOLS]:
            o, w = f("today", z, e, q), f(k, z, e, q)
            t = f"  {e} {('slow', 'quick')[z]} {q}"
            g = X.gain(o, w)[0]
            if e == "66":
                show(t + " today", o)
                show(t + " new", w, o)
                G.append(g)
                bad += [f"{t.strip()} {y}" for y in X.worse(o, w)]
            else:
                print(f"{t} profit {g:+.1%}")
                if g < -.01:
                    bad.append(t.strip() + " profit")
        if min(G) < 0 or np.mean(G) < .03:
            bad.append(f"gain {np.mean(G):+.1%}, lowest {min(G):+.1%}")
        cash = bad and all("cash" in y for y in bad) and min(G) >= .10
        print(f"RESULT {n}: " + ("PASS" if not bad else "OPTION (only own cash higher): " + "; ".join(bad) if cash else "FAIL: " + "; ".join(bad)), flush=True)


def main():
    R.load()
    now = R.setup(upgrade=MODE[0] == "cost")
    if MODE[0] == "a":
        F, SS, cells = R.FIRMS, range(1361, 1369), []
        for n in (AU, "Audacity Ability One", "Blueberry Prime 10K", "Blueberry Flex 10K"):
            F[n + " old"] = replace(F[n], hi=(), arrive=(5, 2))
            cells += [(n + " old", now[n]), (n, now[n])]
        r = R.many([(v, a, "66", q, s) for v, a in cells for q in N.POOLS for s in SS])
        for v, a in cells:
            for q in N.POOLS:
                show(f"{v} {q}", np.concatenate([r[(v, a, "66", q, s)] for s in SS]))
    elif MODE[0] == "cost":                                                  # $5 a lot at contract 1 (AIFO); $10 a lot at $20 / $10 / $1 a point (Audacity)
        cells = [("AIFO 2-Step 10K", "no commission", 0.), ("AIFO 2-Step 10K", "$5 a lot", 5.), (AU, "$20 a point", .5), (AU, "$10 a point", 1.), (AU, "$1 a point", 10.)]
        SS = range(311, 315)
        r = R.many([(n, replace(now[n], com=c), "66", q, s) for n, _, c in cells for q in N.POOLS for s in SS])
        for n, t, c in cells:
            for q in N.POOLS:
                show(f"{n[:8]} {t} {q}", np.concatenate([r[(n, replace(now[n], com=c), "66", q, s)] for s in SS]))
        print("smallest request, pause", now["AIFO 2-Step 10K"].m, now["AIFO 2-Step 10K"].pause)
    elif MODE[0] == "wsf":
        n = "WSFunded Ultra 10K"
        R.FIRMS[n + " 90"] = replace(R.FIRMS[n], split=.9)
        SS = range(1361, 1369)
        r = R.many([(v, now[n], "66", q, s) for v in (n, n + " 90") for q in N.POOLS for s in SS])
        for q in N.POOLS:
            o, w = (np.concatenate([r[(v, now[n], "66", q, s)] for s in SS]) for v in (n, n + " 90"))
            show(f"today {q}", o)
            show(f"90% split, free {q}", w, o)
            print(f"   breaks even at {(w[:, 0].mean() - o[:, 0].mean()) / o[:, 5].mean():.0%} of the fee")
    else:
        {"s1": s1, "s2": s2, "d1": s1, "d2": s2}[MODE[0]](MODE[1], now)


main()
