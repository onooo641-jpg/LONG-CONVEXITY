"""EXTRAS (docs/PREREG_EXTRAS_20261229.md): the dearer or stronger version of an account, bought only from payouts already received.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.extras_20261229 check | s1 [NAME..] | s2 [NAME..] | s3 [NAME..] | n1 | n2 [NAME..] | n3 [NAME..] | prime | table | costs | same | ftmo3 | fincut
(table, costs and same: the changed rows of Jx's pages, as in firms10k_20261229; trade sizes: scripts.switch_20261229 audit)"""
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.nextfirm_20261229 as Q

K10, M, G, R, N, T, X, sub = Q.K10, Q.M, Q.G, Q.R, Q.N, Q.T, Q.X, Q.sub
S_ = T.S_
FP, NX = Q.FP, "next at CMC Classic with both extras"
CMC, FT, FI, WS, FX, BF, BP = Q.CMC, "FTMO Swing 10K", "Finotive 1-Phase 10K", "WSFunded Ultra 10K", "FXIFY Pay Later 200K 10K", "Blueberry Flex 10K", "Blueberry Prime 10K"

s = sub(Q.s, "def run_n(", "def run_x(")
s = sub(s, "cushion=0.):\n", "cushion=0., mid=None):\n")
s = sub(s, "                if later is not None and ever:\n", "                if (later is not None or mid is not None) and ever:\n")
s = sub(s, "to = later if sum(v for w, v in ev if w <= t1) >= (1 + cushion) * later[0].fee else home",
        "to = later if later is not None and sum(v for w, v in ev if w <= t1) >= (1 + cushion) * later[0].fee else mid or home")
exec(s, R.__dict__)

C_ = (0., 1., 2., 4., 8.)
SET = {                                                                     # c1 m1 f1 g, all from SAMEFIRM's list
    FT: ((.024, 1., .024, ()), (.024, 1., .018, ()), (.018, 1., .014, ()), (.018, .5, .010, (8, 1.5)), (.014, .5, .010, (8, 1.5))),
    FI: ((.024, 1., .0165, ()), (.024, 1., .014, ()), (.024, 1., .010, (8, 1.5))),
    WS: ((.024, 1., .024, ()), (.024, 1., .018, ()), (.018, 1., .014, ())),
    FX: ((.024, 1., .018, (4, 1.25)), (.024, 1., .024, ()), (.024, .5, .014, ())),
}
NEW = {FT: "FTMO Standard", WS: "WSFunded 8+5", FX: "FXIFY 1-Phase Static"}


def setup():
    """name -> (firm, Arm, keywords, growth plan, middle account); name -> {label: second version}"""
    V, _ = Q.setup()
    F, a, kw, g = V[FT]
    V[FT] = (replace(F, wait=(4, 1)), a, kw, g)
    W = {n: (F, a, {k: v for k, v in kw.items() if k != "later"}, g, None) for n, (F, a, kw, g) in V.items() if n != Q.FP}
    c = V[CMC][2]["later"]
    W[CMC] = (*W[CMC][:4], c)
    E = lambda up, **k: (replace(c[0], fee=c[0].fee * (1 + up), **k), c[1], None)
    nod = tuple((t, d, m, 0, 0) for t, d, m, *_ in c[0].evals)
    W[FP] = (*V[FP][:4], None)
    L = {CMC: {"90% share": E(.20, split=.9), "no minimum days": E(.15, evals=nod), "both": E(.35, split=.9, evals=nod)}, BF: {"Prime": (V[BP][0], V[BP][1], V[BP][3])}}
    for n, sets in SET.items():
        F, b, _, g = V[n]
        P, lv = (replace(Q.firm(M.CAND[NEW[n]][1]), wait=F.wait), max(M.CAND[NEW[n]][2])) if n in NEW else (F, 20.)
        top = next((v for k, v in M.RISK.items() if n.startswith(k)), 1.)
        L[n] = {}
        for c1, m1, f1, g2 in sets:
            arm = M.two_part(P, dict(c0=0., m0=0., q0=1., f0=0., k0=1, c1=c1, m1=m1, f1=f1, g=g2), lv, top)[0]
            L[n][f"{c1:.1%} x{m1:g} / {f1:.2%} {g2 or ''}".strip()] = (P, replace(arm, m=b.m), g)
    for n in W:                                                             # amendment 1b: the next account at CMC Classic with both extras
        if n != CMC:
            L.setdefault(n, {})[NX] = L[CMC]["both"]
    return W, L


def run(n, p, z=False, e="66", l=None, c=0., log=None):
    if n == FP and l is None:
        return T.one(T.C.FP, None, None, 0, p, e, z)
    F, a, kw, plan, mid = W[n]
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    t = lambda v: v and (v[0], q(v[1]), v[2])
    return R.run_x(p, F, q(a), e, G=plan, log=log, later=None if l is None else t(L[n][l]), cushion=c, mid=t(mid), **kw)


def job(j):
    n, l, c, q, z, sd, e = j
    return j, np.array([N.stats(run(n, p, z, e, l, c)) for p in N.paths(q, sd)])


def chk(j):
    n, q, sd, z = j
    F, a, kw, plan, mid = W[n]
    b = (lambda v: replace(v, end=1)) if z else (lambda v: v)
    F0, a0, kw0, plan0 = V0[n]
    d = [0, 0]
    for p in N.paths(q, sd, 40):
        old = R.run_s(p, F0, b(a0), "66", G=plan0, **kw0)
        me = mid or (F, a, plan)
        for i, r in enumerate((1., .8)):                                    # the second must differ: smaller trades after the first payout
            o = b(me[1])
            o = o if r == 1. else replace(o, rf=o.rf * r, tab=tuple(tuple(v * r for v in t) for t in o.tab), er=o.er * r)
            d[i] += not G.same(old, R.run_x(p, F, b(a), "66", G=plan, cushion=-1e9, later=(me[0], o, me[2]), mid=mid and (mid[0], b(mid[1]), None), **kw))
    return j, d


PASS = {FT: ("2.4% x1 / 2.40%", 8.), CMC: ("both", 8.), FI: ("2.4% x1 / 1.65%", 16.), BF: ("Prime", 16.)}      # what passed
BASE = {FT: ("2.4% x1 / 2.40%", 8.)}                                        # adopted in stage 2


def two(n, base, k, sd, need, pool):
    """one pick against today's plan in every cell; True = pass"""
    r = pool(job, cells(n, *base, sd) + cells(n, *k, sd))
    print(f"## {n}: {k[0]}, c {k[1]:.0f} (from ${(1 + k[1]) * L[n][k[0]][0].fee:,.0f} ahead)")
    bad, gain, md = [], [], N.med
    for e, z, q in [("66", z, q) for z in (False, True) for q in N.POOLS] + [(e, False, q) for e in ("full", "bad") for q in N.POOLS]:
        o, x = (np.concatenate([r[n, *m, q, z, v, e] for v in sd]) for m in (base, k))
        g, w = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x)
        d = lambda v: f"typical first year {np.median(v[:, 4]):,.0f}, losing first years {np.mean(v[:, 4] < 0):.1%}, average own cash {v[:, 3].mean():.0f}"
        print(f"  {e:4s} {q} {('slow', 'quick')[z]:5s} today {M.show(o)} | {d(o)}\n{'':20s}new {M.show(x)} | {d(x)} | {g:+.1%} {w or 'not worse'}", flush=True)
        if e == "66":
            gain.append(g)
            bad += [f"{q} {('slow', 'quick')[z]}: {w}"] if w else []
            bad += [f"{q} {('slow', 'quick')[z]}: only {g:+.1%}"] if g < need else []
        elif g < 0:
            bad.append(f"{e} {q}: {g:+.1%}")
    if np.mean(gain) < .03:
        bad.append(f"average gain {np.mean(gain):+.1%}")
    print(f"RESULT|{n}|{'PASS' if not bad else 'FAIL'}|{k[0]}, c {k[1]:.0f}|{', '.join(f'{g:+.1%}' for g in gain)}|{'; '.join(bad)}", flush=True)


def cells(n, l, c, sd, E=("66", "full", "bad")):
    return [(n, l, c, q, z, x, e) for q in N.POOLS for z in (False, True) for e in E for x in sd if e == "66" or not z]


def tab(j):
    n, q, z, sd = j
    return j, np.array([N.stats(run(n, p, z, l=PASS[n][0], c=PASS[n][1])) for p in N.paths(q, sd)])


def cost(j):
    """as firms10k_20261229.costs: a 2.5% card fee on every purchase, $10 + 2% off every payout"""
    n, q, sd, on = j
    R.XFER = N.XFER = (10., .02) if on else ()
    out = []
    for p in N.paths(q, sd):
        e = run(n, p, l=PASS[n][0], c=PASS[n][1])
        out.append(N.stats(([(t, v * (1.025 if on and v < 0 else 1.)) for t, v in e[0]], *e[1:])))
    return j, np.array(out)


def same(j):
    """as firms10k_20261229.pay: the same $158 for every account"""
    n, q, sd = j
    out = []
    for p in N.paths(q, sd):
        v, d, k = T.money(run(n, p, l=PASS[n][0], c=PASS[n][1]), 158.5)
        out.append((len(k) > 0, d[k[0]] if len(k) else np.nan, v[k[0]] if len(k) else np.nan, v[d <= 365].sum()))
    return j, np.array(out, float)


if __name__ == "__main__":
    W, L = setup()
    pool, show = Q.pool, M.show
    names = [n for n in L if len(ARGS) < 2 or any(k in n for k in ARGS[1:])]
    if ARGS[0] == "check":
        V0 = K10.setup()
        V0[FT] = (replace(V0[FT][0], wait=(4, 1)), *V0[FT][1:])
        r = pool(chk, [(n, q, sd, z) for n in L for q in N.POOLS for sd, z in ((2331, False), (2332, True))])
        for n in L:
            d = np.array([v for k, v in r.items() if k[0] == n]).sum(0)
            print(f"{n:26s} second version = today's: {d[0]} of 160 histories differ | with 20% smaller trades afterwards: {d[1]} of 160 differ")
        for n, l in ((FT, next(iter(L[FT]))), (CMC, "both")):
            for p in N.paths("16-23", 2333, 12):
                log = []
                ev = run(n, p, l=l, c=2., log=log)[0]
                f = [x for x in log if x[0] == "firm"]
                if len(f) > 2:
                    break
            print(f"{n}, second version '{l}' at ${L[n][l][0].fee:.2f}, needs ${3 * L[n][l][0].fee:.2f} ahead:")
            for _, t, fee, ahead in f[:6]:
                hand = sum(v for w, v in ev if w <= t) + fee                # the new fee is booked in the same minute
                print(f"   {np.datetime64(int(t), 'm').astype('datetime64[D]')} buys at ${fee:.2f} with ${ahead:,.0f} ahead (added up by hand ${hand:,.0f}) {'ok' if abs(hand - ahead) < .01 else 'WRONG'}")
    if ARGS[0] == "s1":
        sd = range(2341, 2344)
        r = pool(job, [(n, l, c, "16-23", False, x, "66") for n in names for l, c in [(None, 0.)] + [(l, c) for l in L[n] for c in C_] for x in sd])
        for n in names:
            al = lambda l, c: np.concatenate([r[n, l, c, "16-23", False, x, "66"] for x in sd])
            o, w = al(None, 0.), {(l, c): al(l, c) for l in L[n] for c in C_}
            print(f"## {n}\n   today {show(o)}")
            order = sorted(w, key=lambda k: -w[k][:, 0].mean())
            ok = [k for k in order if not X.worse(o, w[k])]
            for k in order[:4] + [k for k in ok[:3] if k not in order[:4]]:
                print(f"         {show(w[k])} | {w[k][:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, w[k]) or 'not worse'} | {k[0]}, c {k[1]:.0f}")
            g = w[ok[0]][:, 0].mean() / o[:, 0].mean() - 1 if ok else 0.
            pickle.dump(ok[0] if g >= .03 else None, open(f"{S_}/extras_{n.split()[0]}.pkl", "wb"))
            print(f"STAGE1|{n}|{'goes on|%s|c %.0f|%+.1f%%' % (*ok[0], 100 * g) if g >= .03 else 'KILLED|best without a disadvantage %+.1f%%' % (100 * g)}", flush=True)
    if ARGS[0] == "s2":
        for n in names:
            k = pickle.load(open(f"{S_}/extras_{n.split()[0]}.pkl", "rb"))
            if k is None:
                continue
            sd = range(2351, 2357)
            r = pool(job, cells(n, None, 0., sd) + cells(n, *k, sd))
            print(f"## {n}: second version {k[0]}, c {k[1]:.0f} (from ${(1 + k[1]) * L[n][k[0]][0].fee:,.0f} ahead)")
            bad, gain = [], []
            for e, z, q in [("66", z, q) for z in (False, True) for q in N.POOLS] + [(e, False, q) for e in ("full", "bad") for q in N.POOLS]:
                o, x = (np.concatenate([r[n, *m, q, z, v, e] for v in sd]) for m in ((None, 0.), k))
                g, w = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x)
                print(f"  {e:4s} {q} {('slow', 'quick')[z]:5s} today {show(o)}\n{'':20s}new {show(x)} | {g:+.1%} {w or 'not worse'}", flush=True)
                if e == "66":
                    gain.append(g)
                    bad += [f"{q} {('slow', 'quick')[z]}: {w}"] if w else []
                if g < 0:
                    bad.append(f"{e} {q}: {g:+.1%}")
            if np.mean(gain) < .03:
                bad.append(f"average gain {np.mean(gain):+.1%}")
            print(f"STAGE2|{n}|{'PASS' if not bad else 'FAIL'}|{k[0]}, c {k[1]:.0f}|{', '.join(f'{g:+.1%}' for g in gain)}|{'; '.join(bad)}", flush=True)
    if ARGS[0] == "s3":                                                     # amendment 1a
        for n, k in ((CMC, ("both", 8.)), (FI, ("2.4% x1 / 1.65%", 16.)), (BF, ("Prime", 16.))):
            if n in names:
                two(n, (None, 0.), k, range(2361, 2367), 0., pool)
    if ARGS[0] == "n1":                                                     # amendment 1b
        sd = range(2371, 2374)
        r = pool(job, [(FP, l, c, "16-23", False, x, "66") for l, c in ((None, 0.), (NX, 2.), (NX, 4.), (NX, 8.)) for x in sd])
        al = lambda l, c: np.concatenate([r[FP, l, c, "16-23", False, x, "66"] for x in sd])
        o = al(None, 0.)
        print(f"plan C today {show(o)}")
        best = {}
        for c in (2., 4., 8.):
            x = al(NX, c)
            g, w = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x)
            print(f"   c {c:.0f}       {show(x)} | {g:+.1%} {w or 'not worse'}")
            if not w:
                best[c] = g
        c = max(best, key=best.get) if best else None
        go = c is not None and best[c] >= .05
        pickle.dump(c if go else None, open(f"{S_}/extras_next.pkl", "wb"))
        print(f"STAGE1|next firm|{'goes on, c %.0f' % c if go else 'KILLED'}")
    if ARGS[0] == "n2":
        c = pickle.load(open(f"{S_}/extras_next.pkl", "rb"))
        for n in [n for n in W if n != CMC and (len(ARGS) < 2 or any(k in n for k in ARGS[1:]))]:
            two(n, BASE.get(n, (None, 0.)), (NX, c), range(2381, 2385), .05, pool)
    if ARGS[0] == "table":
        r = pool(tab, [(n, q, z, sd) for n in PASS for q in N.POOLS for z in (False, True) for sd in range(311, 315)])
        for n in PASS:
            for z in (False, True):
                for q in N.POOLS:
                    print(K10.line(n, q, z, "now", np.concatenate([r[n, q, z, sd] for sd in range(311, 315)])), flush=True)
    if ARGS[0] == "ftmo3":                                                  # counted separately: some countries have a 6% second phase and a 3% daily limit since 17 December
        E1 = R.E1
        cut = lambda F: replace(F, evals=(E1(.10, .03, .10, 4), E1(.06, .03, .10, 4)), daily=.03)
        F, a, kw, g, mid = W[FT]
        W[FT] = (cut(F), a, kw, g, mid)
        k = PASS[FT][0]
        L[FT][k] = (cut(L[FT][k][0]), *L[FT][k][1:])
        r = pool(job, [(FT, l, c, q, z, sd, "66") for l, c in ((None, 0.), PASS[FT]) for q in N.POOLS for z in (False, True) for sd in range(311, 315)])
        for l, c in ((None, 0.), PASS[FT]):
            for z in (False, True):
                for q in N.POOLS:
                    print(K10.line("FTMO, 3% daily limit", q, z, "Standard later" if l else "Swing always", np.concatenate([r[FT, l, c, q, z, sd, "66"] for sd in range(311, 315)])), flush=True)
    if ARGS[0] == "fincut":                                                 # counted separately: 1 Finotive payout in 4 is cut to 10% (as cfdverify_20261225 fin)
        c4 = lambda a: replace(a, cut=(.25, .1))
        F, a, kw, g, mid = W[FI]
        W[FI] = (F, c4(a), kw, g, mid)
        k = PASS[FI][0]
        L[FI][k] = (L[FI][k][0], c4(L[FI][k][1]), L[FI][k][2])
        r = pool(job, [(FI, l, c, q, False, sd, "66") for l, c in ((None, 0.), PASS[FI]) for q in N.POOLS for sd in range(311, 315)])
        for l, c in ((None, 0.), PASS[FI]):
            for q in N.POOLS:
                print(K10.line("Finotive, 1 payout in 4 cut to 10%", q, False, "later at 20x" if l else "today's size always", np.concatenate([r[FI, l, c, q, False, sd, "66"] for sd in range(311, 315)])), flush=True)
    if ARGS[0] == "costs":
        r = pool(cost, [(n, q, sd, on) for n in PASS for q in N.POOLS for sd in range(311, 315) for on in (0, 1)])
        for n in PASS:
            for q in N.POOLS:
                a, b = (np.concatenate([r[n, q, sd, on] for sd in range(311, 315)]) for on in (0, 1))
                print(f"{n:26s} {q} | before costs {a[:, 0].mean():6,.0f} a year | after {b[:, 0].mean():6,.0f} ({b[:, 0].mean() / a[:, 0].mean() - 1:+.1%}) | own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f} | below zero after a year {np.mean(b[:, 4] < 0):.1%}", flush=True)
    if ARGS[0] == "same":
        r = pool(same, [(n, q, sd) for n in PASS for q in N.POOLS for sd in range(2231, 2235)])
        for n in PASS:
            for q in N.POOLS:
                x = np.concatenate([r[n, q, sd] for sd in range(2231, 2235)])
                print(f"{n:26s} {q} | payout {x[:, 0].mean():5.1%} | day {np.nanmedian(x[:, 1]):3.0f} | first payout {np.nanmedian(x[:, 2]):5.0f} | first year {x[:, 3].mean():6,.0f} | below zero {np.mean(x[:, 3] < 0):5.1%} | "
                      f"paid by day 60/90/120: {' / '.join(f'{np.mean(x[:, 1] <= v):.0%}' for v in (60, 90, 120))}", flush=True)
    if ARGS[0] == "n3":                                                     # amendment 2
        for n in [n for n in W if n != CMC and (len(ARGS) < 2 or any(k in n for k in ARGS[1:]))]:
            two(n, BASE.get(n, (None, 0.)), (NX, 4.), range(2391, 2395), .05, pool)
    if ARGS[0] == "prime":                                                  # FTMO Prime: how often, and what it is worth
        def pj(j):
            q, sd = j
            K, out = 1e4, []
            for p in N.paths(q, sd):
                log = []
                ev, req, lo = run(FT, p, log=log)
                n4 = fund = got = 0
                worth, prime, lastloss, bal, size = 0., False, -1e18, 0., 1.
                for x in log:
                    if x[0] == "trade":
                        bal += x[3]
                        n4 += 0
                    elif x[0] == "pay":
                        big = bal >= .04
                        if prime:
                            worth += .1 * max(bal, 0.) * K if size == 1. else 0.                   # after the free growth the share is 90% anyway
                        n4 += big
                        if n4 == 4 and x[1] - lastloss >= 122 * 1440 and not prime:
                            prime, got, worth = True, got + 1, worth + 98.
                        bal = 0.
                    elif x[0] == "grow":
                        size = 1.25
                    elif x[0] == "lost":
                        fund, n4, prime, lastloss, bal, size = fund + 1, 0, False, x[1], 0., 1.
                out.append((N.stats((ev, req, lo))[0], worth / N._P["YRS"], got, fund + 1))
            return j, np.array(out)
        r = pool(pj, [(q, sd) for q in N.POOLS for sd in range(2351, 2357)])
        for q in N.POOLS:
            x = np.concatenate([v for k, v in r.items() if k[0] == q])
            print(f"FTMO Prime {q}: reached by {x[:, 2].sum() / x[:, 3].sum():.1%} of funded accounts, {x[:, 2].mean():.2f} times per history | worth ${x[:, 1].mean():.0f} a year on {x[:, 0].mean():,.0f} ({x[:, 1].mean() / x[:, 0].mean():+.1%})")
