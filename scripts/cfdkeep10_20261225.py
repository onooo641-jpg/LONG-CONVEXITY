"""CFDKEEP10 (docs/PREREG_CFDKEEP10_20261225.md): a cushion left in the funded account; the deep search for FundingPips.
uv run python -u -m scripts.cfdkeep10_20261225 f | k | b | s2 | s "<account>" | sb | ss2"""
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdfair_20261225 as X

C, R, N, FP = X.C, X.R, X.N, X.FP
F = "docs/jx_runs/cfdkeep10_{}_20261225.txt"
KP = [(n, k) for n in (0, 4, 8) for k in (.01, .02, .03, .05)]
DIM = dict(er=(.017, .015, .013), ms=(1., .75, .5, 0.), bl=(1., .85, .7), r00=(.014, .010, .012, .0165), r0=(.011, .008, .014, .0165), r1=(.014, .011, .0165), n1=(4., 2., 8.), z=(.03, .02, .05, 9.), p2=(.03, .02, .05, 9.),
           m1=(.01, .02), m2=(.01, .02, .03), n3=(8., 4., 16.), rf3=(.024, .02), kp=((), *KP), levc=(20., 40 / 3))
BASE = {k: v[0] for k, v in DIM.items()}


def make(a, d):
    d = {**BASE, **d}
    if d["z"] < d["m1"] or d["p2"] < d["m2"]:
        return None
    tab = (tuple(d["er"] * (d["bl"] if i % 4 < 2 else 1.) * (d["ms"] if i > 3 else 1.) for i in range(8)),) if d["ms"] != 1 or d["bl"] != 1 else ()
    return replace(a, er=d["er"], tab=tab, rf00=d["r00"], rf0=d["r0"], rf1=d["r1"], n1=d["n1"], pause=d["z"], p2=0. if d["p2"] == d["z"] else d["p2"], m1=d["m1"], m2=d["m2"], n3=d["n3"], rf3=d["rf3"], kp=tuple(d["kp"]), levc=d["levc"])


def runner():
    many, fp = C.runner()
    now = R.setup(last=False)
    return many, {n: fp[FP] if n == FP else now[n] for n in (FP, *X.ACC)}


def arm(n, a, d):
    d = json.loads(d) if isinstance(d, str) else d
    if "kp" not in d:
        import scripts.cfdequal_20261225 as Q
        return Q.make(n, a, d)
    return make(a, d) if n == FP else replace(a, kp=tuple(d["kp"]))


def good(o, w):
    return N.med(w[:, 2]) <= N.med(o[:, 2]) and w[:, 3].mean() <= o[:, 3].mean() + 1e-9


def f():
    many, now = runner()
    SS, rng, o = (1301, 1302), np.random.default_rng(3), now[FP]
    b = make(o, {})
    print("the base of the grid is today's setting:", all(getattr(b, k) == getattr(o, k) for k in o.__dict__ if k != "p2") or {k: (getattr(b, k), getattr(o, k)) for k in o.__dict__ if getattr(b, k) != getattr(o, k)})
    seen, res = {}, {}

    def go(ds):
        new = {}
        for d in ds:
            x = make(o, d)
            if x is not None and x != o and x not in seen:
                seen[x] = new[x] = d
        r = many([(FP, x, 0, "66", "16-23", s) for x in (o, *new) for s in SS])
        t = r(FP, o, 0, "66", "16-23", SS)
        for x in new:
            w = r(FP, x, 0, "66", "16-23", SS)
            if good(t, w):
                res[x] = (w[:, 0].mean(), json.dumps(new[x]), C.show(w))
        return t
    t = go([{k: v[rng.integers(len(v))] for k, v in DIM.items()} for _ in range(220)])
    for _ in range(2):
        best = sorted(res.values(), key=lambda z: -z[0])[:5]
        near = [{**json.loads(z[1]), k: v} for z in best for k in DIM for v in DIM[k]] if best else [{**BASE, k: v} for k in DIM for v in DIM[k]]
        go([{**d, "kp": tuple(d["kp"])} for d in near])
    print(f"{FP}: {len(seen)} settings, {len(res)} not slower and no more cash\n   today {C.show(t)}")
    for p, d, s in sorted(res.values(), key=lambda z: -z[0])[:8]:
        print(f"   {p / t[:, 0].mean() - 1:+6.1%} {s}\n   GO|{FP}|{d}", flush=True)


def k():
    many, now = runner()
    SS = (1301, 1302)
    r = many([(n, x, 0, "66", "16-23", s) for n, a in now.items() for x in (a, *(replace(a, kp=q) for q in KP)) for s in SS])
    for n, a in now.items():
        o = r(n, a, 0, "66", "16-23", SS)
        print(f"{n}\n   today         {C.show(o)}")
        for q in KP:
            w = r(n, replace(a, kp=q), 0, "66", "16-23", SS)
            print(f"   {str(q):10s} {w[:, 0].mean() / o[:, 0].mean() - 1:+6.1%} {C.show(w)}")
            if good(o, w) and w[:, 0].mean() > o[:, 0].mean():
                print(f"   GO|{n}|{json.dumps(dict(kp=q))}", flush=True)


ACC3 = ("Audacity Ability One 10K", "BrightFunded 10K", "CMC Direct 10K")
FINE = dict(Lc=(0, 1), Lf=(0, 1), c=(1., .85, 1.15, 1.3), ms=(1., .5, 0.), bl=(1., .85, .7), f=(1., .6, .7, .8, .9), g=(1., .8, 1.25, 1.5), z=(None, .02, .05, 9.), m=(None, .02, .03), e=(None, 0, 1),
            G=(None, (4, 1.25), (8, 1.25), (8, 1.5)), ask=(0, 1))


def s(n):
    import scripts.cfdequal_20261225 as Q
    many, now = runner()
    SS, rng, o = range(1331, 1335), np.random.default_rng(4), now[n]
    seen, res = {}, {}

    def go(ds):
        new = {}
        for d in ds:
            x = Q.make(n, o, d)
            if x is not None and x != o and x not in seen:
                seen[x] = new[x] = d
        r = many([(n, x, 0, "66", "16-23", q) for x in (o, *new) for q in SS])
        t = r(n, o, 0, "66", "16-23", SS)
        for x in new:
            w = r(n, x, 0, "66", "16-23", SS)
            if good(t, w) and np.mean(w[:, 4] < 0) <= np.mean(t[:, 4] < 0) and np.median(w[:, 4]) >= np.median(t[:, 4]):
                res[x] = (w[:, 0].mean(), json.dumps(new[x]), C.show(w))
        return t
    t = go([{k: v[rng.integers(len(v))] for k, v in FINE.items()} for _ in range(160)])
    for _ in range(2):
        best = sorted(res.values(), key=lambda z: -z[0])[:5]
        near = [{**json.loads(z[1]), k: v} for z in best for k in FINE for v in FINE[k]] if best else [{k: v} for k in FINE for v in FINE[k]]
        go([{**d, "G": tuple(d["G"]) if d.get("G") else None} for d in near])
    print(f"{n}: {len(seen)} settings, {len(res)} at least as safe\n   today {C.show(t)}")
    for p, d, w in sorted(res.values(), key=lambda z: -z[0])[:8]:
        print(f"   {p / t[:, 0].mean() - 1:+6.1%} {w}\n   GO|{n}|{d}", flush=True)


def b(src="fk", SS=range(1303, 1311)):
    many, now = runner()
    go = {}
    for x in src:
        for l in open(F.format(x)):
            if "GO|" in l:
                n, d = l.strip().split("|")[1:]
                go.setdefault(n, []).append((arm(n, now[n], d), d))
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *(q for q, _ in go[n])) for s in SS])
    for n in go:
        o, ok = r(n, now[n], 0, "66", "16-23", SS), []
        print(f"{n}\n               today {C.show(o)}")
        for x, d in go[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            (p, c), bad = X.gain(o, w), X.worse(o, w)
            strict = np.median(w[:, 4]) >= np.median(o[:, 4]) and np.mean(w[:, 4] < 0) <= np.mean(o[:, 4] < 0) and c <= 0
            print(f"   {p:+6.1%} {c:+5.0%} {C.show(w)} | {bad or ('ok' if strict else 'at the edge')} {d}")
            if not bad and strict and (p >= .03 or c <= -.05 and p >= 0):
                ok.append((p, d))
        print(f"   PICK|{n}|{max(ok)[1]}" if ok else "   no arm", flush=True)


def s2(src="b", SS=range(1311, 1327)):
    many, now = runner()
    pick = {}
    for l in open(F.format(src)):
        if "PICK|" in l:
            n, d = l.strip().split("|")[1:]
            pick[n] = arm(n, now[n], {**json.loads(d), "levc": 15.8} if n == FP else d), d        # correction: never the full margin
    r = many([(n, x, z, e, q, s) for n, (c, _) in pick.items() for x in (now[n], c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n, (c, d) in pick.items():
        fail, G = [], []
        print(n, d)
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    o, w = (r(n, x, z, e, q, SS) for x in (now[n], c))
                    p, m = X.gain(o, w)
                    if e == "66":
                        G.append((p, m))
                        fail += [f"{t} {q} {y}" for y in X.worse(o, w)]
                        print(f"  {t:5s} {q} today {C.show(o)}\n{'':>12s} new   {C.show(w)} | profit {p:+.1%}, mean cash {m:+.1%}")
                    elif p < -.01:
                        fail.append(f"{t} {q} {e} profit {p:+.1%}")
        p, m = np.array(G).T
        if not (p.min() > 0 and p.mean() >= .03 or m.mean() <= -.05 and p.min() >= -.005):
            fail.append(f"gain too small (average {p.mean():+.1%}, lowest {p.min():+.1%}, cash {m.mean():+.1%})")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


def com():
    """Audacity's $10 a lot, by contract size"""
    import scripts.cfdequal_20261225 as Q
    many, now = runner()
    n, SS = ACC3[0], range(1361, 1367)
    d = next(l.strip().split("|")[2] for l in open(F.format("sb")) if "PICK|Aud" in l)
    A = {"before": now[n], "new": Q.make(n, now[n], json.loads(d))}
    CS = {"no commission": 0., "$20 a point": .5, "$10 a point": 1., "$1 a point": 10.}
    r = many([(n, replace(a, com=c), 0, "66", q, x) for a in A.values() for c in CS.values() for q in N.POOLS for x in SS])
    for t, c in CS.items():
        for q in N.POOLS:
            for w, a in A.items():
                print(f"{t:14s} {q} {w:6s} {C.show(r(n, replace(a, com=c), 0, '66', q, SS))}")


if __name__ == "__main__":
    {"f": f, "k": k, "b": b, "s2": s2, "com": com, "s": lambda: s(MODE[1]), "sb": lambda: b(["s_" + n.split()[0] for n in ACC3], range(1335, 1343)), "ss2": lambda: s2("sb", range(1343, 1359))}[MODE[0]]()
