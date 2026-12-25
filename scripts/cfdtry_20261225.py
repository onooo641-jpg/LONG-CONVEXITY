"""CFDTRY (docs/PREREG_CFDTRY_20261225.md): safer challenges only after failed tries, FundingPips $10K.
uv run python -u -m scripts.cfdtry_20261225 s1 | s2"""
import json
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdstate_20261225 as C

N, FP = C.N, C.FP
OUT = "docs/jx_runs/cfdtry_s1_20261225.txt"


def spent(o):
    c = o[:, 3]
    return "enough: " + ", ".join(f"${m} {np.mean(c <= m):.0%}" for m in (78, 155, 232, 310, 400))


def s1():
    many, now = C.runner()
    SS, b0 = range(981, 987), now[FP]
    arms = {}
    for l in open(C.OUT):
        if f"FIT|{FP}|" in l and l.split("|")[2] in ("0.01", "0.015", "0.025", "0.03", "0.035"):
            for k in (1.5, 2.5, 3.4):
                arms[replace(b0, tab=tuple(map(tuple, json.loads(l.strip().split("|")[3]))), tk=k)] = f"above {k} fees, price {l.split('|')[2]}"
    r = many([(FP, a, 0, "66", "16-23", s) for a in (b0, *arms) for s in SS])
    b = r(FP, b0, 0, "66", "16-23", SS)
    print(f"today                        {C.show(b)} | {spent(b)}")
    ok = []
    for a, t in arms.items():
        w = r(FP, a, 0, "66", "16-23", SS)
        x = C.worse(b, w)
        print(f"{t:28s} {C.show(w)} | {spent(w)} | {x or 'ok'}")
        if not x and N.med(w[:, 3], .95) <= .9 * N.med(b[:, 3], .95):
            ok.append((N.med(w[:, 3], .95), w[:, 3].mean(), t, a))
    if ok:
        c = min(ok, key=lambda x: x[:2])
        print("PICK|" + json.dumps(dict(tab=c[3].tab, tk=c[3].tk)))
    else:
        print("no arm")


def s2():
    many, now = C.runner()
    SS, b0 = range(987, 999), now[FP]
    t = json.loads(next(l for l in open(OUT) if l.startswith("PICK|")).strip().split("|")[1])
    c, fail = replace(b0, tab=tuple(map(tuple, t["tab"])), tk=t["tk"]), []
    r = many([(FP, x, z, e, q, s) for x in (b0, c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for z, t in enumerate(("slow", "quick")):
        for e in ("66", "full", "bad"):
            for q in N.POOLS:
                o, w = (r(FP, x, z, e, q, SS) for x in (b0, c))
                g = w[:, 0].mean() / o[:, 0].mean() - 1
                x = C.worse(o, w) + (["bad case not lower"] if N.med(w[:, 3], .95) >= N.med(o[:, 3], .95) else []) if e == "66" else ["profit"] if g < -.01 else []
                fail += [f"{t} {e} {q} {y}" for y in x]
                if e == "66":
                    print(f"{t:5s} {q} today {C.show(o)} | {spent(o)}\n{'':>11s} new   {C.show(w)} | {spent(w)} | profit {g:+.1%}")
    print("RESULT", "PASS" if not fail else "FAIL: " + "; ".join(fail))


if __name__ == "__main__":
    {"s1": s1, "s2": s2}[MODE[0]]()
