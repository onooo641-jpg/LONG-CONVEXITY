"""OTHERTYPES Addendum E: E8 perpetuals with E8's own rules (docs/PREREG_OTHERTYPES_20261223.md).

    uv run --with numba python -u -m scripts.e8perps_20261223 ETH|BTC|PAIR|NQ
"""
import itertools as it
import multiprocessing as mp
import sys

import numpy as np
from numba import njit

import scripts.cfdother2_20261223 as X

MK = sys.argv[1] if len(sys.argv) > 1 else "ETH"
X.MK = MK
CRY = MK != "NQ"
COST = 8e-4 if CRY else 3e-4
HOLDC = 3e-4
# size, fee, target, drawdown, daily, kind (0 One, 1 Pro, 2 Classic)
PROG = {"E8 One dd6 100K": (1e5, 488., .09, .06, .04, 0), "E8 One dd10 100K": (1e5, 680., .15, .10, .066, 0), "E8 One dd14 100K": (1e5, 870., .21, .14, .092, 0),
        "E8 Pro 100K": (1e5, 488., .08, .08, .025, 1), "E8 Classic 50K": (5e4, 405., .08, .05, .02, 2)}
RISK = (.005, .01, .015)
BUF = (.02, .04, .06)


@njit(cache=True)
def e8(tr, t, lo, hi, S, fee, tg, dd, dl, kind, er, rf, buf, cm, cost, lev, res):
    cash, top, dip, buys, pays, big = -fee, 0.0, fee, 1, 0, 0.0
    fund, bal, floor, day, dbase, dpnl, best, tot = 0, 0.0, -dd * S, -1.0, 0.0, 0.0, 0.0, 0.0
    first = 1
    for x in range(len(tr)):
        i, j = int(tr[x, 0]), int(tr[x, 1])
        if t[i] < lo:
            continue
        if t[i] >= hi:
            break
        d = t[i] // 1440
        if d != day:
            day, dbase, dpnl = d, bal, 0.0
        sp = tr[x, 5]
        rr = min(rf if fund else er, lev * sp)
        cst = rr / sp * (cost + HOLDC * (t[j] - t[i]) / 1440) * S * cm
        r = tr[x, 2]
        a, v = rr * S * tr[x, 3] + cst, rr * S * r - cst
        if bal - a <= floor or bal - a <= min(dbase, bal) - dl * S or bal + v <= floor:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            fund, bal, floor, day, dpnl, best, tot, first = 0, 0.0, -dd * S, -1.0, 0.0, 0.0, 0.0, 1
            continue
        d2 = t[j] // 1440
        if d2 != day:
            day, dbase, dpnl = d2, bal, 0.0
        if kind == 1:                                              # only 2% a day counts
            v = min(v, .02 * S - dpnl)
        bal += v
        dpnl += v
        tot += v
        best = max(best, dpnl)
        if kind == 0:
            floor = max(floor, min(0.0, bal - dd * S))
        if fund == 0:
            if bal >= tg * S:
                fund, bal, floor, day, dpnl, best, tot = 1, 0.0, -dd * S, -1.0, 0.0, 0.0, 0.0
            continue
        amt = 0.0
        if kind == 0:
            q = bal - max(0.0, floor + buf * S)
            if q > .5 * dl * S and tot > 0 and best <= .4 * tot:
                amt = q
        elif kind == 1:
            if bal >= .01 * S:
                amt = .5 * bal
        elif bal >= .02 * S:                                       # Classic: asked for once 2% is there
            amt = bal
        if amt > 0:
            cash += .8 * amt
            big = max(big, .8 * amt)
            pays += 1
            top = max(top, cash)
            bal -= amt
            best, tot, dpnl = 0.0, 0.0, 0.0
            day = -1.0
            if kind == 1 and first:
                floor = 0.0
            first = 0
    res[0], res[1], res[2], res[3], res[4] = cash, dip, buys, pays, big


def run(n, tr, cell, w, cm=1.0, cap=1.0):
    lo, hi = X.WIN[w]
    S, fee, tg, dd, dl, kd = PROG[n]
    er, rf, bf = cell
    o = np.empty(5)
    e8(tr, X._G["t"], lo, hi, S, fee, tg, dd, dl, kd, min(er, cap), min(rf, cap), bf, cm, COST, 15., o)
    y = o[0] / ((hi - lo) / 525960)
    return y * (.98 if y > 0 else 1), o[1], int(o[2]), int(o[3]), o[4]


def flipped(j):
    """same signals, random direction, same stop / target / holding rules, walked again on the bars"""
    a, sd = j
    rng = np.random.default_rng(sd)
    G = X._G["pair"] if MK == "PAIR" else [X._G]
    old = [g["sig"][a[0]] for g in G]
    n = max(len(o[0]) for o in old)
    d = rng.choice(np.array([-1, 1], np.int8), n)
    for g, o in zip(G, old):
        g["sig"][a[0]] = (o[0], d[:len(o[0])])
    tr = X.trades(a)
    for g, o in zip(G, old):
        g["sig"][a[0]] = o
    return tr


def fjob(j):
    n, a, ce, sd = j
    return run(n, flipped((a, sd)), ce, "24-26")[0]


def job(a):
    tr = X.trades(a)
    out = {}
    for n in PROG:
        for ce in it.product(RISK, RISK, BUF if PROG[n][5] == 0 else (0.,)):
            s = 1e9
            for w in ("early", "21-23"):
                y, c = run(n, tr, ce, w)[:2]
                s = min(s, y * min(1., y / c / 2) if y > 0 else y)
            if n not in out or s > out[n][0]:
                out[n] = (s, ce)
        out[n] = (*out[n], run(n, tr, out[n][1], "24-26")[0])
    return a, out


def main():
    X.setup()
    jobs = [(s, g, f, k, hd) for s in X._G["sig"] if s.startswith("DRIVE") for g in (1, -1) for f in (.1, .2, .35) for k in (3., 5., 8., 20.) for hd in (390, 1440)]
    job(jobs[0])
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(job, jobs, chunksize=8))
        top = {n: sorted(R, key=lambda a: (-round(R[a][n][0], 4), a))[0] for n in PROG}
        FL = {n: np.array(p.map(fjob, [(n, top[n], R[top[n]][n][1], sd) for sd in range(200)], chunksize=10)) for n in PROG}
    print(f"E8 perps {MK}: {len(jobs)} settings; cost {COST * 1e4:.0f} bp round trip + 3 bp a day")
    for n in PROG:
        rk = sorted(R, key=lambda a: (-round(R[a][n][0], 4), a))[:20]
        a, ce = rk[0], R[rk[0]][n][1]
        tr = X.trades(a)
        w = {x: run(n, tr, ce, x) for x in X.WIN}
        y, cash, buys, pays, big = w["24-26"]
        x2, c1 = run(n, tr, ce, "24-26", cm=2.)[0], run(n, tr, ce, "24-26", cap=.01)[0]
        med = float(np.median([R[q][n][2] for q in rk]))
        fl = FL[n]
        pc = float(np.mean(fl < y))
        ok = [y >= 1e4 and y / cash >= 2, min(w["21-23"][0], w["early"][0]) >= 0, x2 > 0, med >= 1e4, pc >= .95, c1 >= 1e4]
        print(f"  {n:17s} {a[0]}{'' if a[1] > 0 else ' fade'} f{a[2]} k{a[3]:g} {a[4] / 60:g}h risk {ce[0]:.1%}/{ce[1]:.1%} buf {ce[2]:.0%} | early {w['early'][0]:,.0f} 21-23 {w['21-23'][0]:,.0f} 24-26 {y:,.0f} | cash {cash:,.0f} "
              f"ratio {y / cash:.1f} bought {buys} payouts {pays} biggest {big:,.0f} | 2x cost {x2:,.0f} | risk<=1% {c1:,.0f} | top-20 median {med:,.0f} | flip median {np.median(fl):,.0f} beaten {pc:.0%} | "
              + ("PASS" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, v in enumerate(ok) if not v)), flush=True)


if __name__ == "__main__":
    main()
