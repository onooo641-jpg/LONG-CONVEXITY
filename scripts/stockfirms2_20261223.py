"""STOCKFIRSTLOSS Addendum A: stock and option prop firms at their own rules.

    uv run --with numba python -u -m scripts.stockfirms2_20261223
"""
from __future__ import annotations

import itertools as it
import math
import multiprocessing as mp

import numpy as np
import pandas as pd
from numba import njit

import scripts.stockfirstloss_20261223 as X

BIG = 1e9
# kind, fee, monthly, monthly also when funded, on passing, target $, eval dd type (0 static 1 intraday 2 closed), funded dd type, max loss $, soft daily $, hard daily-from-high $, eval profit cap $,
# eval days, eval day $, eval best-day share, pay days, pay day $, pay best-day share, min profit to ask, share of profit paid, interval days, caps 1-4, lifetime cap $, exposure $, cost
P = {
    "Single Session equities 100K": ("s", 600, 0, 0, 0, 10000, 2, 2, 3000, BIG, 2500, 2500, 3, 500, 1., 3, 500, .25, 100, 1., 14, BIG, BIG, BIG, BIG, BIG, 3e5, 3e-4),
    "TradeFundrr Stocks 100K": ("s", 599, 99, 1, 149, 1250, 2, 2, 3000, 1000, BIG, BIG, 5, 250, .3, 5, 250, .3, 1250, .5, 7, 1000, 1000, 1000, 2500, 25000, 3e5, 2e-4),
    "TradeFundrr Stocks 100K ($399)": ("s", 399, 99, 1, 149, 1250, 2, 2, 3000, 1000, BIG, BIG, 5, 250, .3, 5, 250, .3, 1250, .5, 7, 1000, 1000, 1000, 2500, 25000, 3e5, 2e-4),
    "TradeMakers Challenge 50K": ("s", 0, 350, 0, 149, 3000, 1, 2, 2000, 1000, BIG, BIG, 5, 0, .4, 5, 200, .4, 2500, 1., 7, 2000, 2000, 2000, 4000, BIG, 1.5e5, 2e-4),
    "TradeMakers Instant 50K": ("s", 1500, 0, 0, 0, 0, 0, 0, 2000, 1500, BIG, BIG, 0, 0, 1., 5, 200, .2, 2500, 1., 7, 2000, 2000, 2000, 4000, BIG, 1.5e5, 2e-4),
    "TradeFundrr Options 25K": ("o", 599, 99, 1, 149, 1250, 2, 2, 3000, 1000, BIG, BIG, 5, 250, .3, 5, 250, .3, 1250, .5, 7, 1000, 1000, 1000, 2500, 25000, 2.5e4, .015),
    "Strix Options 100K": ("o", 569, 0, 0, 149, 12000, 2, 2, 6000, BIG, BIG, BIG, 0, 0, 1., 8, 200, 1., 4000, .5, 7, 2000, 4000, 6000, 10000, BIG, 1e5, .015),
    "OptionsFunding Growth 100K": ("o", 0, 549, 0, 149, 12000, 2, 2, 6000, BIG, BIG, BIG, 0, 0, 1., 8, 200, 1., 4000, .5, 7, 2000, 3000, 4500, 6000, BIG, 1e5, .015),
    "OptionsFunding Express 100K": ("o", 0, 429, 0, 149, 10000, 1, 1, 5000, BIG, BIG, BIG, 0, 0, 1., 8, 200, 1., 4000, .5, 7, 2000, 4000, 6000, 10000, BIG, 1e5, .015),
    "TradeFundrr Express Stocks 100K": ("s", 1499, 99, 1, 1499, 0, 2, 2, 3000, 1000, BIG, BIG, 0, 0, 1., 5, 250, .3, 1250, .5, 7, 1000, 1000, 1000, 2500, 25000, 3e5, 2e-4),
    "TradeFundrr Express Options 25K": ("o", 1499, 99, 1, 1499, 0, 2, 2, 3000, 1000, BIG, BIG, 0, 0, 1., 5, 250, .3, 1250, .5, 7, 1000, 1000, 1000, 2500, 25000, 2.5e4, .015)}
RK, KEEP = (.05, .1, .15, .2, .3, .5), (.25, .5, 1.)
OSTOP, OTGT = (.3, .5, 1.), (.5, 1., 2., 4.)
_G = {}


@njit(cache=True)
def opt(c, h, l, o, day, sd, rem, T, sgn, delay, last, stop, tgt):
    """Buy one same-day at-the-money option. Columns as X.walk; R = P&L / (stop x premium); last column = stop fraction (loss per $ of premium)."""
    out = np.empty((len(day), 5))
    m = 0
    q = 1 / math.sqrt(2 * math.pi)
    for x in range(len(day)):
        d = np.sign(c[x, T - 1] - o[x, 0]) * sgn
        if d == 0 or not sd[x] > 0:
            continue
        e = T + delay
        k = o[x, e]
        p0 = q * sd[x] * math.sqrt(rem[e])
        r = mae = mfe = 0.0
        done = False
        for j in range(e, last + 1):
            s = max(sd[x] * math.sqrt(rem[j + 1]), 1e-6)
            lo, hi = (l[x, j], h[x, j]) if d > 0 else (h[x, j], l[x, j])
            z = d * (lo - k) / s
            vl = d * (lo - k) * .5 * (1 + math.erf(z / math.sqrt(2))) + s * q * math.exp(-z * z / 2)
            z = d * (hi - k) / s
            vh = d * (hi - k) * .5 * (1 + math.erf(z / math.sqrt(2))) + s * q * math.exp(-z * z / 2)
            a, g = 1 - vl / p0, vh / p0 - 1
            if stop < 1 and a >= stop:
                r, done = -stop, True
                break
            mae = max(mae, a)
            if g >= tgt:
                r, done = tgt, True
                mfe = max(mfe, r)
                break
            mfe = max(mfe, g)
        if not done:
            z = d * (c[x, last] - k) / s
            r = (d * (c[x, last] - k) * .5 * (1 + math.erf(z / math.sqrt(2))) + s * q * math.exp(-z * z / 2)) / p0 - 1
        out[m] = np.array([day[x], r / stop, max(mae, -r) / stop, mfe / stop, stop])
        m += 1
    return out[:m]


@njit(cache=True)
def sim(tr, lo, hi, p, er, rf, keep, cm, res):
    fee, mon, monf, act, tgt, de, df, dd, soft, hard, pcap, nd, dq, bs, pn, pq, pb, pmin, sh, iv, c1, c2, c3, c4, life, expo, cost = p
    cash, low, buys, pays, gross = -fee - mon, -fee - mon, 1, 0, 0.0
    top, dip = 0.0, fee + mon
    fund = tgt == 0
    bal = peak = best = 0.0
    fl = -dd
    n, q, npay = 0, 0, 0
    bill, rev = lo + 30.0, lo + iv
    for x in range(len(tr)):
        t = tr[x, 0]
        if t < lo:
            continue
        if t >= hi or gross >= life:
            break
        while t >= bill:
            if not fund or monf:
                cash -= mon
                dip = max(dip, top - cash)
            bill += 30
        if fund and t >= rev and q >= pn and bal >= pmin and best <= pb * bal:
            cap = c1 if npay == 0 else c2 if npay == 1 else c3 if npay == 2 else c4
            w = min(sh * bal, cap, bal - max(fl, 0.0 if (df > 0 or npay > 0) else -dd) - keep * dd, life - gross)
            if w >= 100:
                cash += .8 * w + (act if tgt == 0 and npay == 0 else 0.0)      # Express: signup fee returned with the first payout
                gross += w
                bal -= w
                npay += 1
                pays += 1
                q, best, rev = 0, 0.0, t + iv
                top = max(top, cash)
        r = min((rf if fund else er) * dd, expo * tr[x, 4])
        cst = r / tr[x, 4] * cost * cm
        a, v, g = r * tr[x, 2] + cst, r * tr[x, 1] - cst, r * tr[x, 3] - cst
        if a >= soft:
            a, v = soft, -soft
        if not fund:
            v = min(v, pcap)
        g = max(g, v)
        dt = df if fund else de
        f0 = fl
        if dt == 1:
            peak = max(peak, bal + max(g, 0.0))
            fl = min(max(fl, peak - dd), 0.0) if fund else peak - dd
            hit = bal + v <= fl or bal - a <= f0
        else:
            hit = bal - a <= fl
        if hit or max(a, g - v) >= hard:
            cash -= fee + (mon if mon > 0 else 0.0)
            buys += 1
            dip = max(dip, top - cash)
            fund, bal, peak, best, n, q, npay, fl = tgt == 0, 0.0, 0.0, 0.0, 0, 0, 0, -dd
            bill, rev = t + 30, t + iv
            continue
        bal += v
        best = max(best, v)
        n += v >= dq
        q += v >= pq
        if dt == 2:
            peak = max(peak, bal)
            fl = min(max(fl, peak - dd), 0.0)
        if not fund and bal >= tgt and n >= nd and best <= bs * bal:
            cash -= act
            dip = max(dip, top - cash)
            fund, bal, peak, best, q, npay, fl, rev = True, 0.0, 0.0, 0.0, 0, 0, -dd, t + iv
    res[0], res[1], res[2], res[3] = cash, dip, buys, pays


def run(n, w, tr, ce, cm=1.):
    res = np.empty(4)
    lo, hi = X.WIN[w]
    sim(tr, lo, hi, np.array(P[n][1:], float), *ce, cm, res)
    y = res[0] / ((hi - lo) / 365.25)
    return (y * (1 - X.FX) if y > 0 else y), res[1], int(res[2]), int(res[3])


def trades(a):
    mk, T, sg, f, k = a
    A, u, M, sd, rem = _G[mk]
    o, h, l, c = A
    if isinstance(f, str):
        return opt(c, h, l, o, u, sd, rem, T, sg, 1, 379, float(f), k)
    return X.walk(o, h, l, c, u, M, T, sg, 1, 379, f, k)


def job(a):
    tr, out = trades(a), {}
    for n in P:
        if (P[n][0] == "o") != isinstance(a[3], str):
            continue
        b = None
        for ce in it.product(RK, RK, KEEP):
            s = min(X.score(run(n, w, tr, ce)) for w in ("2016-20", "2021-23"))
            if b is None or s > b[0]:
                b = (s, ce)
        out[n] = (*b, {w: run(n, w, tr, b[1]) for w in X.WIN}, run(n, "2024-26", tr, b[1], 2.)[0])
    return a, out


def main():
    for m in ("NQ", "ES", "RTY"):
        A, u, M = X.days(m)
        r = np.diff(np.c_[A[0][:, 0], A[3]], axis=1)
        rv = pd.Series((r ** 2).sum(1)).rolling(20).mean().shift(1).to_numpy()
        prof = (r ** 2 / (r ** 2).sum(1, keepdims=True)).mean(0)
        rem = np.r_[prof[::-1].cumsum()[::-1], 0.]
        _G[m] = (A, u, M, 1.05 * np.sqrt(rv), rem)
    J = list(it.product(_G, X.TS, (1, -1), X.FS, X.KS)) + list(it.product(_G, X.TS, (1, -1), ("0.3", "0.5", "1.0"), OTGT))
    job(J[0]), job(J[-1])
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(job, J, chunksize=8))
    print(f"STOCKFIRMS2: {len(J):,} setups x {len(RK) ** 2 * len(KEEP)} risk cells x {len(P)} plans")
    for n in P:
        rk = sorted((a for a in R if n in R[a]), key=lambda a: (-round(R[a][n][0], 4), str(a)))[:20]
        med = float(np.median([R[a][n][2]["2024-26"][0] for a in rk]))
        for i, a in enumerate(rk[:1]):
            sc, ce, w, x2 = R[a][n]
            y, cash = w["2024-26"][:2]
            ok = [y >= 1e4 and y / cash >= 2, w["2016-20"][0] >= 0 and w["2021-23"][0] >= 0, x2 > 0, med >= 1e4]
            print(f"  {n:32s} {a[0]} +{a[1]}m {'follow' if a[2] > 0 else 'fade'} stop {a[3]} target {a[4]:g} cell {ce} | " + " ".join(f"{q} {z[0]:>7,.0f}" for q, z in w.items())
                  + f" | cash {cash:,.0f} ratio {y / cash:.1f} bought {w['2024-26'][2]} paid {w['2024-26'][3]}x | 2x cost {x2:,.0f} | top-20 median {med:,.0f} | " + ("PASS stage 1" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, z in enumerate(ok) if not z)), flush=True)
    print("The bot's nearest setting by hand (NQ +5m follow, stop 0.15, target 8; risk cell chosen 2016-23):")
    for n in P:
        if P[n][0] == "s":
            sc, ce, w, x2 = R["NQ", 5, 1, .15, 8.][n]
            print(f"  {n:32s} " + " ".join(f"{q} {z[0]:>7,.0f}" for q, z in w.items()) + f" | cash {w['2024-26'][1]:,.0f}")
    for a in (("NQ", 5, 1, "1.0", 4.), ("ES", 30, 1, "0.5", 2.), ("NQ", 60, -1, "0.5", 1.)):
        z = trades(a)
        v = z[:, 1] * z[:, 4] - .015
        print(f"  option check {a}: {len(z)} trades, average {v.mean():+.1%} of premium after cost; before cost {(z[:, 1] * z[:, 4]).mean():+.1%}")
    for m in _G:
        z = np.mean([(trades((m, T, s, "1.0", 1e9))[:, 1]).mean() for T in X.TS for s in (1, -1)])
        print(f"  option fairness {m}: average of buying every signal both ways and holding, before cost {z:+.1%} of premium (0% = fairly priced)")


if __name__ == "__main__":
    main()
