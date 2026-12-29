"""SWITCH (docs/PREREG_SWITCH_20261229.md): the running account changes to the stronger version after a payout, once payouts are far enough ahead of fees.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.switch_20261229 check | s1 | s2 | audit"""
import sys
from dataclasses import replace

ARGS = sys.argv[1:]
sys.argv = ["x"]

import numpy as np

import scripts.extras_20261229 as E

R, N, M, X, G, sub = E.R, E.N, E.M, E.X, E.G, E.sub
FT, FI = E.FT, E.FI
SW = {FT: False, FI: False}                                                 # True = the switch passed (set after stage 2)
PICK = {FT: ("2.4% x1 / 2.40%", 8.), FI: ("2.4% x1 / 1.65%", 16.)}

s = sub(E.s, "def run_x(", "def run_y(")
s = sub(s, "cushion=0., mid=None):\n", "cushion=0., mid=None, sw=True):\n    swt = False\n")
s = sub(s, "        nonlocal bal, best, days, pd, struck, npay, peak, ever, kept, chain, gave\n",
        "        nonlocal bal, best, days, pd, struck, npay, peak, ever, kept, chain, gave, swt\n"
        "        swt = sw and later is not None and cur is not later and sum(v for w, v in ev if w <= t) >= (1 + cushion) * later[0].fee\n")
s = sub(s, "        if grown:\n            due, grown = None, False\n", """        if swt:                                                             # the same account goes on as the second version
            swt, cur = False, later
            plain, a, _ = later
            F = G.firm(plain, lvl) if G is not None and lvl else plain
            cyc, risk = F.cyc if a.cyc < 0 else a.cyc > 0, (F.risk[0] * a.er, F.risk[1] * a.rf, F.risk[1] * a.rf0 * a.rf)
            first, daybal = F.every if F.first < 0 else F.first, F.daybal and "daybal" in on
            frac = p["FRAC"] + (a.com + F.com) / 29919.25
            nz, nw = p["NEW"][F.news], p["nw"] if a.nwait and F.news in ("5", "2") else {}
            if log is not None:
                log.append(("switch", t0, sum(v for w, v in ev if w <= t0), bal, lvl))
        if grown:
            due, grown = None, False
""")
exec(s, R.__dict__)


def run(n, p, z=False, e="66", sw=True, log=None, other=None):
    F, a, kw, plan, mid = E.W[n]
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    l, c = PICK[n]
    v = other or E.L[n][l]
    return R.run_y(p, F, q(a), e, G=plan, log=log, later=(v[0], q(v[1]), v[2]), cushion=c if other is None else 0., sw=sw, **kw)


def job(j):
    n, sw, q, z, sd, e = j
    return j, np.array([N.stats(run(n, p, z, e, sw)) for p in N.paths(q, sd)])


def chk(j):
    """second version = today's settings: the switch must change nothing; 20% smaller trades: it must"""
    n, q, sd, z = j
    F, a, kw, plan, mid = E.W[n]
    b = (lambda v: replace(v, end=1)) if z else (lambda v: v)
    d = [0, 0, 0]
    for p in N.paths(q, sd, 40):
        d[2] += not G.same(run(n, p, z, sw=False), E.run(n, p, z, l=PICK[n][0], c=PICK[n][1]))      # without the switch: the plan adopted in EXTRAS
        for i, r in enumerate((1., .8)):
            o = a if r == 1. else replace(a, rf=a.rf * r, tab=tuple(tuple(v * r for v in t) for t in a.tab), er=a.er * r)
            d[i] += not G.same(run(n, p, z, sw=False, other=(F, a, plan)), run(n, p, z, sw=True, other=(F, o, plan)))
    return j, d


def cells(n, sw, sd, E_=("66", "full", "bad")):
    return [(n, sw, q, z, x, e) for q in N.POOLS for z in (False, True) for e in E_ for x in sd if e == "66" or not z]


if __name__ == "__main__":
    E.W, E.L = E.setup()
    pool, show = E.Q.pool, M.show
    if ARGS[0] == "check":
        r = pool(chk, [(n, q, sd, z) for n in PICK for q in N.POOLS for sd, z in ((2331, False), (2332, True))])
        for n in PICK:
            d = np.array([v for k, v in r.items() if k[0] == n]).sum(0)
            print(f"{n:22s} switch to today's settings: {d[0]} of 160 histories differ | to 20% smaller trades: {d[1]} of 160 | no switch against EXTRAS: {d[2]} of 160")
            for p in N.paths("16-23", 2333, 40):
                log = []
                ev = run(n, p, log=log)[0]
                w = [x for x in log if x[0] == "switch"]
                if w:
                    t = w[0][1]
                    hand = sum(v for u, v in ev if u <= t)
                    print(f"   one history: switches {np.datetime64(int(t), 'm').astype('datetime64[D]')} with ${w[0][2]:,.0f} ahead (added up by hand ${hand:,.0f}), balance {w[0][3]:+.0f}, level {w[0][4]}; needs ${(1 + PICK[n][1]) * E.L[n][PICK[n][0]][0].fee:,.0f}")
                    break
    if ARGS[0] == "audit":                                                  # every trade of every account after the changes of EXTRAS and SWITCH: planned loss, open loss, position
        LINE = "net, mae, mfe = q * PTS[i] - cost, q * MAE[i] + cost, q * MFE[i]"
        exec(sub(sub(s, "def run_y(", "def run_yy("), LINE, LINE + "\n        LOG.append((funded, q * S[i] / K, mae / K, q * PX[i] / K, cur is not home))"), R.__dict__)
        V = {n: (*PICK[n], n in PICK and SW.get(n, False)) for n in PICK} | {E.CMC: ("both", 8., False), E.BF: ("Prime", 16., False)}

        def au(j):
            n, q, sd = j
            R.LOG = LOG = []
            F, a, kw, plan, mid = E.W[n]
            l, c, sw = V[n]
            for p in N.paths(q, sd, 60):
                R.run_yy(p, F, a, "66", G=plan, later=E.L[n][l], cushion=c, mid=mid, sw=sw, **kw)
            return j, np.array(LOG, float)

        r = pool(au, [(n, q, sd) for n in V for q in N.POOLS for sd in range(331, 335)])
        for n in V:
            x = np.concatenate([v for k, v in r.items() if k[0] == n])
            for f, lab in ((0, "challenge"), (1, "funded")):
                y = x[x[:, 0] == f]
                print(f"{n:22s} {lab:9s} {len(y):6d} trades ({y[:, 4].mean():.0%} in the second version) | planned loss middle {np.median(y[:, 1]):.2%}, most {y[:, 1].max():.2%} | open loss 99% {np.quantile(y[:, 2], .99):.2%}, worst {y[:, 2].max():.2%} | "
                      f"position x account: middle {np.median(y[:, 3]):.1f}, 99% {np.quantile(y[:, 3], .99):.1f}, most {y[:, 3].max():.1f}")
    if ARGS[0] == "s1":
        sd = range(2401, 2404)
        r = pool(job, [(n, sw, "16-23", False, x, "66") for n in PICK for sw in (False, True) for x in sd])
        for n in PICK:
            o, x = (np.concatenate([r[n, sw, "16-23", False, v, "66"] for v in sd]) for sw in (False, True))
            g = x[:, 0].mean() / o[:, 0].mean() - 1
            print(f"STAGE1|{n}\n   adopted {show(o)}\n   switch  {show(x)} | {g:+.1%} {X.worse(o, x) or 'not worse'} | {'goes on' if g >= .02 else 'KILLED'}", flush=True)
    if ARGS[0] == "s2":
        for n in [n for n in PICK if len(ARGS) < 2 or any(k in n for k in ARGS[1:])]:
            sd = range(2411, 2417)
            r = pool(job, cells(n, False, sd) + cells(n, True, sd))
            bad, gain = [], []
            print(f"## {n}: the running account switches too (from ${(1 + PICK[n][1]) * E.L[n][PICK[n][0]][0].fee:,.0f} ahead, at a payout)")
            for e, z, q in [("66", z, q) for z in (False, True) for q in N.POOLS] + [(e, False, q) for e in ("full", "bad") for q in N.POOLS]:
                o, x = (np.concatenate([r[n, sw, q, z, v, e] for v in sd]) for sw in (False, True))
                g, w = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x)
                d = lambda v: f"typical first year {np.median(v[:, 4]):,.0f}, losing first years {np.mean(v[:, 4] < 0):.1%}, average own cash {v[:, 3].mean():.0f}"
                print(f"  {e:4s} {q} {('slow', 'quick')[z]:5s} adopted {show(o)} | {d(o)}\n{'':20s}switch  {show(x)} | {d(x)} | {g:+.1%} {w or 'not worse'}", flush=True)
                if e == "66":
                    gain.append(g)
                    bad += [f"{q} {('slow', 'quick')[z]}: {w}"] if w else []
                if g < 0:
                    bad.append(f"{e} {q}: {g:+.1%}")
            if np.mean(gain) < .03:
                bad.append(f"average gain {np.mean(gain):+.1%}")
            print(f"STAGE2|{n}|{'PASS' if not bad else 'FAIL'}|{', '.join(f'{g:+.1%}' for g in gain)}|{'; '.join(bad)}", flush=True)
