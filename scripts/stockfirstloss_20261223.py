"""STOCKFIRSTLOSS (docs/PREREG_STOCKFIRSTLOSS_20261223.md).

    uv run --with numba python -u -m scripts.stockfirstloss_20261223
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp

import numpy as np
import pandas as pd
from numba import njit

import ict.data as D

FX = .015
TS, FS, KS = (5, 15, 30, 60, 120), (.1, .15, .25, .35, .5, .75, 1.), (1., 2., 3., 5., 8., 20.)
TTP = {"Trade The Pool 100K": (1e5, 545.), "Trade The Pool 200K": (2e5, 1475.)}
RK, OWN, SPLIT = (.0025, .005, .0075, .01, .015, .02), (.005, .01, .02, .03, .05), (.5, .7, .8, 1.)
tm = lambda s: pd.Timestamp(s).value // 86_400_000_000_000
WIN = {"2024-26": (tm("2024-01-01"), tm("2026-10-28")), "2021-23": (tm("2021-01-01"), tm("2024-01-01")), "2016-20": (tm("2016-01-01"), tm("2021-01-01"))}
_G = {}


def days(mk):
    raw = D.load("1m") if mk == "NQ" else D.load_raw(f"{mk}_v_0_1m_*.parquet")
    b = raw.reset_index() if "ts" not in raw.columns else raw
    c = next(x for x in b.columns if str(b[x].dtype).startswith("datetime"))
    ny = pd.DatetimeIndex(pd.to_datetime(b[c], utc=True)).tz_convert("America/New_York")
    m = ny.hour * 60 + ny.minute
    ok = (m >= 570) & (m < 960) & (ny.year >= 2015)
    b, m, d = b[ok], m[ok] - 570, ny[ok].tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(int)
    u, i = np.unique(d, return_inverse=True)
    A = np.full((4, len(u), 390), np.nan)
    for q, x in enumerate(("open", "high", "low", "close")):
        A[q, i, m] = b[x].to_numpy(float)
    full = np.isfinite(A[3]).sum(1) > 350
    A, u = A[:, full], u[full]
    c0 = pd.DataFrame(A[3]).ffill(axis=1).to_numpy()
    for q in range(4):
        A[q] = np.where(np.isfinite(A[q]), A[q], c0)
    rng = pd.Series(np.nanmax(A[1], 1) - np.nanmin(A[2], 1)).rolling(20).median().shift(1).to_numpy()
    good = np.isfinite(rng) & np.isfinite(A).all((0, 2))
    return A[:, good], u[good], rng[good]


@njit(cache=True)
def walk(o, h, l, c, day, M, T, sgn, delay, last, f, k):
    """One trade a day: day, R, worst R, best R, stop / price."""
    out = np.empty((len(day), 5))
    m = 0
    for x in range(len(day)):
        d = np.sign(c[x, T - 1] - o[x, 0]) * sgn
        if d == 0:
            continue
        e = T + delay
        px, s = o[x, e], f * M[x]
        r = mae = mfe = 0.0
        done = False
        for j in range(e, last + 1):
            op = d * (o[x, j] - px)
            adv = (px - l[x, j]) if d > 0 else (h[x, j] - px)
            fav = (h[x, j] - px) if d > 0 else (px - l[x, j])
            if op <= -s or adv >= s:
                r, done = min(op, -s), True
                break
            mae = max(mae, adv)
            if fav >= k * s:
                r, done = max(k * s, op), True
                mfe = max(mfe, r)
                break
            mfe = max(mfe, fav)
        if not done:
            r = d * (c[x, last] - px)
        out[m] = np.array([day[x], r / s, max(mae, -r) / s, mfe / s, s / px])
        m += 1
    return out[:m]


@njit(cache=True)
def ttp(tr, lo, hi, S, fee, er, rf, cost, res):
    cash, top, dip, buys, pays = -fee, 0.0, fee, 1, 0
    fund = lock = False
    bal = best = got = 0.0
    n = pd_ = 0
    rev = 0.0
    for x in range(len(tr)):
        t = tr[x, 0]
        if t < lo:
            continue
        if t >= hi:
            break
        if fund and t >= rev:
            keep = .02 * S if lock else 0.0
            w = bal - keep
            if w >= 300 and pd_ >= 3 and best <= .5 * bal:
                cash += .7 * w
                bal, best, pd_, rev = keep, 0.0, 0, t + 14
                pays += 1
                top = max(top, cash)
        rr = min(rf if fund else er, 3 * tr[x, 4])
        cst = rr / tr[x, 4] * cost * S
        a, v, g = min(rr * tr[x, 2] * S + cst, .02 * S), max(rr * tr[x, 1] * S - cst, -.02 * S), rr * tr[x, 3] * S - cst
        if rr * tr[x, 2] * S + cst >= .02 * S:
            v = -.02 * S                                      # paused for the day at -2%
        fl = 0.0 if lock else -.04 * S
        if bal - a <= fl:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            fund = lock = False
            bal = best = 0.0
            n = pd_ = 0
            continue
        if fund and bal + g >= .06 * S:
            lock = True
        bal += v
        best = max(best, v)
        n += 1
        pd_ += v >= .005 * S
        if lock and bal <= 0:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            fund = lock = False
            bal = best = 0.0
            n = pd_ = 0
            continue
        if not fund and bal >= .06 * S and n >= 10 and best <= .5 * bal:
            fund, bal, best, n, pd_, rev = True, 0.0, 0.0, 0, 0, t + 14
    res[0], res[1], res[2], res[3] = cash, dip, buys, pays


@njit(cache=True)
def own(tr, lo, hi, dep, r, split, cost, res):
    cash, low, eq, hwm, buys = -dep, -dep, dep, dep, 1
    nxt = lo + 30
    for x in range(len(tr)):
        t = tr[x, 0]
        if t < lo:
            continue
        if t >= hi:
            break
        while t >= nxt:
            if eq > dep:
                cash += split * (eq - dep)
                eq = dep
            nxt += 30
        rr = min(r, 20 * tr[x, 4])
        eq += (rr * tr[x, 1] - rr / tr[x, 4] * cost) * dep
        if eq <= r * dep:                                      # not enough left for one more loss: top up to the full deposit
            cash -= dep - eq
            eq = dep
            buys += 1
            low = min(low, cash)
    cash += eq if eq <= dep else dep + split * (eq - dep)
    res[0], res[1], res[2], res[3] = cash, -low, buys, 0


def score(v):
    y, cash = v[:2]
    return y * min(1., y / cash / 2) if y > 0 else y


def call(fn, w, *a):
    res = np.empty(4)
    fn(a[0], *WIN[w], *a[1:], res)
    y = res[0] / ((WIN[w][1] - WIN[w][0]) / 365.25)
    return (y * (1 - FX) if y > 0 else y), res[1], int(res[2]), int(res[3])


def progs():
    P = {n: (ttp, [(S, fee, e, r) for e in RK for r in RK], 2e-4, 1) for n, (S, fee) in TTP.items()}
    P.update({f"Own $10K deposit, keep {s:.0%}": (own, [(1e4, r, s) for r in OWN], 1.5e-4, 0) for s in SPLIT})
    return P


def job(a):
    mk, T, sg, f, k = a
    A, u, M = _G[mk]
    P, out, tr = progs(), {}, {}
    for dl, la in ((1, 379), (0, 385)):
        tr[dl] = walk(*A, u, M, T, sg, dl, la, f, k)
    for n, (fn, cells, cost, dl) in P.items():
        b = max(((min(score(call(fn, w, tr[dl], *ce, cost)) for w in ("2016-20", "2021-23")), q) for q, ce in enumerate(cells)), key=lambda z: (z[0], -z[1]))
        ce = cells[b[1]]
        out[n] = (b[0], ce, {w: call(fn, w, tr[dl], *ce, cost) for w in WIN}, call(fn, "2024-26", tr[dl], *ce, 2 * cost)[0])
    return a, out


def show(n, a, v, med=None):
    sc, ce, w, x2 = v
    y, cash = w["2024-26"][:2]
    ok = [y >= 1e4 and y / cash >= 2, w["2016-20"][0] >= 0 and w["2021-23"][0] >= 0, x2 > 0, med is None or med >= 1e4]
    print(f"  {n:28s} {a[0]} +{a[1]}m {'follow' if a[2] > 0 else 'fade'} stop {a[3]} target {a[4]:g} cell {tuple(ce)[-2:]} | " + " ".join(f"{x} {z[0]:>8,.0f}" for x, z in w.items())
          + f" | cash {cash:,.0f} ratio {y / cash:.1f} bought {w['2024-26'][2]} | 2x cost {x2:,.0f}" + (f" | top-20 median {med:,.0f}" if med is not None else "")
          + " | " + ("PASS stage 1" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, z in enumerate(ok) if not z)))


def main():
    for m in ("NQ", "ES", "RTY"):
        _G[m] = days(m)
    J = list(it.product(("NQ", "ES", "RTY"), TS, (1, -1), FS, KS))
    job(J[0])
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(job, J, chunksize=8))
    print(f"STOCKFIRSTLOSS: {len(J):,} setups; days " + ", ".join(f"{m} {len(_G[m][1])}" for m in _G))
    for n in progs():
        rk = sorted(R, key=lambda a: (-round(R[a][n][0], 4), a))[:20]
        show(n, rk[0], R[rk[0]][n], float(np.median([R[a][n][2]["2024-26"][0] for a in rk])))
    print("The current bot's setting (NQ +5m follow, stop 0.125 is not on the grid: 0.1 and 0.15 shown, target 8):")
    for n in progs():
        for f in (.1, .15):
            a = ("NQ", 5, 1, f, 8.)
            show(n, a, R[a][n])
    print("Average result per trade after cost, in R, bot-like setting (NQ +5m follow 0.15 x8):")
    tr = walk(*_G["NQ"][0], *_G["NQ"][1:], 5, 1, 0, 385, .15, 8.)
    for w, (a, b) in WIN.items():
        z = tr[(tr[:, 0] >= a) & (tr[:, 0] < b)]
        r = z[:, 1] - 1.5e-4 / z[:, 4]
        q = np.cumsum(r)
        print(f"    {w}: {len(z)} trades {r.mean():+.3f} R (t {r.mean() / r.std() * len(z) ** .5:.1f}), deepest losing stretch {(np.maximum.accumulate(q) - q).max():.0f} R")


if __name__ == "__main__":
    main()
