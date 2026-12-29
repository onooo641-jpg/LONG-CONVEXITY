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
s = sub(s, "days >= F.days and pd >= F.pdays", "(F.wk or days >= F.days) and pd >= F.pdays")
exec(s, R.__dict__)


@dataclass(frozen=True)
class Firm(Q.Firm):
    wk: int = 0                                                             # 1 = missing days filled after the target, 2 = also before it


def firm(F, **k):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:
        f["up"] = (f["up"][0], firm(f["up"][1], **k))
    return Firm(**{**f, **k})


def run(n, p, z=False, e="66", w=0, size=1., log=None):
    """today's table (second versions included) with the days filled (w) and a bigger account for the same fee (size)"""
    F, a, kw, plan, mid = W[n]
    l, c = E.PASS.get(n, (None, 0.))
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    f = lambda v: firm(v, wk=w, size=v.size * size)
    t = lambda v: v and (f(v[0]), q(v[1]), v[2])
    return R.run_w(p, f(F), q(a), e, G=plan, log=log, later=t(L[n][l]) if l else None, cushion=c, mid=t(mid), **kw)


def job(j):
    n, w, x, q, z, sd, e = j
    return j, np.array([N.stats(run(n, p, z, e, w, x)) for p in N.paths(q, sd)])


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
    if ARGS[0] == "b":
        w = int(ARGS[1])
        for x in (1.277, 1.15):
            print(f"## FTMO GBP 10,000 at {x}")
            bad, d, g = compare(FT, (w, 1.), (w, x), range(2411, 2417), days=False)
            print(f"RESULT|FTMO in pounds at {x}|{'PASS' if not bad else 'FAIL'}|{d:+.1f} days|{g:+.1%}|{'; '.join(bad)}", flush=True)
