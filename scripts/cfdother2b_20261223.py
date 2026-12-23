"""CFDOTHER2 Addendum B: one Nasdaq trade and one crypto trade a day in the same account.

    MK=ETH uv run --with numba python -u -m scripts.cfdother2b_20261223
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp

import numpy as np

import scripts.cfdother2_20261223 as X

NQS = [(f"DRIVE0930+{T}", 1, f, k, 390) for T in (5, 15, 30, 60) for f in (.1, .2, .35) for k in (5., 8., 20.)]
CRS = [(f"DRIVE0000u+{T}", -1, f, k, 660) for T in (30, 60, 120) for f in (.1, .2, .35, .5) for k in (5., 8., 20.)]
_L = {}


def legs():
    """market -> {config: trades with times in minutes instead of bar indices}"""
    raw = {}
    for m in ("NQ", "BTC", "ETH"):
        X.MK = m
        b = X.load(m)
        t = (b.ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")).astype(float)
        sg, M = X.signals(b, m)
        arr = tuple(b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
        out = {}
        for a in (NQS if m == "NQ" else CRS):
            tr = X.walk(*sg[a[0]], a[1], *arr, t, M, *a[2:])
            tr[:, 0], tr[:, 1] = t[tr[:, 0].astype(int)], t[tr[:, 1].astype(int)]
            out[a] = tr
        raw[m] = out
    pair = {}
    for a in CRS:
        x, y = raw["BTC"][a], raw["ETH"][a]
        _, i, j = np.intersect1d(x[:, 0], y[:, 0], return_indices=True)
        x, y = x[i], y[j]
        r = (x[:, 2] + y[:, 2]) / 2
        pair[a] = np.c_[x[:, 0], np.maximum(x[:, 1], y[:, 1]), r, (x[:, 3] + y[:, 3]) / 2, np.maximum(r, 0), 2 / (1 / x[:, 5] + 1 / y[:, 5])]
    _L.update(NQ=raw["NQ"], ETH=raw["ETH"], PAIR=pair)


def merged(a, mk, c, n, cm=1.0):
    """Both legs on one clock. Cost is folded into R-units through an equivalent stop: cost is charged as costR = cost_bp / stop."""
    x, y = _L["NQ"][a], _L[mk][c]
    ci, li = X.costlev(n, "NQ")
    cc, lc = X.costlev(n, "ETH")
    z = []
    for tr, cost, lev in ((x, ci, li), (y, cc, lc)):
        w = np.c_[tr, (cost * cm + X.HOLDCOST * (tr[:, 1] - tr[:, 0]) / 1440) / tr[:, 5], lev * tr[:, 5]]
        z.append(w)
    z = np.concatenate(z)
    z = z[np.argsort(z[:, 0], kind="stable")]
    keep = np.ones(len(z), bool)
    last = -1.0
    for q in range(len(z)):
        if z[q, 0] < last:
            keep[q] = False
        else:
            last = z[q, 1]
    return z[keep]


def run(n, z, cell, lo, hi):
    """Turn costs into the accounts' own inputs: R, worst and best are net of cost, so the account runs at cost 0. The leverage cap scales a trade's R only when it binds."""
    er, rf, (every, thr, mind) = cell
    size, fee, tg, dd, daily, trail, split, _ = X.PROG[n]
    tr = z[:, :6].copy()
    tr[:, 2] -= z[:, 6]
    tr[:, 3] += z[:, 6]
    tr[:, 4] = np.maximum(tr[:, 4] - z[:, 6], 0)
    t = np.r_[tr[:, 0], tr[:, 1]]                           # acct reads times through indices
    m = len(tr)
    tr[:, 0], tr[:, 1] = np.arange(m), np.arange(m, 2 * m)
    tr[:, 5] = z[:, 7]                                      # rr = min(rr, 1 x (lev x stop))
    res = np.empty(4)
    if n.startswith("Vanta"):
        VANTA(tr, t, lo, hi, size, fee, split, 0.0, 1.0, er, rf, res)
    else:
        ACCT(tr, t, lo, hi, size, fee, np.array(tg), dd, daily, trail, split, float(every), thr, mind, 0.0, 1.0, er, rf, n.startswith("Propr"), res)
    y = res[0] / ((hi - lo) / 525960)
    return (y * (1 - X.FXH) if y > 0 else y), res[1], int(res[2]), int(res[3])


ACCT = VANTA = None
WIN = {"24-26": (X.tmin("2024-01-01"), X.tmin("2026-10-28")), "21-23": (X.tmin("2021-01-01"), X.tmin("2024-01-01")), "18-20": (X.tmin("2018-01-01"), X.tmin("2021-01-01"))}


def nohold():
    """The same account functions with the holding cost set to 0 (it is already inside the trades)."""
    global ACCT, VANTA
    import inspect

    from numba import njit
    ns = {"np": np, "njit": njit, "HOLDCOST": 0.0}
    for f in (X.acct, X.vanta):
        exec(inspect.getsource(f.py_func).replace("@njit(cache=True)", "@njit"), ns)
    ACCT, VANTA = ns["acct"], ns["vanta"]


def job(j):
    a, mk, c = j
    out = {}
    for n in X.PROG:
        z = merged(a, mk, c, n)
        best = None
        for ce in X.cells(n):
            sc = 1e9
            for q in ("18-20", "21-23"):
                y, cash = run(n, z, ce, *WIN[q])[:2]
                sc = min(sc, y * min(1.0, y / cash / 2) if y > 0 else y)
            if best is None or sc > best[0]:
                best = (sc, ce)
        out[n] = (*best, run(n, z, best[1], *WIN["24-26"])[:2])
    return j, out


def main():
    legs()
    nohold()
    jobs = list(it.product(NQS, ("ETH", "PAIR"), CRS))
    job(jobs[0])
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(job, jobs, chunksize=16))
    print(f"CFDOTHER2 Addendum B COMBO: {len(jobs):,} pairs of trades x risk cells x {len(X.PROG)} programs")
    for n in X.PROG:
        rk = sorted(R, key=lambda a: (-round(R[a][n][0], 4), a))[:20]
        j, (sc, ce, _) = rk[0], R[rk[0]][n]
        w = {x: run(n, merged(*j, n), ce, *v) for x, v in WIN.items()}
        x2 = run(n, merged(*j, n, 2.0), ce, *WIN["24-26"])[0]
        med = float(np.median([R[q][n][2][0] for q in rk]))
        y, cash = w["24-26"][:2]
        ok = [y >= 10e3 and y / cash >= 2, w["21-23"][0] >= 0 and w["18-20"][0] >= 0, x2 > 0, med >= 10e3]
        a, mk, c = j
        print(f"  {n:26s} NQ {a[0][5:]} f{a[2]} k{a[3]:g} + {mk} fade {c[0][5:]} f{c[2]} k{c[3]:g} risk {ce[0]:.1%}/{ce[1]:.1%} pay {ce[2]} | score {sc:,.0f} | "
              + " ".join(f"{x} {v[0]:,.0f}" for x, v in w.items()) + f" | cash {cash:,.0f} ratio {y / cash:.1f} bought {w['24-26'][2]} payouts {w['24-26'][3]}"
              + f" | 2x cost {x2:,.0f} | top-20 median {med:,.0f} | " + ("PASS stage 1" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, v in enumerate(ok) if not v)), flush=True)


if __name__ == "__main__":
    main()
