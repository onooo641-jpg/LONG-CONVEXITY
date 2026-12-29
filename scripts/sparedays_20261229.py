"""SPAREDAYS (docs/PREREG_SPAREDAYS_20261229.md): minimum trading days filled at weekends and on skipped mornings; FTMO's account in pounds.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.sparedays_20261229 check | a NAME | b"""
import sys
from dataclasses import dataclass, fields, replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.extras_20261229 as E

Q, R, N, X, sub = E.Q, E.R, E.N, E.X, E.sub
FT, CMC, AUD = E.FT, E.CMC, Q.AUD
A = (FT, "WSFunded Ultra 10K", "AIFO 2-Step 10K", CMC, AUD)

s = sub(E.s, "def run_x(", "def run_w(")
s = sub(s, "        funded = ph == last\n", "        funded = ph == last\n        if not funded and d0 is None:\n            d0 = day\n")
s = sub(s, "    plain = F\n", "    plain = F\n    d0 = None\n")
s = sub(s, "        nonlocal bal, peak, best, days, pd, strikes, struck, due, npay, kept\n", "        nonlocal bal, peak, best, days, pd, strikes, struck, due, npay, kept, d0\n        d0 = None\n")
s = sub(s, "            if bal >= tg * K and days >= md and pd >= mpd:\n", """            if F.wk and bal >= tg * K and days < md and pd >= mpd:              # the missing days: one smallest trade by hand on each calendar day, weekends too
                day = day + md - days if F.wk == 1 else max(day, min(day + md - days, d0 + md - 1))
                if log is not None:
                    log.append(("filled", t1, day))
                days = md
            if bal >= tg * K and days >= md and pd >= mpd:
""")
s = sub(s, "                start = N.wd_add(day, n) + 1 if n else -1\n                cum", "                start = N.wd_add(day, n) + 1 if n else day + 1 if F.wk else -1\n                cum")
s = sub(s, "days >= F.days and pd >= F.pdays", "(F.wk or F.lk and F.days or days >= F.days) and pd >= F.pdays")
assert s.count("lk, rx, pz, rs1 = 0., 1., None, False") == 1
s = s.replace("lk, rx, pz, rs1 = 0., 1., None, False", "lk, rx, pz, rs1 = F.lk, 1., None, False")
assert s.count("(a.g2[2] if ahead else a.pause)") == 2
s = s.replace("(a.g2[2] if ahead else a.pause)", "(a.g2[2] if ahead else (min(a.pause, lk - F.lo) if ready() or not F.pdays and not F.days else a.pause) if lk and not ever else a.pause)")
s = sub(s, "    for i, sh in path:\n", "    for i, sh in path:\n        if F.brk and ever:\n            break\n")
exec(s, R.__dict__)


@dataclass(frozen=True)
class Firm(Q.Firm):
    lk: float = 0.                                                          # part C: the funded trade closes here until the first payout
    lo: float = .002                                                        # no new trade within this of the lock (the bot: .0005)
    brk: bool = False                                                       # stop after the first payout request (amendment 1)
    wk: int = 0                                                             # 1 = missing days filled after the target, 2 = also before it


def firm(F, **k):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:
        f["up"] = (f["up"][0], firm(f["up"][1], **k))
    return Firm(**{**f, **k})


def run(n, p, z=False, e="66", w=0, size=1., log=None, brk=False, lk=0., lo=.002):
    """today's table (second versions included) with the days filled (w) and a bigger account for the same fee (size)"""
    if n == E.FP:
        return E.T.one(E.T.C.FP, None, None, 0, p, e, z, lk=lk)
    F, a, kw, plan, mid = W[n]
    l, c = E.PASS.get(n, (None, 0.))
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    f = lambda v: firm(v, wk=w, size=v.size * size, brk=brk, lk=lk, lo=lo)
    t = lambda v: v and (f(v[0]), q(v[1]), v[2])
    return R.run_w(p, f(F), q(a), e, G=plan, log=log, later=t(L[n][l]) if l else None, cushion=c, mid=t(mid), **kw)


def job(j):
    n, w, x, q, z, sd, e = j
    return j, np.array([N.stats(run(n, p, z, e, w, x)) for p in N.paths(q, sd)])


def fast(j):
    n, w, x, q, z, sd = j
    return j, np.array([N.stats(run(n, p, z, "66", w, x, brk=True))[2:4] for p in E.T.paths_y(q, sd, 1000, 105)], float)


def fastc(j):
    n, x, lk, q, z, sd = j
    out = []
    for p in E.T.paths_y(q, sd, 1000, 105):
        o = N.stats(run(n, p, z, "66", 0, x, brk=True, lk=lk))
        out.append((min(o[2], 730.) if o[2] == o[2] else 730., o[3], o[6]))
    return j, np.array(out, float)


def fullc(j):
    n, x, lk, q, z, sd = j
    return j, np.array([N.stats(run(n, p, z, "66", 0, x, lk=lk)) for p in N.paths(q, sd)])


def chk(j):
    n, q, z, sd = j
    l, c = E.PASS.get(n, (None, 0.))
    return j, sum(not E.K10.G.same(E.run(n, p, z, l=l, c=c), run(n, p, z)) for p in N.paths(q, sd, 40))


show = lambda x: (f"{x[:, 0].mean():6,.0f} a year | first year {np.median(x[:, 4]):6,.0f} | first money day {N.med(x[:, 2]):3.0f}, 1 in 10 {N.med(x[:, 2], .9):3.0f} (average {np.nanmean(x[:, 2]):5.1f}) | own cash {N.med(x[:, 3]):4.0f} / {N.med(x[:, 3], .95):5.0f} "
                  f"(average {x[:, 3].mean():4.0f}) | first payout {np.nanmedian(x[:, 6]):4.0f}")


def compare(n, o_, x_, sd, days=True):
    """o_, x_ = (w, size)"""
    Ed = ("66", "full", "bad")
    r = Q.pool(job, [(n, *m, q, z, y, e) for m in (o_, x_) for q in N.POOLS for z in (False, True) for e in Ed for y in sd if e == "66" or not z])
    al = lambda m, q, z, e: np.concatenate([r[(n, *m, q, z, y, e)] for y in sd])
    bad, dd, gg = [], [], []
    for e in Ed:
        for z in (False, True) if e == "66" else (False,):
            for q in N.POOLS:
                o, x = al(o_, q, z, e), al(x_, q, z, e)
                g, v = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x) if e == "66" else []
                d = np.nanmean(x[:, 2]) - np.nanmean(o[:, 2])
                lab = f"{e} {q} {('slow', 'quick')[z]}"
                print(f"  {lab:18s} now {show(o)}\n{'':20s} new {show(x)} | {g:+.1%}, {d:+.1f} days {v or 'not worse'}", flush=True)
                bad += [f"{lab}: {v}"] if v else []
                bad += [f"{lab}: profit {g:+.1%}"] if g < 0 else []
                if e == "66":
                    dd.append(d), gg.append(g)
                    bad += [f"{lab}: {d:+.1f} days"] if days and d >= 0 else []
    if days and np.mean(dd) > -1:
        bad.append(f"only {np.mean(dd):+.1f} days on average")
    return bad, np.mean(dd), np.mean(gg)


if __name__ == "__main__":
    W, L = E.setup()
    E.W, E.L = W, L
    if ARGS[0] == "check":
        r = Q.pool(chk, [(n, q, z, 2400) for n in A for q in N.POOLS for z in (False, True)])
        for n in A:
            print(f"{n:22s} histories that differ from today's table with the rule off: {sum(v for k, v in r.items() if k[0] == n)} of 160")
        for n in A:                                                         # what the rule does, by hand
            m = {}
            for w in (1, 2):
                g = []
                for p in N.paths("16-23", 2400, 40):
                    log = []
                    run(n, p, w=w, log=log)
                    g += [x[2] - x[1] // 1440 for x in log if x[0] == "filled"]
                m[w] = f"{len(g)} phases filled, on average {np.mean(g):.2f} calendar days after the pass trade, on Sat/Sun at the end {0}" if g else "never needed"
            print(f"   {n:22s} W1: {m[1][:-26]} | W2: {m[2][:-26]}")
    if ARGS[0] == "a":
        n = next(x for x in A if ARGS[1] in x)
        res = {}
        for w in (1, 2):
            print(f"## {n}, W{w}")
            res[w] = compare(n, (0, 1.), (w, 1.), range(2401, 2407))
            print(f"RESULT|{n}|W{w}|{'PASS' if not res[w][0] else 'FAIL'}|{res[w][1]:+.1f} days|{res[w][2]:+.1%}|{'; '.join(res[w][0])}", flush=True)
    if ARGS[0] == "a1":                                                     # amendment 1
        n, bad, dd, cc, gg = next(x for x in A if ARGS[1] in x), [], [], [], []
        sd, full = range(2431, 2455), (*range(2401, 2407), *range(2441, 2447))
        r = Q.pool(fast, [(n, w, 1., q, z, y) for w in (0, 1) for q in N.POOLS for z in (False, True) for y in sd])
        g = Q.pool(job, [(n, w, 1., q, z, y, "66") for w in (0, 1) for q in N.POOLS for z in (False, True) for y in full])
        print(f"## {n}, missing days filled on calendar days")
        for z in (False, True):
            for q in N.POOLS:
                o, x = (np.concatenate([r[n, w, 1., q, z, y] for y in sd]) for w in (0, 1))
                O, V = (np.concatenate([g[n, w, 1., q, z, y, "66"] for y in full]) for w in (0, 1))
                paid = [np.mean(v[:, 0] < 730) for v in (o, x)]
                o, x = (np.c_[np.minimum(np.nan_to_num(v[:, 0], nan=730.), 730.), v[:, 1]] for v in (o, x))    # nobody paid in two years = 730 days
                d, m, c = np.nanmean(x[:, 0]) - np.nanmean(o[:, 0]), N.med(x[:, 0]) - N.med(o[:, 0]), x[:, 1].mean() / o[:, 1].mean() - 1
                red, p = np.mean(V[:, 4] < 0) - np.mean(O[:, 4] < 0), V[:, 0].mean() / O[:, 0].mean() - 1
                err = np.hypot(np.nanstd(o[:, 0]), np.nanstd(x[:, 0])) / len(o) ** .5
                lab = f"{q} {('slow', 'quick')[z]}"
                print(f"  {lab:12s} first money day {N.med(o[:, 0]):.0f} -> {N.med(x[:, 0]):.0f}, average {np.nanmean(o[:, 0]):.1f} -> {np.nanmean(x[:, 0]):.1f} ({d:+.1f}, error {err:.1f}) | paid in 2 years {paid[0]:.1%} -> {paid[1]:.1%} | "
                      f"own cash {o[:, 1].mean():.0f} -> {x[:, 1].mean():.0f} ({c:+.1%}) | profit {O[:, 0].mean():,.0f} -> {V[:, 0].mean():,.0f} ({p:+.1%}) | losing first years {red:+.1%}", flush=True)
                dd.append(d), cc.append(c), gg.append(p)
                bad += [f"{lab} {k}" for k, v in {"average day": d > 0, "middle day": m > 0, "own cash": c > .01, "red": red > .005}.items() if v]
        bad += [k for k, v in {"days": not np.mean(dd) <= -1, "cash": np.mean(cc) > 0, "profit": np.mean(gg) < 0}.items() if v]
        print(f"RESULT|{n}|{'PASS' if not bad else 'FAIL'}|{np.mean(dd):+.1f} days|cash {np.mean(cc):+.1%}|profit {np.mean(gg):+.1%}|{'; '.join(bad)}", flush=True)
    if ARGS[0] == "cash":                                                   # the choice at +3%: own cash over the whole history, not only until the first payout
        for n in [x for x in W if "FXIFY" not in x and any(k in x for k in ARGS[1:])]:
            C4 = [(q, z) for z in (False, True) for q in N.POOLS]
            g = Q.pool(fullc, [(n, 1., l, q, z, y) for l in (0., .03) for q, z in C4 for y in range(2481, 2489)])
            out = []
            for q, z in C4:
                O, V = (np.concatenate([g[n, 1., l, q, z, y] for y in range(2481, 2489)]) for l in (0., .03))
                out.append(f"{q} {('slow', 'quick')[z]}: {O[:, 3].mean():.0f} -> {V[:, 3].mean():.0f} ({V[:, 3].mean() / O[:, 3].mean() - 1:+.1%}), typical {N.med(O[:, 3]):.0f} -> {N.med(V[:, 3]):.0f}, bad case {N.med(O[:, 3], .95):.0f} -> {N.med(V[:, 3], .95):.0f}, not better: {X.worse(O, V)}")
            print(f"{n}\n   " + "\n   ".join(out), flush=True)
    if ARGS[0] == "c":
        for n in [x for x in W if "FXIFY" not in x and any(k in x for k in ARGS[1:])]:
            F, a = W[n][:2]
            least = (.01 if n == E.FP else max(a.m, F.minpay, F.thr)) + .002
            arms = [(1., 0.), (1., least), (1., max(.03, least))] + ([(1.277, 0.), (1.277, least), (1.277, .03)] if n == FT else [])
            sd, full = range(2451, 2459) if n == E.FP else range(2451, 2475), range(2481, 2489)
            C4 = [(q, z) for z in (False, True) for q in N.POOLS]
            r = Q.pool(fastc, [(n, *m, q, z, y) for m in arms for q, z in C4 for y in sd])
            g = Q.pool(fullc, [(n, *m, q, z, y) for m in arms for q, z in C4 for y in full])
            print(f"## {n}, smallest lock {least:.1%}")
            al = lambda d, m, q, z, k: np.concatenate([d[(n, *m, q, z, y)] for y in k])
            for m in arms:
                base, rows, bad = arms[0], [], []
                for q, z in C4:
                    o, x, O, V = al(r, base, q, z, sd), al(r, m, q, z, sd), al(g, base, q, z, full), al(g, m, q, z, full)
                    t = (x[:, 0].mean() - o[:, 0].mean(), x[:, 1].mean() / o[:, 1].mean() - 1, V[:, 0].mean() / O[:, 0].mean() - 1, np.median(V[:, 4]) / np.median(O[:, 4]) - 1)
                    rows.append(t)
                    bad += [f"{q} {'quick' if z else 'slow'} {k}" for k, v in zip(("days", "cash", "profit", "year 1"), (t[0] >= 0, t[1] >= 0, t[2] < 0, t[3] < 0)) if v]
                    print(f"  {'pound ' if m[0] > 1 else ''}lock {m[1]:.1%} {q} {('slow', 'quick')[z]:5s} first money day {N.med(x[:, 0]):3.0f}, average {x[:, 0].mean():5.1f} | own cash until then {x[:, 1].mean():4.0f} | first payout {np.nanmedian(x[:, 2]):4.0f} | first year {np.median(V[:, 4]):6,.0f} | profit {V[:, 0].mean():6,.0f}", flush=True)
                t = np.mean(rows, 0)
                if m != base:
                    v = "PASS" if not bad else "CHOICE" if t[0] <= -5 and t[1] <= -.05 and t[2] >= -.02 else "FAIL"
                    print(f"RESULT|{n}|{'pound ' if m[0] > 1 else ''}lock {m[1]:.1%}|{v}|{t[0]:+.1f} days|cash {t[1]:+.1%}|profit {t[2]:+.1%}|year 1 {t[3]:+.1%}|{', '.join(bad)}", flush=True)
    if ARGS[0] in ("confirm", "table", "costs", "same", "ftmo3"):           # amendment 2: FTMO in pounds, closed at +3% until the first payout
        G = float(ARGS[1]) if len(ARGS) > 1 and ARGS[1] not in ("cmc", "prime") else 1.277
        lk = .03
        if ARGS[1:] == ["cmc"]:                                             # amendment 4: CMC Direct, closed once the smallest payout is safe
            FT, G, lk = CMC, 1., max(W[CMC][1].m, W[CMC][0].minpay, W[CMC][0].thr) + .002
        if ARGS[1:] == ["prime"]:                                           # amendment 5
            FT, G = "Blueberry Prime 10K", 1.
        best = lambda n, p, z=False, e="66", l=None, c=0., log=None: run(n, p, z, e, 0, G, log, lk=lk, lo=.0005)
        cell = lambda r, k, sd: np.concatenate([r[(*k, y)] for y in sd])
        if ARGS[0] == "confirm":
            def cj(j):
                new, e, q, z, y = j
                return j, np.array([N.stats(best(FT, p, z, e) if new else run(FT, p, z, e)) for p in N.paths(q, y)])
            sd = range(2511, 2517) if FT == CMC else range(2521, 2537) if G == 1. else range(2501, 2507)
            cl = [("66", q, z) for z in (False, True) for q in N.POOLS] + [(e, q, False) for e in ("full", "bad") for q in N.POOLS]
            r, bad, gg = Q.pool(cj, [(m, *c, y) for m in (0, 1) for c in cl for y in sd]), [], []
            for e, q, z in cl:
                o, x = cell(r, (0, e, q, z), sd), cell(r, (1, e, q, z), sd)
                cap = lambda v: np.minimum(np.nan_to_num(v[:, 2], nan=1095.), 1095.).mean()
                g, d, v = x[:, 0].mean() / o[:, 0].mean() - 1, cap(x) - cap(o), X.worse(o, x) if e == "66" else []
                lab = f"{e} {q} {('slow', 'quick')[z]}"
                print(f"  {lab:18s} now {show(o)}\n{'':20s} new {show(x)} | {g:+.1%}, {d:+.1f} days {v or 'not worse'}", flush=True)
                gg.append((g, d))
                bad += [f"{lab} {v}"] if v else []
                bad += [f"{lab} profit"] if g < (0 if ARGS[1:] != ["prime"] else -1. if e == "66" else -.01) else []
                bad += [f"{lab} days"] if e == "66" and d > 0 else []
            bad += ["average profit"] if np.mean(gg[:4], 0)[0] < 0 else []
            print(f"RESULT|{FT}, {G} dollars each, lock {lk:.3%}|{'PASS' if not bad else 'FAIL'}|{np.mean(gg[:4], 0)[1]:+.1f} days|{np.mean(gg[:4], 0)[0]:+.1%}|{'; '.join(bad)}")
        if ARGS[0] == "ftmo3":
            E1 = R.E1
            cut = lambda F: replace(F, evals=(E1(.10, .03, .10, 4), E1(.06, .03, .10, 4)), daily=.03)
            k = E.PASS[FT][0]
            W[FT] = (cut(W[FT][0]), *W[FT][1:])
            L[FT][k] = (cut(L[FT][k][0]), *L[FT][k][1:])
        E.run, sd = best, range(311, 315)
        if ARGS[0] in ("table", "ftmo3"):
            r = Q.pool(E.tab, [(FT, q, z, y) for q in N.POOLS for z in (False, True) for y in sd])
            for z in (False, True):
                for q in N.POOLS:
                    print(E.K10.line(FT if ARGS[0] == "table" else "FTMO, 3% daily limit", q, z, "now", cell(r, (FT, q, z), sd)), flush=True)
        if ARGS[0] == "costs":
            r = Q.pool(E.cost, [(FT, q, y, on) for q in N.POOLS for y in sd for on in (0, 1)])
            for q in N.POOLS:
                a, b = (np.concatenate([r[FT, q, y, on] for y in sd]) for on in (0, 1))
                print(f"{FT:26s} {q} | before costs {a[:, 0].mean():6,.0f} a year | after {b[:, 0].mean():6,.0f} ({b[:, 0].mean() / a[:, 0].mean() - 1:+.1%}) | own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f} | below zero after a year {np.mean(b[:, 4] < 0):.1%}", flush=True)
        if ARGS[0] == "same":
            r = Q.pool(E.same, [(FT, q, y) for q in N.POOLS for y in range(2231, 2235)])
            for q in N.POOLS:
                x = cell(r, (FT, q), range(2231, 2235))
                print(f"{FT:26s} {q} | payout {x[:, 0].mean():5.1%} | day {np.nanmedian(x[:, 1]):3.0f} | first payout {np.nanmedian(x[:, 2]):5.0f} | first year {x[:, 3].mean():6,.0f} | below zero {np.mean(x[:, 3] < 0):5.1%}", flush=True)
    if ARGS[0] == "b":
        w = int(ARGS[1])
        for x in (1.277, 1.15):
            print(f"## FTMO GBP 10,000 at {x}")
            bad, d, g = compare(FT, (w, 1.), (w, x), range(2411, 2417), days=False)
            print(f"RESULT|FTMO in pounds at {x}|{'PASS' if not bad else 'FAIL'}|{d:+.1f} days|{g:+.1%}|{'; '.join(bad)}", flush=True)
