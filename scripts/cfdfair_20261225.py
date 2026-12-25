"""CFDFAIR (docs/PREREG_CFDFAIR_20261225.md): joint re-tune of the ten other $10K accounts.
uv run python -u -m scripts.cfdfair_20261225 a0 | a1 | a2 | b | s2"""
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdfund_20261225 as D

C, R, N, FP = D.C, D.R, D.N, D.FP
F = "docs/jx_runs/cfdfair_{}_20261225.txt"
ACC = ["Finotive 1-Phase 10K", "CMC Direct 10K", "AIFO 2-Step 10K", "Blueberry Prime 10K", "WSFunded Ultra 10K", "BrightFunded 10K", "FTMO Swing 10K", "Audacity Ability One 10K", "FXIFY Pay Later 200K 10K", "Blueberry Flex 10K"]
DIM = dict(c=(.85, 1., 1.15, 1.3), f=(.75, 1., 1.25, 1.5), g=(.8, 1., 1.25, 1.5), z=(None, .03, .05, 9.), m=(None, .02, .03), e=(None, 0, 1))


def make(n, a, c, f, g, z, m, e):
    q, F0 = R.FIRMS[n], C.CAP[n]
    b, top = q.risk[1] * a.rf, D.CAP[n]
    tab = tuple(tuple(min(x * c, max(F0, x)) for x in t) for t in a.tab)
    er = min(a.er * c, max(F0 / q.risk[0], a.er))
    late = (a.cf == 0) if e is None else bool(e)
    r0, r1 = min(b * a.rf0 * f, top), min(b * a.rf2 * g, top)
    x = replace(a, tab=tab, er=er, rf0=r0 / b, rf2=r1 / b, pause=a.pause if z is None else z, cf=0. if late else .5, cf2=.5, m=a.m if m is None else m)
    return x if x.pause >= x.m else None


def runner():
    many, _ = C.runner()
    now = R.setup(fair=False)
    return many, {n: now[n] for n in ACC}


def worse(o, w):
    m = N.med
    ch = {"days": m(w[:, 2]) - m(o[:, 2]) > 1, "slow case": m(w[:, 2], .9) > 1.03 * m(o[:, 2], .9), "own cash": m(w[:, 3]) > 1.02 * m(o[:, 3]), "bad-case cash": m(w[:, 3], .95) > 1.03 * m(o[:, 3], .95), "mean cash": w[:, 3].mean() > 1.01 * o[:, 3].mean(),
          "year 1": np.median(w[:, 4]) < np.median(o[:, 4]) - .02 * abs(np.median(o[:, 4])), "red": np.mean(w[:, 4] < 0) > np.mean(o[:, 4] < 0) + .005}
    return [k for k, v in ch.items() if v]


gain = lambda o, w: (w[:, 0].mean() / o[:, 0].mean() - 1, w[:, 3].mean() / o[:, 3].mean() - 1)


def a(part):
    many, now = runner()
    SS, rng = (1101, 1102), np.random.default_rng(1)
    base = dict(c=1., f=1., g=1., z=None, m=None, e=None)
    draws = [base] + [{**base, k: v} for k in DIM for v in DIM[k] if v != base[k]] + [{k: v[rng.integers(len(v))] for k, v in DIM.items()} for _ in range(200)]
    mine = ACC[part::3]
    arms = {n: {} for n in mine}
    for n in mine:
        for d in draws:
            x = make(n, now[n], **d)
            if x is not None and x != now[n]:
                arms[n].setdefault(x, d)
    r = many([(n, x, 0, "66", "16-23", s) for n in mine for x in (now[n], *arms[n]) for s in SS])
    for n in mine:
        o, ok = r(n, now[n], 0, "66", "16-23", SS), []
        for x, d in arms[n].items():
            w = r(n, x, 0, "66", "16-23", SS)
            if N.med(w[:, 2]) <= N.med(o[:, 2]) and w[:, 3].mean() <= o[:, 3].mean() + 1e-9:
                ok.append((w[:, 0].mean(), json.dumps(d), w))
        print(f"{n}: {len(arms[n])} arms, {len(ok)} not slower and no more cash\n   today {C.show(o)}")
        for p, d, w in sorted(ok, key=lambda x: -x[0])[:8]:
            print(f"   {p / o[:, 0].mean() - 1:+6.1%} {C.show(w)}\n   GO|{n}|{d}", flush=True)


def b():
    many, now = runner()
    SS, go = range(1103, 1109), {}
    for k in range(3):
        for l in open(F.format(f"a{k}")):
            if "GO|" in l:
                n, d = l.strip().split("|")[1:]
                go.setdefault(n, []).append((make(n, now[n], **json.loads(d)), d))
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *(k for k, _ in go[n])) for s in SS])
    for n in go:
        o, ok = r(n, now[n], 0, "66", "16-23", SS), []
        print(f"{n}\n          today {C.show(o)}")
        for x, d in go[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            p, c = gain(o, w)
            bad = worse(o, w)
            print(f"   {p:+6.1%} {c:+4.0%} {C.show(w)} | {bad or 'ok'} {d}")
            if not bad and (p >= .03 or c <= -.05 and p >= 0):
                ok.append((p, d))
        print(f"   PICK|{n}|{max(ok)[1]}" if ok else "   no arm", flush=True)


def s2():
    many, now = runner()
    SS, pick = range(1109, 1121), {}
    for l in open(F.format("b")):
        if "PICK|" in l:
            n, d = l.strip().split("|")[1:]
            pick[n] = make(n, now[n], **json.loads(d)), d
    r = many([(n, x, z, e, q, s) for n, (c, _) in pick.items() for x in (now[n], c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n, (c, d) in pick.items():
        fail, G = [], []
        print(n, d)
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    o, w = (r(n, x, z, e, q, SS) for x in (now[n], c))
                    p, k = gain(o, w)
                    if e == "66":
                        G.append((p, k))
                        fail += [f"{t} {q} {y}" for y in worse(o, w)]
                        print(f"  {t:5s} {q} today {C.show(o)}\n{'':>12s} new   {C.show(w)} | profit {p:+.1%}, mean cash {k:+.1%}")
                    elif p < -.01:
                        fail.append(f"{t} {q} {e} profit {p:+.1%}")
        p, k = np.array(G).T
        if not (p.min() > 0 and p.mean() >= .03 or k.mean() <= -.05 and p.min() >= -.005):
            fail.append(f"gain too small (average {p.mean():+.1%}, lowest {p.min():+.1%}, cash {k.mean():+.1%})")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


if __name__ == "__main__":
    {"a0": lambda: a(0), "a1": lambda: a(1), "a2": lambda: a(2), "b": b, "s2": s2}[MODE[0]]()
