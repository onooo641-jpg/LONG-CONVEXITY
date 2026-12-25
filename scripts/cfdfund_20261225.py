"""CFDFUND (docs/PREREG_CFDFUND_20261225.md): funded size by balance until the first payout, $10K accounts.
uv run python -u -m scripts.cfdfund_20261225 a | b | s2"""
import itertools
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdstate_20261225 as C

R, N, FP = C.R, C.N, C.FP
CAP = {FP: .0165, "WSFunded Ultra 10K": .024, "Blueberry Flex 10K": .0075, "Blueberry Prime 10K": .033, "Finotive 1-Phase 10K": .0165, "BrightFunded 10K": .033, "FTMO Swing 10K": .033, "AIFO 2-Step 10K": .033,
       "CMC Direct 10K": .033, "Audacity Ability One 10K": .024, "FXIFY Pay Later 200K 10K": .033}
F = "docs/jx_runs/cfdfund_{}_20261225.txt"


def runner():
    many, now = C.runner()                                                  # C.runner sets today's arms without CFDSTATE
    new = R.setup(ahead=False, fair=False)
    return many, {n: now[n] if n == FP else new[n] for n in CAP}


def risk(n, a):
    return a.rf00 if n == FP else R.FIRMS[n].risk[1] * a.rf0 * a.rf


def a():
    many, now = runner()
    SS = (961, 962)
    arms = {}
    for n in CAP:
        cut = lambda x: min(x, CAP[n] / risk(n, now[n]))
        arms[n] = sorted({tuple(cut(x) for x in t) for t in itertools.product((.4, .6, .8, 1.), (.8, 1., 1.25, 1.5), (1., 1.25, 1.5, 1.9)) if t[0] <= t[1] <= t[2]} - {(1., 1., 1.)})
    r = many([(n, x, 0, "66", "16-23", s) for n in CAP for x in (now[n], *(replace(now[n], fb=t) for t in arms[n])) for s in SS])
    for n in CAP:
        b = r(n, now[n], 0, "66", "16-23", SS)
        print(f"{n}: today's risk {risk(n, now[n]):.3%}, {len(arms[n])} triples\n   today            {C.show(b)}")
        ok = []
        for t in arms[n]:
            w = r(n, replace(now[n], fb=t), 0, "66", "16-23", SS)
            if w[:, 0].mean() >= .97 * b[:, 0].mean() and N.med(w[:, 2]) <= 1.03 * N.med(b[:, 2]):
                ok.append((w[:, 3].mean(), t, w))
        for m, t, w in sorted(ok, key=lambda x: x[0])[:5]:
            print(f"   {'/'.join(f'{x:.2f}' for x in t)}   {C.show(w)}\n   GO|{n}|{json.dumps(t)}", flush=True)


def b(k):
    """k = 0 / 1: half of the accounts each"""
    many, now = runner()
    SS = range(963, 967)
    go = {n: [] for n in list(CAP)[int(k)::2]}
    for l in open(F.format("a")):
        if "GO|" in l and l.split("|")[1] in go:
            go[l.split("|")[1]].append(tuple(json.loads(l.strip().split("|")[2])))
    tabs, cur = {n: [now[n].tab] for n in CAP}, None
    td = lambda s: (float(s.split(", day ")[1].split("(")[0]), float(s.split("mean ")[1].split(",")[0]))
    fit = {(x.split("|")[1], x.split("|")[2]): tuple(map(tuple, json.loads(x.strip().split("|")[3]))) for x in open(C.OUT) if "FIT|" in x}
    for l in open("docs/jx_runs/cfdstate_s1_20261225.txt"):
        if l[0] != " ":
            cur = l.strip()
        elif l.startswith("   today"):
            t0 = td(l)
        elif l.startswith("   price"):
            d, m = td(l)
            t = fit[(cur, l.split()[1])]
            if m <= .95 * t0[1] and d <= 1.1 * t0[0] and t not in tabs[cur]:
                tabs[cur].append(t)
    arms = {n: sorted({replace(now[n], fb=t, tab=q, pause=z) for t in go[n] for q in tabs[n] for z in (now[n].pause, .02, .04)}, key=str) for n in go}
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *arms[n]) for s in SS])
    for n in go:
        b0 = r(n, now[n], 0, "66", "16-23", SS)
        print(f"{n}: {len(arms[n])} arms, {len(tabs[n])} tables\n   today  {C.show(b0)}")
        near, ok = [], {}
        for x in arms[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            bad = C.worse(b0, w)
            if w[:, 3].mean() <= .95 * b0[:, 3].mean():
                near.append((len(bad), w[:, 3].mean(), bad, C.show(w)))
                if not bad:
                    ok[x] = w[:, 3].mean()
        for q in sorted(near, key=lambda q: q[:2])[:2]:
            print(f"   near   {q[3]} | {q[2] or 'ok'}")
        if ok:
            c = min(ok, key=ok.get)
            print(f"   PICK|{n}|{json.dumps(dict(fb=c.fb, tab=c.tab, pause=c.pause))}", flush=True)
        else:
            print("   no arm", flush=True)


def s2():
    many, now = runner()
    SS, pick = range(967, 979), {}
    for h in ("b0", "b1"):
        for l in open(F.format(h)):
            if "PICK|" in l:
                n, t = l.strip().split("|")[1:]
                t = json.loads(t)
                pick[n] = replace(now[n], fb=tuple(t["fb"]), tab=tuple(map(tuple, t["tab"])), pause=t["pause"])
    r = many([(n, x, z, e, q, s) for n, c in pick.items() for x in (now[n], c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n, c in pick.items():
        fail = []
        print(n, f"funded x {c.fb}, pause {c.pause}, table {c.tab}")
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    o, w = (r(n, x, z, e, q, SS) for x in (now[n], c))
                    g = w[:, 0].mean() / o[:, 0].mean() - 1
                    x = C.worse(o, w) + (["mean cash"] if w[:, 3].mean() >= o[:, 3].mean() else []) if e == "66" else ["profit"] if g < -.01 else []
                    fail += [f"{t} {e} {q} {y}" for y in x]
                    if e == "66":
                        print(f"  {t:5s} {q} today {C.show(o)}\n{'':>12s} new   {C.show(w)} | profit {g:+.1%}, mean cash {w[:, 3].mean() / o[:, 3].mean() - 1:+.0%}")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


if __name__ == "__main__":
    {"a": a, "b0": lambda: b(0), "b1": lambda: b(1), "s2": s2}[MODE[0]]()
