"""CFDEQUAL (docs/PREREG_CFDEQUAL_20261225.md): one size standard and one search depth for all $10K accounts.
uv run python -u -m scripts.cfdequal_20261225 a "<account>" | b | s2 | fp"""
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdfair_20261225 as X

D, C, R, N, FP = X.D, X.C, X.R, X.N, X.FP
F = "docs/jx_runs/cfdequal_{}_20261225.txt"
ACC = X.ACC
STD = {"FTMO Swing 10K": 10., "WSFunded Ultra 10K": 40 / 3, "BrightFunded 10K": 40 / 3, "Finotive 1-Phase 10K": 12., "Audacity Ability One 10K": 20., "FXIFY Pay Later 200K 10K": 20 / 3}
TOP = {n: min(D.CAP[n], .025) for n in ACC} | {"FXIFY Pay Later 200K 10K": .0075}
DIM = dict(Lc=(0, 1), Lf=(0, 1), c=(1., .6, .7, .85, 1.15, 1.3), ms=(1., .5, 0.), bl=(1., .7), f=(1., .6, .75, 1.25, 1.5), g=(1., .6, .8, 1.25, 1.5), z=(None, .02, .03, .05, 9.), m=(None, .02, .03), e=(None, 0, 1),
           G=(None, (4, 1.25), (4, 1.5), (8, 1.5), (16, 1.5)), ask=(0, 1))
BASE = {k: v[0] for k, v in DIM.items()}


def make(n, a, d):
    q, d = R.FIRMS[n], {**BASE, **d}
    b, top, cc = q.risk[1] * a.rf, TOP[n], C.CAP[n]
    lv = (STD.get(n, q.lev[0]) if d["Lc"] else q.lev[0], STD.get(n, q.lev[1]) if d["Lf"] else q.lev[1])
    if a.tab or d["ms"] != 1 or d["bl"] != 1:
        t = a.tab or tuple((q.risk[0] * a.er * (a.ph2 if k else 1.),) * 8 for k in range(len(q.evals)))
        tab = tuple(tuple(min(x * d["c"] * (d["bl"] if i % 4 < 2 else 1.) * (d["ms"] if i > 3 else 1.), max(cc, x)) for i, x in enumerate(p)) for p in t)
    else:
        tab = ()
    er = min(a.er * d["c"], max(cc / q.risk[0], a.er))
    late = a.cf == 0 if d["e"] is None else bool(d["e"])
    r0, r1 = min(b * a.rf0 * d["f"], max(top, b * a.rf0)), min(b * a.rf2 * d["g"], max(top, b * a.rf2))
    z, m = a.pause if d["z"] is None else d["z"], a.m if d["m"] is None else d["m"]
    if d["G"] is None:
        g2 = a.g2
    else:
        x = min(d["G"][1], max(top / r1, 1.))
        g2 = (d["G"][0], x, z) if x > 1.01 else ()
    x = replace(a, tab=tab, er=er, rf0=r0 / b, rf2=r1 / b, pause=z, cf=0. if late else .5, cf2=.5, m=m, g2=g2, lv=() if lv == tuple(q.lev) else lv, ask=a.ask or bool(d["ask"]))
    return x if z >= m else None


def runner():
    many, _ = C.runner()
    now = R.setup(equal=False)
    return many, {n: now[n] for n in ACC}


def a(n):
    many, now = runner()
    SS, rng, o = (1201, 1202), np.random.default_rng(2), now[n]
    seen, res = {}, {}

    def go(ds):
        new = {}
        for d in ds:
            x = make(n, o, d)
            if x is not None and x != o and x not in seen:
                seen[x] = new[x] = d
        r = many([(n, x, 0, "66", "16-23", s) for x in (o, *new) for s in SS])
        b = r(n, o, 0, "66", "16-23", SS)
        for x in new:
            w = r(n, x, 0, "66", "16-23", SS)
            if N.med(w[:, 2]) <= N.med(b[:, 2]) and w[:, 3].mean() <= b[:, 3].mean() + 1e-9:
                res[x] = (w[:, 0].mean(), json.dumps(new[x]), C.show(w))
        return b
    b = go([{k: v[rng.integers(len(v))] for k, v in DIM.items()} for _ in range(220)])
    for _ in range(2):
        best = sorted(res.values(), key=lambda t: -t[0])[:5]
        near = [{**json.loads(t[1]), k: v} for t in best for k in DIM for v in DIM[k]] if best else [{**BASE, k: v} for k in DIM for v in DIM[k]]
        go([{**d, "G": tuple(d["G"]) if d["G"] else None} for d in near])
    print(f"{n}: {len(seen)} settings, {len(res)} not slower and no more cash\n   today {C.show(b)}")
    for p, d, t in sorted(res.values(), key=lambda t: -t[0])[:8]:
        print(f"   {p / b[:, 0].mean() - 1:+6.1%} {t}\n   GO|{n}|{d}", flush=True)


def b(names=ACC):
    many, now = runner()
    SS, go = range(1203, 1211), {}
    for n in names:
        for l in open(F.format("a_" + n.split()[0] + n.split()[1])):
            if "GO|" in l:
                d = l.strip().split("|")[2]
                go.setdefault(n, []).append((make(n, now[n], json.loads(d)), d))
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *(k for k, _ in go[n])) for s in SS])
    for n in go:
        o, ok = r(n, now[n], 0, "66", "16-23", SS), []
        print(f"{n}\n               today {C.show(o)}")
        for x, d in go[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            (p, c), bad = X.gain(o, w), X.worse(o, w)
            print(f"   {p:+6.1%} {c:+5.0%} {C.show(w)} | {bad or 'ok'} {d}")
            if not bad and (p >= .03 or c <= -.05 and p >= 0):
                ok.append((p, d))
        print(f"   PICK|{n}|{max(ok)[1]}" if ok else "   no arm", flush=True)


def safer():
    """addendum: the second pick, from the stage 1b histories"""
    many, now = runner()
    SS, go = range(1203, 1211), {"FXIFY Pay Later 200K 10K": [], "WSFunded Ultra 10K": []}
    for n in go:
        for l in open(F.format("a_" + n.split()[0] + n.split()[1])):
            if "GO|" in l:
                d = l.strip().split("|")[2]
                go[n].append((make(n, now[n], json.loads(d)), d))
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *(k for k, _ in go[n])) for s in SS])
    m, red = N.med, lambda w: np.mean(w[:, 4] < 0)
    for n in go:
        o, ok = r(n, now[n], 0, "66", "16-23", SS), []
        for x, d in go[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            p = X.gain(o, w)[0]
            if p >= .03 and not C.worse(o, w) and w[:, 3].mean() <= o[:, 3].mean() and red(w) <= red(o) - .003:
                ok.append((p, d))
                print(f"   {p:+6.1%} {C.show(w)} {d}")
        print(f"   PICK|{n}|{max(ok)[1]}" if ok else f"   {n}: no arm", flush=True)


def s2(src="b", SS=range(1211, 1223), fixed=None):
    many, now = runner()
    pick, W = {}, "WSFunded Ultra 10K"
    for l in open(F.format(src)):
        if "PICK|" in l:
            n, d = l.strip().split("|")[1:]
            pick[n] = make(n, now[n], json.loads(d)), d
    if fixed:
        pick = {n: (make(n, now[n], {**json.loads(pick[n][1]), **c}), str(c)) for n, c in fixed.items() if n in pick}
    q = R.FIRMS[W]
    R.FIRMS[W + " strict"] = replace(q, evals=tuple((t, dl, m, md, 4) for t, dl, m, md, _ in q.evals), pdays=4)
    cells = [(n, n, e) for n in pick for e in ("66", "full", "bad")] + ([(W, W + " strict", "66")] if W in pick else [])
    r = many([(v, x, z, e, q, s) for n, v, e in cells for x in (now[n], pick[n][0]) for z in (0, 1) for q in N.POOLS for s in SS])
    for n, (c, d) in pick.items():
        fail, G = [], []
        print(n, d)
        for z, t in enumerate(("slow", "quick")):
            for _, v, e in [x for x in cells if x[0] == n]:
                for q in N.POOLS:
                    o, w = (r(v, x, z, e, q, SS) for x in (now[n], c))
                    p, k = X.gain(o, w)
                    if v != n:
                        print(f"  {t:5s} {q} strict today {C.show(o)}\n{'':>19s} new   {C.show(w)} | profit {p:+.1%}")
                        if p < 0 or N.med(w[:, 2]) > N.med(o[:, 2]) + 1:
                            fail.append(f"{t} {q} strict reading {p:+.1%}")
                    elif e == "66":
                        G.append((p, k))
                        fail += [f"{t} {q} {y}" for y in X.worse(o, w)]
                        print(f"  {t:5s} {q} today {C.show(o)}\n{'':>12s} new   {C.show(w)} | profit {p:+.1%}, mean cash {k:+.1%}")
                    elif p < -.01:
                        fail.append(f"{t} {q} {e} profit {p:+.1%}")
        p, k = np.array(G).T
        if not (p.min() > 0 and p.mean() >= .03 or k.mean() <= -.05 and p.min() >= -.005):
            fail.append(f"gain too small (average {p.mean():+.1%}, lowest {p.min():+.1%}, cash {k.mean():+.1%})")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


def fp():
    many, now = C.runner()
    o, SS = now[FP], range(1211, 1217)
    c = replace(o, levc=40 / 3)
    r = many([(FP, x, 0, e, q, s) for x in (o, c) for e in ("66", "bad") for q in N.POOLS for s in SS])
    for e in ("66", "bad"):
        for q in N.POOLS:
            for t, x in (("today, 20x", o), ("13.3x", c)):
                print(f"FundingPips {e:3s} {q} {t:10s} {C.show(r(FP, x, 0, e, q, SS))}", flush=True)


if __name__ == "__main__":
    {"a": lambda: a(MODE[1]), "b": b, "b_cmc": lambda: b(["CMC Direct 10K"]), "s2_cmc": lambda: s2("b_cmc"), "s2": s2, "safer": safer, "s3": lambda: s2("safer", range(1231, 1247)), "fx": lambda: s2("safer", range(1231, 1247), {"FXIFY Pay Later 200K 10K": dict(c=1.)}), "fin": lambda: s2("b", range(1231, 1247), {"Finotive 1-Phase 10K": dict(G=None)}), "fp": fp}[MODE[0]]()
