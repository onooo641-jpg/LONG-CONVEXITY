"""TUNEFIRST (docs/PREREG_TUNEFIRST_20261230.md): the first account's size until its first payout, when the second try is FundingPips' plan C
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.tunefirst_20261230 check | s1 | s2"""
import json
import multiprocessing as mp
import sys
from dataclasses import replace
from functools import lru_cache

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init

ARGS = sys.argv[1:]
PICKS = "docs/jx_runs/tunefirst_picks_20261230.json"
MARKS = (45, 60, 90, 120, 180, 365)


def ready():
    global G, N, T, NAMES, OWN
    G = A.G = init()
    N, T = A.N, A.T = G.N, G.T
    A.C = G.C
    NAMES = [n for n in G.W if n != G.FP]
    OWN = {n: 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in NAMES}


def rule(n, ch, fu):
    """until the first payout: ch = (challenge risk, share on messy mornings, share in phase 2), fu = (funded risk, share on messy mornings); None = today's"""
    F, old = G.W[n][0], G.W[n][2].get("rule")
    last = len(F.evals)

    def f(ph, b, clean, ev):
        x = ch if ph < last else fu
        if x is None:
            return old(ph, b, clean, ev) if old else None
        return x[0] * (1. if clean else x[1]) * (x[2] if ph and ph < last else 1.)
    return f


def first(n, p, e, z, ch, fu):
    """the first account at n with the arm's sizes, left when it fails before any payout"""
    F, a, kw, plan, mid = G.W[n]
    l, c = G.E.PASS.get(n, (None, 0.))
    k = dict(size=12770., lk=.03) if n == G.FT else {}
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    f = lambda v: G.X.firm(v, wk=0, brk=False, lo=.002, **{"size": v.size, "lk": 0., **k})
    t = lambda v: v and (f(v[0]), q(v[1]), v[2])
    if fu is not None and not fu[1]:
        a = replace(a, st=1, ask=True)                                       # clean mornings only: the smallest trade starts the payout clock, the payout is asked for on its day
    if ch is not None or fu is not None:
        kw = {**kw, "rule": rule(n, ch, fu)}
    return G.R.run_q(p, f(F), q(a), e, G=plan, later=t(G.L[n][l]) if l else None, cushion=c, mid=t(mid), quit=lambda t, ev, fail: fail and not A.paid(ev), **kw)


def life(n, ch, fu, p, e="66", z=False):
    ev, gone, lo = first(n, p, e, z, ch, fu)
    ev = list(ev) + (A.plan_c(p, gone[0], ev, e, z) if gone else [])
    return sorted(ev, key=lambda y: y[0]), lo


@lru_cache(4)
def paths(q, sd, m):
    return T.paths_y(q, sd, m, A.WEEKS)


def job(j):
    n, ch, fu, q, z, sd, e, m = j
    return j, np.array([A.totals(*life(n, ch, fu, p, e, z), OWN[n]) for p in paths(q, sd, m)], float)


def pool(J):
    J = sorted(dict.fromkeys(J), key=lambda j: (j[3], j[5], j[4], j[6], str(j)))
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, J, chunksize=2))


def worse(o, x, tol=0.):
    f = [("first-year average", x[:, 0].mean() >= o[:, 0].mean()), ("typical first year", np.median(x[:, 0]) >= np.median(o[:, 0])), ("average day", x[:, 1].mean() <= o[:, 1].mean()), ("below zero", np.mean(x[:, 0] < 0) <= np.mean(o[:, 0] < 0))]
    f += [(f"paid by day {m}", np.mean(x[:, 1] <= m) >= np.mean(o[:, 1] <= m) - .01) for m in MARKS]
    return [k for k, ok in f if not ok]


def gain(o, x):
    return x[:, 0].mean() / o[:, 0].mean() - 1, o[:, 1].mean() - x[:, 1].mean(), np.mean(x[:, 1] < 365) - np.mean(o[:, 1] < 365)


def line(x):
    return (f"first year {x[:, 0].mean():6,.0f} (typical {np.median(x[:, 0]):6,.0f}) | below zero {np.mean(x[:, 0] < 0):4.0%} | first payout average day {x[:, 1].mean():4.0f}, paid by day {'/'.join(map(str, MARKS))}: "
            f"{'/'.join(f'{np.mean(x[:, 1] <= m):.0%}' for m in MARKS)} | two years {x[:, 3].mean():6,.0f}")


def challenge(n):
    r = (.005, .0075) if n == G.BF else (.010, .014, .019, .024)
    return [(a, m, q) for a in r for m in (0., .5, 1.) for q in ((1., .7) if len(G.W[n][0].evals) > 1 else (1.,))]


def funded(n):
    r = (.005, .0075) if n == G.BF else (.0035, .005, .0075) if "FXIFY" in n else (.007, .010, .014, .0165) if n == G.FI else (.007, .010, .014, .019, .024)
    return [(a, m) for a in r for m in (0., 1.)]


def name(ch, fu):
    c = "challenge as today" if ch is None else f"challenge {ch[0]:.2%}, messy x{ch[1]:g}, phase 2 x{ch[2]:g}"
    return c + (" | funded as today" if fu is None else f" | funded {fu[0]:.2%}, messy x{fu[1]:g}")


def chk(j):
    """today's sizes through this program = the table on the dashboard; and a changed size must show"""
    n, q = j
    ps = paths(q, 2790, 40)
    same = lambda a, b: sorted((t, round(float(v), 6)) for t, v in a) == sorted((t, round(float(v), 6)) for t, v in b)
    a = sum(not same(life(n, None, None, p)[0], A.life(n, "B", p)[0]) for p in ps)
    F, old = G.W[n][0], G.W[n][2].get("rule")
    b = sum(not same(life(n, (.007, 0., 1.), None, p)[0], A.life(n, "B", p)[0]) for p in ps)
    c = sum(not same(life(n, None, (.0045, 0.), p)[0], A.life(n, "B", p)[0]) for p in ps)
    return j, a, b, c, len(ps)


if __name__ == "__main__":
    ready()
    if ARGS[0] == "check":
        for n in NAMES:
            a = G.W[n][1]
            print(f"{n:26s} st {a.st} ask {a.ask} cf {a.cf} cf2 {a.cf2} rule {'yes' if G.W[n][2].get('rule') else 'no '} | today's risk: challenge {G.W[n][0].risk[0] * a.er:.2%}, funded before / after the first payout "
                  f"{G.W[n][0].risk[1] * a.rf0 * a.rf:.2%} / {G.W[n][0].risk[1] * a.rf * a.rf2:.2%}, size limits {a.lv or G.W[n][0].lev}, phases {len(G.W[n][0].evals)}")
        with mp.get_context("fork").Pool(4) as P:
            for (n, q), a, b, c, m in P.imap(chk, [(n, q) for n in NAMES for q in N.POOLS], chunksize=1):
                print(f"{n:26s} {q}: today's sizes {a} of {m} differ from the dashboard's program; a smaller challenge {b}, a smaller funded size {c} differ (must be more than 0)")
    if ARGS[0] == "s1":
        S1 = [("16-23", False, s, "66", 250) for s in range(2847, 2851)]
        get = lambda r, *k: np.concatenate([r[(*k, *s)] for s in S1])
        r = pool([(n, ch, None, *s) for n in NAMES for ch in [None] + challenge(n) for s in S1])
        step1 = {}
        for n in NAMES:
            o = get(r, n, None, None)
            c = [(get(r, n, ch, None), ch) for ch in challenge(n)]
            ok = [(x[:, 0].mean(), ch) for x, ch in c if not worse(o, x)]
            step1[n] = max(ok)[1] if ok else None
        r2 = pool([(n, step1[n], fu, *s) for n in NAMES for fu in funded(n) for s in S1])
        picks = {}
        for n in NAMES:
            o = get(r, n, None, None)
            print(f"\n## {n}, own money ${OWN[n] - .5:.0f}\n   today {line(o)}")
            c = [(get(r, n, ch, None), ch, None) for ch in challenge(n)]
            for x, ch, fu in sorted(c, key=lambda y: -y[0][:, 0].mean())[:4]:
                print(f"   {name(ch, fu):72s} {line(x)} | {gain(o, x)[0]:+.1%}, {gain(o, x)[1]:+.0f} days, {gain(o, x)[2]:+.1%} | {'worse: ' + ', '.join(worse(o, x)) if worse(o, x) else 'nothing worse'}")
            print(f"   -> {name(step1[n], None)}")
            d = [(get(r2, n, step1[n], fu), step1[n], fu) for fu in funded(n)]
            for x, ch, fu in sorted(d, key=lambda y: -y[0][:, 0].mean())[:4]:
                print(f"   {name(ch, fu):72s} {line(x)} | {gain(o, x)[0]:+.1%}, {gain(o, x)[1]:+.0f} days, {gain(o, x)[2]:+.1%} | {'worse: ' + ', '.join(worse(o, x)) if worse(o, x) else 'nothing worse'}")
            al = [(x[:, 0].mean(), ch, fu, x) for x, ch, fu in c + d if not worse(o, x)]
            if al:
                _, ch, fu, x = max(al, key=lambda y: y[0])
                g = gain(o, x)
                if g[0] >= .03 or g[1] >= 5 or g[2] >= .03:
                    picks[n] = (ch, fu)
            print(f"   GO|{n}|{name(*picks[n]) if n in picks else 'closed'}")
        json.dump(picks, open(PICKS, "w"), indent=0)
    if ARGS[0] == "s2":
        picks = {n: tuple(tuple(v) if v else None for v in x) for n, x in json.load(open(PICKS)).items()}
        picks[G.CMC] = (None, (.010, 0.))                                      # amendment 1
        sd = range(2851, 2855)
        cells = [(q, z, e) for q in N.POOLS for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad"))]
        r = pool([(n, *a, q, z, s, e, 500) for n, k in picks.items() for a in ((None, None), k) for q, z, e in cells for s in sd])
        for n, k in picks.items():
            get = lambda a, q, z, e: np.concatenate([r[(n, *a, q, z, s, e, 500)] for s in sd])
            bad, g, two = [], [], []
            print(f"\n## {n}, own money ${OWN[n] - .5:.0f}: {name(*k)}")
            for q, z, e in cells:
                o, x = get((None, None), q, z, e), get(k, q, z, e)
                c = f"{q} {'quick' if z else 'slow'} {'57%' if e == '66' else e}"
                if e == "66":
                    bad += [f"{c}: {w}" for w in worse(o, x)]
                    g.append(gain(o, x))
                    two.append(x[:, 3].mean() / o[:, 3].mean() - 1)
                    print(f"   {c:16s} today {line(o)}\n   {'':16s} new   {line(x)} | {g[-1][0]:+.1%}, {g[-1][1]:+.0f} days, {g[-1][2]:+.1%}")
                else:
                    bad += [f"{c}: first-year average"] if x[:, 0].mean() < o[:, 0].mean() else []
                    print(f"   {c:16s} first year {o[:, 0].mean():,.0f} -> {x[:, 0].mean():,.0f}, paid within a year {np.mean(o[:, 1] < 365):.0%} -> {np.mean(x[:, 1] < 365):.0%}")
            g = np.mean(g, 0)
            bad += [] if g[0] >= .03 or g[1] >= 5 or g[2] >= .03 else ["gain too small"]
            bad += ["two years"] if np.mean(two) < -.02 else []
            print(f"RESULT|{n}|{'FAIL' if bad else 'PASS'}|{name(*k)}|average of four cells: first year {g[0]:+.1%}, {g[1]:+.0f} days, paid within a year {g[2] * 100:+.1f} points, two years {np.mean(two):+.1%}|{'; '.join(bad)}")
