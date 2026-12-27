"""CFDFLEX2 (docs/PREREG_CFDFLEX2_20261227.md): COSTLIM=1 uv run python -u -m scripts.cfdflex2_20261227 cal | s1a PRODUCT | s1b | s2"""
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdstep_20261226 as T

C, R, N, X, FP, DAY = T.C, T.R, T.N, T.X, T.FP, T.DAY
CACHE = "/tmp/claude-0/s/310140017339/scratchpad/flex2.pkl"
BASE = dict(size=1e4, first=-1, wait=(4, 2), pwait=(2, 1), proc=(3, 1), arrive=(5, 2), news="5", minpay=.01, daybal=True)
PROD = {
    "flex95": R.Firm(70., ((.10, .04, .12, 1, 3), (.08, .04, .12, 1, 3)), .04, .12, .95, (.01, .01), (13.3, 15.84), 14, **BASE),
    "flex80": R.Firm(64., ((.10, .04, .12, 1, 0), (.08, .04, .12, 1, 0)), .04, .12, .80, (.01, .01), (13.3, 15.84), 14, **BASE),
    "standard": R.Firm(72., ((.08, .05, .10, 3, 0), (.05, .05, .10, 3, 0)), .05, .10, .80, (.01, .01), (13.3, 15.84), 14, **BASE),
    "pro": R.Firm(55., ((.06, .03, .06, 0, 0), (.06, .03, .06, 0, 0)), .03, .06, .80, (.01, .01), (13.3, 15.84), 7, **BASE),
}


def arm(x):
    er, ph2, rf, pause, m = x
    return R.Arm(er=er * 100, ph2=ph2, rf=rf * 100, pause=pause, m=m, cf=.5, ask=True, st=1, nwait=True)


def grid(n):
    g = [x for x in itertools.product((.014, .017, .02, .024), (.7, 1.), (.014, .017, .02, .025), (.05, .08, .12), (.01, .03, .05)) if n != "pro" or max(x[0], x[2]) <= .025]
    return [g[i] for i in np.random.default_rng(1).choice(len(g), 40, replace=False)]


def job(j):
    key, v, M, z, e, q, s = j                                                # v = (product, settings, fee factor) or None; M None = never, "A" = from the start
    f = lambda x: (x[0], C.ends(*x, z))
    rungs = [f(V[FP])]
    if v:
        F = PROD[v[0]]
        two = f((replace(F, fee=F.fee * v[2]), arm(v[1])))
        rungs = [two] if M == "A" else [*rungs, two]
    out = []
    for p in N.paths(q, s):
        w = T.Step(p, rungs, e, None if M == "A" else M)
        ev, req, lo = w.run()
        out.append((*N.stats((ev, req, lo)), w.big_days / w.days))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} slow {N.med(o[:, 2], .9):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} mean {o[:, 3].mean():4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | new account {o[:, 8].mean():4.0%} of days"

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    if ARGS[0] == "cal":
        print("funded cap in the plan", N._P["cap"])
        F = R.Firm(77., ((.12, .02, .12, 0, 0),), .02, .12, .80, (.01, .01), (15.8, 15.84), 14, **BASE)
        a = R.Arm(er=1.7, rf=1.1, pause=.03, cf=.5, ask=True, st=1, nwait=True)
        b = replace(V[FP][1], er=.017, rf00=.011, rf0=.011, rf1=.011, lv00=15.84, v3=False, rs=0, now=False)
        for q in N.POOLS:
            x, y = (np.array([N.stats(C.World(p, *w, "66", None).run()) for p in N.paths(q, 1700)]) for w in ((F, a), (None, b)))
            print(q, "generic", R.show(R.key(x)), "\n      plan's  ", R.show(R.key(y)), f"| profit {x[:, 0].mean() / y[:, 0].mean() - 1:+.1%}")
    if ARGS[0] == "s1a":
        n = ARGS[1]
        r = many([("o", None, None, 0, "66", "16-23", 1701)] + [(x, (n, x, 1.), 8, 0, "66", "16-23", 1701) for x in grid(n)])
        o = r.pop("o")
        print(n, "plan", show(o))
        top = sorted(r, key=lambda x: -r[x][:, 0].mean())
        for x in top[:6]:
            print(f"  {x} {show(r[x])} | {r[x][:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, r[x]) or 'not worse'}")
        try:
            d = pickle.load(open(CACHE, "rb"))
        except FileNotFoundError:
            d = {}
        d[n] = [(r[x][:, 0].mean() / o[:, 0].mean() - 1, x) for x in top[:8]]
        pickle.dump(d, open(CACHE, "wb"))
    if ARGS[0] in ("s1b", "A"):
        d = sorted(((g, n, x) for n, v in pickle.load(open(CACHE, "rb")).items() for g, x in v if g >= .05), reverse=True)
        SS, Ms = range(1702, 1705), (4, 8, 16) if ARGS[0] == "s1b" else ("A",)
        d = d[:8 if ARGS[0] == "s1b" else 4]
        r = many([(("o", s), None, None, 0, "66", "16-23", s) for s in SS] + [((n, x, M, s), (n, x, 1.), M, 0, "66", "16-23", s) for _, n, x in d for M in Ms for s in SS])
        o, ok = np.concatenate([r["o", s] for s in SS]), []
        print("plan", show(o))
        for _, n, x in d:
            for M in Ms:
                w = np.concatenate([r[n, x, M, s] for s in SS])
                g, bad = w[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, w)
                print(f"  {n} {x} M={M} {show(w)} | {g:+.1%} {bad or 'not worse'}")
                ok += [(g, n, x, M)] if not bad and g >= .05 else []
        print("PICK", max(ok, key=lambda v: v[0]) if ok else "none")
        if ok and ARGS[0] == "s1b":
            pickle.dump(max(ok, key=lambda v: v[0]), open(CACHE + ".pick", "wb"))
    if ARGS[0] == "s2":
        _, n, x, M = pickle.load(open(CACHE + ".pick", "rb"))
        SS, fail, up = range(1711, 1717), [], []
        E = ARGS[1:] or ["66", "full", "bad"]
        J = [((f, z, e, q, s), (n, x, f) if f else None, M if f else None, z, e, q, s) for f in ((0, 1.) if E != ["price"] else (0, 1.3)) for z in (0, 1) for e in (E if E != ["price"] else ["66"]) for q in N.POOLS for s in SS]
        r = many(J)
        print(n, x, "M", M)
        for z, q, e in itertools.product((0, 1), N.POOLS, E if E != ["price"] else ["66"]):
            o, w = (np.concatenate([r[f, z, e, q, s] for s in SS]) for f in ((0, 1.) if E != ["price"] else (0, 1.3)))
            g = w[:, 0].mean() / o[:, 0].mean() - 1
            bad = X.worse(o, w) + (["profit"] if g < 0 else []) if e == "66" else ["profit"] if g < -.01 else []
            fail += bad
            up += [g] if e == "66" else []
            print(f"{q} {('slow', 'quick')[z]:5s} {e:4s} now {show(o)}\n{'':17s} new {show(w)} | {g:+.1%} {bad or 'ok'}")
        if up:
            print(f"average {np.mean(up):+.1%}", "FAIL " + ", ".join(sorted(set(fail))) if fail or np.mean(up) < .05 else "OK so far")
