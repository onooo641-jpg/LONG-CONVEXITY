"""CFDOTHER2 (docs/PREREG_CFDOTHER2_20261223.md): strategy search for perp / crypto prop firms.

    uv run --with numba python -u -m scripts.cfdother2_20261223 NQ|ES|BTC|ETH|XAU
"""
from __future__ import annotations

import multiprocessing as mp
import os
import pickle
import sys

import numpy as np
import pandas as pd
from numba import njit

MK = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("NQ", "ES", "BTC", "ETH", "XAU", "PAIR", "PAXG") else os.environ.get("MK", "NQ")
END = pd.Timestamp("2026-10-28", tz="UTC")
FS, KS = (.1, .2, .35, .5, .75, 1., 1.5), (1., 2., 3., 5., 8., 20.)
HOLD = (390, 1440, 4320, 14400, 43200)          # minutes
RISK = (.005, .01, .015)
HOLDCOST = 3e-4                                 # of notional per day
FXH = .02
# name: size, fee, [targets], dd, daily, trailing, split, payout ("od", threshold) or ("ev", days, min traded days)
PROG = {
    "Propr Max 50K": (50e3, 495., (.10,), .05, .03, 0, .8, "od"), "Propr Classic 1-Step 100K": (1e5, 999., (.10,), .06, .03, 0, .8, "od"),
    "Propr Turbo 100K": (1e5, 450., (.09,), .03, .03, 0, .8, "od"), "Propr Pro 100K": (1e5, 699., (.12,), .05, .03, 0, .8, "od"),
    "Propr Classic 2-Step 100K": (1e5, 749., (.05, .10), .08, .05, 1, .8, "od"),
    "CFT 2-Phase 100K": (1e5, 660., (.08, .05), .10, .05, 0, .8, "ev30"), "CFT 1-Phase Pro 100K": (1e5, 689., (.12,), .05, .03, 0, .8, "ev10")}
PROG["Vanta 60/40 100K"] = (1e5, 549., (.10,), .05, .03, 0, .6, "van")
PS = os.environ.get("PERPSET", "")
if PS:                                          # OTHERTYPES (docs/PREREG_OTHERTYPES_20261223.md)
    PROG = {
        "Velotrade 2-Step 100K": (1e5, 769., (.10, .05), .10, .05, 0, .8, "ev14"), "Velotrade 1-Step 100K": (1e5, 1075., (.10,), .07, .04, 0, .8, "ev14"),
        "Velotrade PRO 200K": (2e5, 1114., (.10,), .03, .03, 0, .8, "ev14"),
        "DojiFunded 2-Step 100K": (1e5, 805., (.10, .05), .08, .05, 0, .8, "od"), "DojiFunded 1-Step 100K": (1e5, 899., (.10,), .06, .03, 0, .8, "od"),
        "TradoVault 2-Step 100K": (1e5, 700., (.08, .05), .08, .05, 0, .7, "ev7"), "TradoVault 1-Step 100K": (1e5, 700., (.10,), .06, .03, 0, .7, "ev7")}
if PS == "_perp2":                              # OTHERTYPES Addendum D
    PROG = {
        "HyroTrader 2-Step 200K": (2e5, 969., (.10, .05), .10, .05, 0, .8, "ev14"),
        "E8 One perps dd10 100K": (1e5, 488., (.15,), .10, .04, 1, .8, "od"), "E8 One perps dd14 100K": (1e5, 488., (.21,), .14, .04, 1, .8, "od")}
PAY = {"van": ((7, 0., 0),), "ev14": ((14, 0., 5),), "ev7": ((7, 0., 5),), "od": ((0, .02, 0), (0, .05, 0)), "ev30": ((30, 0., 0),), "ev10": ((10, 0., 7), (30, 0., 0))}


def costlev(n, mk):
    idx, cry = mk in ("NQ", "ES"), mk in ("BTC", "ETH", "PAIR")   # gold and PAXG: neither
    if n.startswith(("Velotrade", "DojiFunded", "TradoVault")):
        c = {"V": (4e-4, 6e-4), "D": (5.3e-4, 12e-4), "T": (2.5e-4, 10e-4)}[n[0]]
        return (c[1] if cry else c[0]), (10. if cry else 20.)
    if n.startswith("Hyro"):
        return 13e-4, 10.
    if n.startswith("E8 One"):
        return (6e-4 if cry else 3.8e-4), (15. if cry else 20.)
    if n.startswith("Vanta"):
        return (7.5e-4 if cry else 2.5e-4), (10. if cry else 8. if idx else 6.)
    if n.startswith("CFT"):
        return (7.5e-4 if cry else 2.5e-4), 20.
    if n.startswith("Propr Max"):
        return (10.5e-4 if cry else 2.5e-4), (40. if idx else 10. if cry else 20.)
    return (10.5e-4 if cry else 11e-4), (10. if idx or cry else 8.)


def load(mk):
    if mk in ("NQ", "ES"):
        from ict import data as D
        b = D.load("1m") if mk == "NQ" else D.load_raw("ES_v_0_1m_*.parquet")
        b = b[(b.ts >= "2015-06-01") & (b.ts < END)][["ts", "open", "high", "low", "close"]].drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
        o, c = b.open.to_numpy(float), b.close.to_numpy(float)
        j = np.r_[1.0, o[1:] / c[:-1]]
        t = b.ts.dt
        m = (t.month.isin([3, 6, 9, 12]) & t.day.between(6, 22) & (t.hour == 0) & (t.minute <= 1)).to_numpy()
        q = pd.DataFrame({"i": np.flatnonzero(m), "j": j[m], "q": b.ts[m].dt.strftime("%Y%m").to_numpy()})
        r = q.loc[q.groupby("q").j.apply(lambda s: (s - 1).abs().idxmax())]
        adj = np.ones(len(b))
        for i, x in zip(r.i, r.j):                 # ratio back-adjustment: all earlier prices scaled to the new contract
            adj[:i] *= x
        for x in ("open", "high", "low", "close"):
            b[x] = b[x].to_numpy(float) * adj
    elif mk == "XAU":
        b = pd.read_parquet("data/cache/XAUUSD_1m.parquet")
    else:
        b = pd.read_parquet(f"data/cache/{mk}USDT_5m.parquet")
    b = b[b.ts < END]
    b = b.set_index("ts").resample("5min").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    return b


def signals(b, mk):
    """name -> (bar indices, directions). A signal at bar i uses closes up to bar i; entry = close[i]."""
    ny = b.ts.dt.tz_convert("America/New_York")
    mn = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()              # bar start
    day = ny.dt.normalize().dt.tz_localize(None).to_numpy().astype("datetime64[D]").astype(int)
    o, h, l, c = (b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    n = len(b)
    out = {}
    um = (b.ts.dt.hour * 60 + b.ts.dt.minute).to_numpy()
    ud = b.ts.dt.normalize().dt.tz_localize(None).to_numpy().astype("datetime64[D]").astype(int)
    anchors = [("0930", mn, day, 570)] + ([("0000u", um, ud, 0), ("0800u", um, ud, 480), ("1600u", um, ud, 960)] if mk in ("BTC", "ETH") else [("1800", mn, day, 1080)])
    for nm, mm, dd, A in anchors:
        st = np.flatnonzero(mm == A)
        for T in (5, 15, 30, 60, 120, 240):
            e = st + T // 5 - 1
            ok = e < n
            s, e2 = st[ok], e[ok]
            ok = (mm[e2] == A + T - 5) & (dd[e2] == dd[s])
            s, e2 = s[ok], e2[ok]
            d = np.sign(c[e2] - o[s]).astype(np.int8)
            out[f"DRIVE{nm}+{T}"] = (e2[d != 0], d[d != 0])
    per = 288 if mk in ("BTC", "ETH") else 276
    H, Lo = pd.Series(h), pd.Series(l)
    for N in (.5, 1, 3, 5, 10, 20):
        w = int(N * per)
        hi, lo = H.rolling(w).max().shift(1).to_numpy(), Lo.rolling(w).min().shift(1).to_numpy()
        d = np.where(c > hi, 1, np.where(c < lo, -1, 0)).astype(np.int8)
        i = np.flatnonzero(d)
        out[f"BREAK{N:g}"] = (i, d[i])
    e = np.flatnonzero(mn == 570)                                 # the 09:30 bar closes at 09:35
    for N in (1, 5, 20, 60):
        p = np.r_[np.full(N, np.nan), c[e][:-N]]
        d = np.nan_to_num(np.sign(c[e] - p)).astype(np.int8)
        out[f"MOM{N}"] = (e[d != 0], d[d != 0])
    out["LONG"] = (e, np.ones(len(e), np.int8))
    # median 24h range of the previous 20 UTC days, known at the start of each day
    g = pd.DataFrame({"d": ud, "h": h, "l": l}).groupby("d").agg(h=("h", "max"), l=("l", "min"), n=("h", "size"))
    g = g[g.n >= 100]
    m = ((g.h - g.l) / g.l).rolling(20).median().shift(1)
    M = pd.Series(ud).map(m).to_numpy() * c                       # days without >= 100 bars (Sundays): forward fill
    M = pd.Series(M / c).ffill().to_numpy() * c
    return out, M


@njit(cache=True)
def walk(sig, d, sgn, o, h, l, c, t, M, f, k, hold):
    n, N = len(sig), len(c)
    out = np.empty((n, 6))
    m, busy = 0, -1
    for x in range(n):
        i = sig[x]
        if i <= busy or i + 1 >= N or not (M[i] > 0):
            continue
        dr, px, S = d[x] * sgn, c[i], f * M[i]
        sl, tp = px - dr * S, px + dr * k * S
        mae = mfe = 0.0
        j = i + 1
        while True:
            if dr * (o[j] - sl) <= 0:
                r = dr * (o[j] - px)
                mae = max(mae, -r)
                break
            adv, fav = (px - l[j], h[j] - px) if dr > 0 else (h[j] - px, px - l[j])
            if adv >= S:
                r, mae = -S, max(mae, S)
                break
            mae = max(mae, adv)
            if fav >= k * S:
                r = max(k * S, dr * (o[j] - px)) if dr * (o[j] - tp) > 0 else k * S
                mfe = max(mfe, r)
                break
            mfe = max(mfe, fav)
            if t[j] + 5 - t[i] - 5 >= hold or j + 1 >= N:
                r = dr * (c[j] - px)
                break
            j += 1
        out[m, 0], out[m, 1], out[m, 2], out[m, 3], out[m, 4], out[m, 5] = i, j, r / S, mae / S, mfe / S, S / px
        m += 1
        busy = j - 1 if j > i + 1 else i           # the exit bar's own close may signal again
    return out[:m]


@njit(cache=True)
def acct(tr, t, lo, hi, size, fee, tg, dd, daily, trail, split, every, thr, mind, cost, lev, er, rf, touch, res):
    """res <- (net $, worst dip, bought, payouts). Times t in minutes."""
    cash, top, dip, buys, pays = -fee, 0.0, fee, 1, 0
    ph, bal, peak, days, rev = 0, 0.0, 0.0, 0, -1.0
    nph = len(tg)
    cday, cbal = -1, 0.0                            # balance at the start of the current UTC day
    for x in range(len(tr)):
        i, j = int(tr[x, 0]), int(tr[x, 1])
        if t[i] < lo:
            continue
        if t[i] >= hi:
            break
        fund = ph == nph
        if fund and every > 0:
            while rev <= t[i]:
                if bal > 0 and days >= mind:
                    cash += split * bal
                    bal, days, peak = 0.0, 0, 0.0
                    pays += 1
                    top = max(top, cash)
                rev += every * 1440
        dn = t[i] // 1440
        if dn != cday:
            cday, cbal = dn, bal
        rr = rf if fund else er
        sp = tr[x, 5]
        rr = min(rr, lev * sp)                      # leverage cap
        cst = rr / sp * (cost + HOLDCOST * (t[j] - t[i]) / 1440) * size
        a, g, v = rr * size * tr[x, 3] + cst, rr * size * tr[x, 4] - cst, rr * size * tr[x, 2] - cst
        if trail:
            peak = max(peak, bal + g)
            fl = min(peak - dd * size, 0.0)
        else:
            fl = -dd * size
        if bal - a <= fl or max(cbal, bal) - (bal - a) >= daily * size:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            ph, bal, peak, days = 0, 0.0, 0.0, 0
            cday = -1
            continue
        if not fund and (bal + v >= tg[ph] * size or (touch and bal + g >= tg[ph] * size)):
            ph += 1
            bal, peak, days = 0.0, 0.0, 0
            rev = t[j] + every * 1440
            cday = -1
            continue
        bal += v
        days += 1
        peak = max(peak, bal)
        if t[j] // 1440 != cday:
            cday, cbal = t[j] // 1440, bal - v
        if fund and every == 0 and bal >= thr * size:
            cash += split * bal
            bal, peak, days = 0.0, 0.0, 0
            pays += 1
            top = max(top, cash)
            cday = -1
    if ph == nph and every > 0:
        while rev <= hi:
            if bal > 0 and days >= mind:
                cash += split * bal
                bal, days = 0.0, 0
                pays += 1
            rev += every * 1440
    res[0], res[1], res[2], res[3] = cash, dip, buys, pays


@njit(cache=True)
def vanta(tr, t, lo, hi, S, fee, split, cost, lev, er, rf, res):
    """Classic -> Grow (CFDOTHER Addendum A rules; Pro is not credited: conservative). Weekly rewards never reduce equity."""
    cash, top, dip, buys, pays = -fee, 0.0, fee, 1, 0
    st, back, bal, paid, hwm, rev = 0, 1, 0.0, 0.0, 0.0, 0.0      # st 0 challenge, 1 Classic, 2 Grow
    for x in range(len(tr)):
        i, j = int(tr[x, 0]), int(tr[x, 1])
        if t[i] < lo:
            continue
        if t[i] >= hi:
            break
        while st > 0 and rev <= t[i]:
            if bal > paid:
                cash += split * (1.3 if st == 2 else 1.0) * (bal - paid)
                paid = bal
                pays += 1
                top = max(top, cash)
            rev += 10080
        sp = tr[x, 5]
        rr = min(rf if st else er, lev * sp)
        cst = rr / sp * (cost + HOLDCOST * (t[j] - t[i]) / 1440) * S
        a, v = rr * S * tr[x, 3] + cst, rr * S * tr[x, 2] - cst
        if (st < 2 and (bal - a <= -.05 * S or a >= .03 * S)) or (st == 2 and (bal - a <= hwm - .08 * S or a >= .05 * S)):
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            back = max(st, 1) if st else back
            st, bal, paid, hwm = 0, 0.0, 0.0, 0.0
            continue
        bal += v
        hwm = max(hwm, bal)
        if st == 0 and bal >= .10 * S:
            st, bal, paid, hwm, rev = back, 0.0, 0.0, 0.0, t[j] + 10080
        elif st == 1 and bal >= .03 * S:
            cash += split * (bal - paid)
            pays += 1
            top = max(top, cash)
            st, bal, paid, hwm, rev = 2, 0.0, 0.0, 0.0, t[j] + 10080
    while st > 0 and rev <= hi:
        if bal > paid:
            cash += split * (1.3 if st == 2 else 1.0) * (bal - paid)
            paid = bal
            pays += 1
        rev += 10080
    res[0], res[1], res[2], res[3] = cash, dip, buys, pays


def tmin(s):
    return float(pd.Timestamp(s, tz="UTC").value // 60_000_000_000)


Y0 = 2020 if MK == "PAXG" else 2018 if MK in ("BTC", "ETH", "PAIR") else 2016
YRS = [(tmin(f"{y}-01-01"), tmin(f"{y + 1}-01-01")) for y in range(Y0, 2024)]
WIN = {"24-26": (tmin("2024-01-01"), tmin("2026-10-28")), "21-23": (tmin("2021-01-01"), tmin("2024-01-01")), "early": (tmin(f"{Y0}-01-01"), tmin("2021-01-01"))}
_G = {}


def run(n, tr, cell, lo, hi, cm=1.0):
    size, fee, tg, dd, daily, trail, split, _ = PROG[n]
    er, rf, (every, thr, mind) = cell
    cost, lev = costlev(n, MK)
    res = np.empty(4)
    if n.startswith("Vanta"):
        vanta(tr, _G["t"], lo, hi, size, fee, split, cost * cm, lev, er, rf, res)
    else:
        acct(tr, _G["t"], lo, hi, size, fee, np.array(tg), dd, daily, trail, split, float(every), thr, mind, cost * cm, lev, er, rf, n.startswith("Propr"), res)
    y = res[0] / ((hi - lo) / 525960)
    return (y * (1 - FXH) if y > 0 else y), res[1], int(res[2]), int(res[3])


def cells(n):
    return [(er, rf, p) for er in RISK for rf in RISK for p in PAY[PROG[n][7]]]


def trades(a):
    nm, sgn, f, k, hd = a
    if MK != "PAIR":
        s, d = _G["sig"][nm]
        return walk(s, d, sgn, *_G["arr"], _G["t"], _G["M"], f, k, hd)
    x, y = (walk(*g["sig"][nm], sgn, *g["arr"], _G["t"], g["M"], f, k, hd) for g in _G["pair"])
    _, i, j = np.intersect1d(x[:, 0], y[:, 0], return_indices=True)
    x, y = x[i], y[j]                                            # both coins entered on the same bar, half the risk each
    keep, last = [], -1.0
    for q in range(len(x)):
        if x[q, 0] >= last:
            keep.append(q)
            last = max(x[q, 1], y[q, 1])
    x, y = x[keep], y[keep]
    m = np.empty_like(x)
    m[:, 0], m[:, 1] = x[:, 0], np.maximum(x[:, 1], y[:, 1])
    m[:, 2], m[:, 3], m[:, 4] = (x[:, 2] + y[:, 2]) / 2, (x[:, 3] + y[:, 3]) / 2, np.maximum((x[:, 2] + y[:, 2]) / 2, 0)   # worst losses added; no equity-touch credit
    m[:, 5] = 2 / (1 / x[:, 5] + 1 / y[:, 5])
    return m


def job(a):
    tr = trades(a)
    out = {}
    for n in PROG:
        best = None
        for ce in cells(n):
            sc = 1e9
            for q in ("early", "21-23"):           # amendment 2: $/yr, scaled down while $/yr / cash is under 2
                y, cash = run(n, tr, ce, *WIN[q])[:2]
                sc = min(sc, y * min(1.0, y / cash / 2) if y > 0 else y)
            if best is None or sc > best[0]:
                best = (sc, ce)
        out[n] = (*best, run(n, tr, best[1], *WIN["24-26"])[:2])
    return a, out


def setup():
    if MK == "PAIR":
        bs = [load(m) for m in ("BTC", "ETH")]
        ts = np.intersect1d(bs[0].ts, bs[1].ts)
        bs = [b[b.ts.isin(ts)].reset_index(drop=True) for b in bs]
        _G["pair"] = []
        for b in bs:
            sg, M = signals(b, "BTC")
            _G["pair"].append(dict(arr=tuple(b[x].to_numpy(float) for x in ("open", "high", "low", "close")), sig=sg, M=M))
        _G["t"] = (bs[0].ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")).astype(float)
        a, e = _G["pair"]
        _G["sig"] = {k: v for k, v in a["sig"].items() if k.startswith("DRIVE")}
        return bs[0]
    b = load(MK)
    _G["arr"] = tuple(b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    _G["t"] = (b.ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")).astype(float)
    _G["sig"], _G["M"] = signals(b, MK)
    return b


def main():
    b = setup()
    jobs = [(s, g, f, k, hd) for s in _G["sig"] for g in (1, -1) for f in FS for k in KS for hd in (HOLD if MK != "PAIR" else HOLD[:3])]
    job(jobs[0])
    print(f"CFDOTHER2 {MK}: {len(b):,} five-minute bars {b.ts.iloc[0]:%Y-%m-%d}..{b.ts.iloc[-1]:%Y-%m-%d}; {len(jobs):,} settings x risk cells x {len(PROG)} programs", flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", 4))) as p:
        R = dict(p.imap_unordered(job, jobs, chunksize=32))
    pickle.dump(R, open(f"data/cache/cfdother2_{MK}{PS}.pkl", "wb"))
    for n in PROG:
        rk = sorted(R, key=lambda a: (-round(R[a][n][0], 4), a))[:20]
        a, (sc, ce, _) = rk[0], R[rk[0]][n]
        tr = trades(a)
        w = {x: run(n, tr, ce, *v) for x, v in WIN.items()}
        x2 = run(n, tr, ce, *WIN["24-26"], cm=2.0)[0]
        med = float(np.median([R[q][n][2][0] for q in rk]))
        y, cash = w["24-26"][:2]
        ok = [y >= 10e3 and y / cash >= 2, w["21-23"][0] >= 0 and w["early"][0] >= 0, x2 > 0, med >= 10e3]
        print(f"  {n:26s} {a[0]}{'' if a[1] > 0 else ' fade'} f{a[2]} k{a[3]:g} {a[4] / 1440:.2g}d risk {ce[0]:.1%}/{ce[1]:.1%} pay {ce[2]} | score {sc:,.0f} | "
              + " ".join(f"{x} {v[0]:,.0f}" for x, v in w.items()) + f" | cash {cash:,.0f} ratio {y / cash:.1f} bought {w['24-26'][2]} payouts {w['24-26'][3]}"
              + f" | 2x cost {x2:,.0f} | top-20 median {med:,.0f} | " + ("PASS stage 1" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, v in enumerate(ok) if not v)), flush=True)


if __name__ == "__main__":
    main()
