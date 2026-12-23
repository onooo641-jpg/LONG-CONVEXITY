"""PERPBOOK (docs/PREREG_PERPBOOK_20261223.md): walk-forward multi-coin books on perp / crypto prop firms.

    uv run --with numba python -u -m scripts.perpbook_20261223
"""
import itertools as it
import multiprocessing as mp
import os
import sys

import numpy as np
import pandas as pd
from numba import njit

import scripts.cfdother2_20261223 as X

COINS = ("BTC", "ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "LINK", "AVAX", "LTC")
T0 = int(pd.Timestamp("2018-01-01").value // 60_000_000_000)
T1 = int(pd.Timestamp("2026-10-28").value // 60_000_000_000)
NH = (T1 - T0) // 60
HOF = {y: (int(pd.Timestamp(f"{y}-01-01").value // 60_000_000_000) - T0) // 60 for y in range(2018, 2027)}
HOF[2027] = NH
STOPS, TGT = (.2, .35, .7), (2., 5., 20.)
RISK, CAPS, BUFS = (.001, .002, .004, .007), (9., .01, .02), (.02, .04, .06)
YRS = range(2021, 2027)
# size fee targets dd daily split | kind | min days, day threshold | first/every payout days | cost crypto, cost NQ (None = no index), lev BTC/ETH, lev NQ | pay cap
P = {
    "E8 One dd6 100K": (1e5, 488., (.09,), .06, .04, .8, "one", 0, 0., 0, 0, 8e-4, 3e-4, 15., 15., 0.),
    "E8 One dd10 100K": (1e5, 680., (.15,), .10, .066, .8, "one", 0, 0., 0, 0, 8e-4, 3e-4, 15., 15., 0.),
    "E8 One dd14 100K": (1e5, 870., (.21,), .14, .092, .8, "one", 0, 0., 0, 0, 8e-4, 3e-4, 15., 15., 0.),
    "E8 Pro 100K": (1e5, 488., (.08,), .08, .025, .8, "pro", 0, 0., 0, 0, 8e-4, 3e-4, 15., 15., 0.),
    "E8 Classic 50K": (5e4, 405., (.08,), .05, .02, .8, "od", 0, 0., 0, 0, 8e-4, 3e-4, 15., 15., 0.),
    "Velotrade 2-Step 100K": (1e5, 769., (.10, .05), .10, .05, .8, "ev", 5, .008, 14, 7, 8e-4, 6e-4, 5., 5., -20.),
    "Velotrade 1-Step 100K": (1e5, 1075., (.10,), .07, .04, .8, "ev", 5, .008, 14, 7, 8e-4, 6e-4, 5., 5., -20.),
    "Propr Classic 100K": (1e5, 999., (.10,), .06, .03, .8, "od", 0, 0., 0, 0, 10.5e-4, None, 10., 1., 0.),
    "Propr Pro 100K": (1e5, 699., (.12,), .05, .03, .8, "od", 0, 0., 0, 0, 10.5e-4, None, 10., 1., 0.),
    "Propr Turbo 100K": (1e5, 450., (.09,), .03, .03, .8, "od", 0, 0., 0, 0, 10.5e-4, None, 10., 1., 0.),
    "CFT 2-Phase 100K": (1e5, 660., (.08, .05), .10, .05, .8, "ev", 0, 0., 30, 30, 7.5e-4, 2.5e-4, 20., 20., 0.),
    "CFT 1-Phase Pro 100K": (1e5, 689., (.12,), .05, .03, .8, "ev", 7, -9., 10, 10, 7.5e-4, 2.5e-4, 20., 20., 0.),
    "HyroTrader 2-Step 200K": (2e5, 969., (.10, .05), .10, .05, .8, "hy", 4, -9., 14, 14, 13e-4, None, 10., 1., .05),
    "DojiFunded 2-Step 100K": (1e5, 805., (.10, .05), .08, .05, .8, "od", 0, 0., 0, 0, 12e-4, 5.3e-4, 10., 20., 0.),
}
KIND = {"one": 0, "pro": 1, "od": 2, "ev": 3, "hy": 4}
_D = {}
ADD = os.environ.get("PBADD", "") == "1"      # Addendum A


def coin(m):
    b = pd.read_parquet(f"data/cache/{m}USDT_5m.parquet") if m != "NQ" else X.load("NQ")
    b = b[(b.ts >= pd.Timestamp("2017-08-01", tz="UTC")) & (b.ts < pd.Timestamp("2026-10-28", tz="UTC"))].reset_index(drop=True)
    t = b.ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    o, h, l, c = (b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    d = t // 1440
    g = pd.DataFrame({"d": d, "h": h, "l": l}).groupby("d").agg(h=("h", "max"), l=("l", "min"), n=("h", "size"))
    g = g[g.n >= 100]
    rg = ((g.h - g.l) / g.l).rolling(20).median().shift(1)
    M = pd.Series(d).map(rg).ffill().to_numpy()
    return dict(t=t, o=o, h=h, l=l, c=c, M=M, d=d, um=t % 1440, ts=b.ts)


def signals():
    """rule -> {coin: (bar index, direction)}; the entry is that bar's close"""
    S = {}
    cl = {}
    for m in COINS:
        z = _D[m]
        c, um, d = z["c"], z["um"], z["d"]
        n = len(c)
        for A in (0, 480, 810, 960):
            st = np.flatnonzero(um == A)
            for T in (30, 60, 120, 240):
                e = st + T // 5 - 1
                s2, e2 = st[e < n], e[e < n]
                ok = (um[e2] == A + T - 5) & (d[e2] == d[s2])
                s2, e2 = s2[ok], e2[ok]
                sg = np.sign(c[e2] - z["o"][s2])
                for q, nm in ((1, ""), (-1, " fade")):
                    S.setdefault(("DRIVE", f"DRIVE{A}+{T}{nm}"), {})[m] = (e2[sg != 0], (q * sg[sg != 0]).astype(np.int8))
        for A in (0, 480, 960):
            i = np.flatnonzero(um == (A - 5) % 1440)
            for L, th in it.product((96, 288), (.75, 1.25)):
                j = i[i >= L]
                r = c[j] / c[j - L] - 1
                ok = np.abs(r) > th * z["M"][j]
                for q, nm in ((1, ""), (-1, " fade")):
                    S.setdefault(("BIG", f"BIG{A} {L // 12}h>{th}{nm}"), {})[m] = (j[ok], (q * np.sign(r[ok])).astype(np.int8))
        i = np.flatnonzero(um == 1435)
        cl[m] = pd.Series(i, index=d[i]), pd.Series(c[i], index=d[i])
        for N in (10, 20, 60):
            x = cl[m][1]
            r = np.sign(x / x.reindex(x.index - N).to_numpy() - 1).fillna(0)
            ok = (r != 0).to_numpy()
            S.setdefault(("TREND", f"TREND{N}"), {})[m] = (i[ok], r[ok].to_numpy().astype(np.int8))
    px = pd.DataFrame({m: cl[m][1] for m in COINS})
    for N in (1, 3, 7, 28):
        r = px / px.reindex(px.index - N).to_numpy() - 1
        k = r.rank(axis=1)
        cnt = r.notna().sum(axis=1)
        for q, nm in ((1, ""), (-1, " rev")):
            for m in COINS:
                dr = np.where(cnt < 7, 0, np.where(k[m] > cnt - 3, 1, np.where(k[m] <= 3, -1, 0)))
                sr = pd.Series(dr, index=px.index)
                sr = sr[sr != 0]
                S.setdefault(("RANK", f"RANK{N}{nm}"), {})[m] = (cl[m][0].reindex(sr.index).to_numpy().astype(np.int64), (q * sr.to_numpy()).astype(np.int8))
    z = _D["NQ"]
    ny = z["ts"].dt.tz_convert("America/New_York")
    mn = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()
    st = np.flatnonzero(mn == 570)
    for T in (5, 15, 60):
        e = st + T // 5 - 1
        s2, e2 = st[e < len(mn)], e[e < len(mn)]
        ok = mn[e2] == 570 + T - 5
        s2, e2 = s2[ok], e2[ok]
        sg = np.sign(z["c"][e2] - z["o"][s2])
        S[("NQ", f"NQ+{T}")] = {"NQ": (e2[sg != 0], sg[sg != 0].astype(np.int8))}
    return S


@njit(cache=True)
def stream(ix, dr, t, o, h, l, c, M, f, k, hold, wt, T0, NH, cls, out):
    """out rows: 0 mark change (R), 1 worst in the hour (R, <= 0), 2-4 entries 1/stop by class, 5-7 open 1/stop at the hour's end by class"""
    busy = -1
    n = len(t)
    for x in range(len(ix)):
        i = ix[x]
        if i <= busy or i + 1 >= n or not (M[i] > 0) or t[i] < T0:
            continue
        p, d = c[i], float(dr[x])
        sp = f * M[i]
        sl, tp = p * (1 - d * sp), p * (1 + d * k * sp)
        u = wt / (sp * p)
        hr = (t[i + 1] - T0) // 60
        if hr >= NH:
            break
        out[2 + cls, hr] += wt / sp
        m0, w, v = 0.0, 0.0, 0.0
        j = i + 1
        while True:
            hh = (t[j] - T0) // 60
            if hh != hr:
                out[0, hr] += v - m0
                out[1, hr] += w
                for q in range(hr, min(hh, NH)):
                    out[5 + cls, q] += wt / sp
                m0, w, hr = v, 0.0, hh
                if hr >= NH:
                    break
            adv = l[j] if d > 0 else h[j]
            fav = h[j] if d > 0 else l[j]
            ex = 0.0
            if d * (o[j] - sl) <= 0:
                ex = o[j]
            elif d * (adv - sl) <= 0:
                ex = sl
            w = min(w, d * u * ((ex if ex > 0 else adv) - p) - m0)
            if ex == 0 and d * (fav - tp) >= 0:
                ex = tp
            if ex == 0 and (t[j] + 5 - t[i] - 5 >= hold or j + 1 >= n):
                ex = c[j]
            v = d * u * ((ex if ex > 0 else c[j]) - p)
            if ex > 0:
                out[0, hr] += v - m0
                out[1, hr] += w
                break
            j += 1
        busy = j - 1 if j > i + 1 else i


def build(r, sig=None):
    (fam, nm), f, k, hold = r
    out = np.zeros((8, NH))
    for m, (ix, dr) in (sig or _D["S"][(fam, nm)]).items():
        z = _D[m]
        stream(ix, dr, z["t"], z["o"], z["h"], z["l"], z["c"], z["M"], f, k, hold, 3. if m == "NQ" else 1., T0, NH, 2 if m == "NQ" else 0 if m in ("BTC", "ETH") else 1, out)
    return out.astype(np.float32)


@njit(cache=True)
def seg(st, A, h0, h1, S, fee, tg, dd, dl, split, kind, mind, thr, d1, dn, cC, cN, L1, L3, pc, re_, rf, cap, lg, buf, cm):
    """st: 0 cash 1 top 2 dip 3 buys 4 pays 5 phase 6 bal 7 floor 8 good days 9 days since funding/payout 10 npay 11 best 12 tot 13 progress 14 biggest"""
    flat, re = 0, 1
    base = st[6]
    nph = len(tg)
    for h in range(h0, h1):
        if h % 24 == 0:
            base = st[6]
            if flat:
                re, flat = 1, 0
        if not flat:
            r = rf if st[5] >= nph else re_
            pr = h - 1 if h > h0 else h
            mg = r * (max(A[5, h], A[5, pr]) / L1 + max(A[6, h], A[6, pr]) / 2. + max(A[7, h], A[7, pr]) / L3)
            q = r * S * (1. if mg <= 1 else 1 / mg)
            cs = q * cm * (A[2, h] * cC + A[3, h] * (cC + 2e-4) + A[4, h] * cN + (A[5, h] + A[6, h] + A[7, h]) * 3e-4 / 24)
            if re:
                cs += q * cm * (A[5, pr] * cC + A[6, pr] * (cC + 2e-4) + A[7, pr] * cN)
                re = 0
            lo = st[6] + q * A[1, h] - cs
            if lo <= st[7] or lo <= base - dl * S:
                st[0] -= fee
                st[3] += 1
                st[2] = max(st[2], st[1] - st[0])
                st[5], st[6], st[7], st[8], st[9], st[10], st[11], st[12], st[13] = 0, 0., -dd * S, 0, 0, 0, 0., 0., 0.
                flat = 1
                base = 0.
                continue
            st[6] += q * A[0, h] - cs
            if st[6] - base >= cap * S or st[6] - base <= -lg * S:
                flat = 1
        if h % 24 == 23:
            p = st[6] - base
            if kind == 1 and p > .02 * S:
                p = .02 * S
                st[6] = base + p
            if kind == 0:
                st[7] = max(st[7], min(0., st[6] - dd * S))
            if p >= thr * S and p != 0:
                st[8] += 1
            if st[5] < nph:
                g = tg[int(st[5])] * S
                st[13] += min(p, .4 * g) if kind == 4 else p
                if st[13] >= g and st[6] >= g and st[8] >= mind:
                    st[5] += 1
                    st[6], st[7], st[8], st[9], st[11], st[12], st[13] = 0., -dd * S, 0, 0, 0., 0., 0.
                    re = 1
                continue
            st[9] += 1
            st[11] = max(st[11], p)
            st[12] += p
            a = 0.
            if kind == 0:
                x = st[6] - max(0., st[7] + buf * S)
                if x > .5 * dl * S and st[12] > 0 and st[11] <= .4 * st[12]:
                    a = x
            elif kind == 1:
                if st[6] >= .01 * S:
                    a = .5 * st[6]
            elif kind == 2:
                if st[6] >= buf * S:
                    a = st[6]
            elif st[6] >= 100 and st[8] >= mind and st[9] >= (dn if st[10] else d1):
                a = min(st[6], pc * S) if pc > 0 else st[6]
            if a > 0:
                y = split * a
                if pc < 0 and st[10] < 2:
                    y = min(y, -pc * fee)
                st[0] += y
                st[14] = max(st[14], y)
                st[1] = max(st[1], st[0])
                st[4] += 1
                st[10] += 1
                st[6] -= a
                st[8], st[9], st[11], st[12] = 0, 0, 0., 0.
                if kind == 1 and st[10] == 1:
                    st[7] = 0.


def fresh(n):
    s = np.zeros(15)
    s[0], s[2], s[3], s[7] = -P[n][1], P[n][1], 1, -P[n][3] * P[n][0]
    return s


def go(n, st, A, h0, h1, r, cap, buf, cm=1.):
    er, rf = r if isinstance(r, tuple) else (r, r)
    cp, lg = cap if isinstance(cap, tuple) else (cap, 9.)
    S, fee, tg, dd, dl, sp, kd, md, th, d1, dn, cC, cN, L1, L3, pc = P[n]
    seg(st, A, h0, h1, S, fee, np.array(tg), dd, dl, sp, KIND[kd], md, th, d1, dn, cC, cN or 0., L1, L3, pc, er, rf, cp, lg, buf, cm)


def score(n, A, h0, h1, r, cap, buf):
    st = fresh(n)
    go(n, st, A, h0, h1, r, cap, buf)
    y = st[0] / ((h1 - h0) / 8766)
    return y * min(1., y / st[2] / 2) if y > 0 else y


def fams(n):
    return ("DRIVE", "BIG", "RANK", "TREND") + (("NQ",) if P[n][12] else ())


def rules():
    out = []
    for q in _D["S"]:
        for f, k in it.product(STOPS, TGT):
            for hd in ((1440, 4320) if q[0] in ("RANK", "TREND") else (480, 1440)):
                out.append((q, f, k, hd))
    return out


def one(r):
    A = build(r)
    return r, A


def pick1(ri):
    """best risk of one rule for every program and training window"""
    A = _D["A"][ri]
    fam = _D["R"][ri][0][0]
    o = {}
    for n in P:
        if fam not in fams(n):
            continue
        for y in YRS:
            for tl in (2, 3, 4):
                h0 = HOF[max(2018, y - tl)] if y - tl >= 2018 else HOF[2018]
                o[n, y, tl] = max(score(n, A, h0, HOF[y], r, 9., .04) for r in RISK)
    return ri, o


def books(j):
    n, y, tl, best = j
    h0, h1 = HOF[max(2018, y - tl)], HOF[y]
    F = [f for f in fams(n) if f in best]
    top = None
    for k in (1, 2, len(F)):
        for c in it.combinations(F, k):
            A = sum(_D["A"][best[f]] for f in c) / len(c)
            fast = all(_D["R"][best[f]][3] <= 1440 for f in c)
            for r, cp, bf in it.product(it.product(RISK, RISK) if ADD else RISK, (it.product(CAPS, (9., .015)) if ADD else CAPS) if fast else (9.,), BUFS if P[n][6] in ("one", "od") else (.04,)):
                s = score(n, A, h0, h1, r, cp, bf)
                if top is None or s > top[0]:
                    top = (s, tuple(best[f] for f in c), r, cp, bf)
    return (n, y, tl), top


def play(n, plan, ys, cm=1., arr=None):
    st = fresh(n)
    for y in ys:
        _, c, r, cp, bf = plan[y]
        A = sum((arr or _D["A"])[i] for i in c) / len(c)
        go(n, st, A, HOF[y], HOF[y + 1], r, cp, bf, cm)
    yr = st[0] / ((HOF[ys[-1] + 1] - HOF[ys[0]]) / 8766)
    return yr * (.98 if yr > 0 else 1), st[2], int(st[3]), int(st[4]), st[14]


def rnd(j):
    n, plan, sd = j
    rng = np.random.default_rng(sd)
    arr = {}
    for y in (2024, 2025, 2026):
        for i in plan[y][1]:
            if i not in arr:
                r = _D["R"][i]
                arr[i] = build(r, {m: (ix, rng.choice(np.array([-1, 1], np.int8), len(ix))) for m, (ix, _) in _D["S"][r[0]].items()})
    return play(n, plan, (2024, 2025, 2026), arr=arr)[0]


def main():
    for m in (*COINS, "NQ"):
        _D[m] = coin(m)
    _D["S"] = signals()
    _D["R"] = rules()
    one(_D["R"][0])
    fk = mp.get_context("fork")
    with fk.Pool(4) as p:
        _D["A"] = [a for _, a in p.imap(one, _D["R"], chunksize=8)]
    print(f"PERPBOOK: {len(_D['R'])} rules, {len(P)} programs, walk-forward {YRS[0]}-{YRS[-1]}", flush=True)
    score("E8 One dd6 100K", _D["A"][0], 0, 1000, .001, 9., .04)
    with fk.Pool(4) as p:
        best = {}
        for ri, o in p.imap_unordered(pick1, range(len(_D["R"])), chunksize=8):
            f = _D["R"][ri][0][0]
            for q, s in o.items():
                z = best.setdefault(q, {})
                if f not in z or (s, -ri) > z[f]:
                    z[f] = (s, -ri)
        plan = dict(p.imap_unordered(books, [(*q, {f: -v[1] for f, v in z.items()}) for q, z in best.items()], chunksize=2))
    ok1 = []
    for n in P:
        pl = {tl: {y: plan[n, y, tl] for y in YRS} for tl in (2, 3, 4)}
        a, b = play(n, pl[3], (2024, 2025, 2026)), play(n, pl[3], (2021, 2022, 2023))
        x2 = play(n, pl[3], (2024, 2025, 2026), 2.)[0]
        alt = [play(n, pl[tl], (2024, 2025, 2026))[0] for tl in (2, 3, 4)]
        ok = [a[0] >= 1e4 and a[0] / a[1] >= 2, b[0] >= 0, x2 > 0, float(np.median(alt)) >= 1e4]
        print(f"  {n:23s} 24-26 {a[0]:>8,.0f} cash {a[1]:>7,.0f} ratio {a[0] / a[1]:>4.1f} bought {a[2]} payouts {a[3]} biggest {a[4]:,.0f} | 21-23 {b[0]:>8,.0f} cash {b[1]:,.0f} | 2x cost {x2:,.0f} | train 2/3/4y "
              + "/".join(f"{v:,.0f}" for v in alt) + " | " + ("C1-C4 ok" if all(ok) else "fail " + ",".join(f"C{i + 1}" for i, v in enumerate(ok) if not v)), flush=True)
        if ADD:
            opt = {}
            for y in (2024, 2025, 2026):
                for i in pl[3][y][1]:
                    q = _D["A"][i].copy()
                    q[1] = 0.
                    opt[i] = q
            o = play(n, pl[3], (2024, 2025, 2026), arr=opt)
            print(f"      bound without intra-hour worst price: {o[0]:,.0f} on {o[1]:,.0f}")
        for y in (2024, 2025, 2026):
            s, c, r, cp, bf = pl[3][y]
            print(f"      {y}: " + " + ".join(f"{_D['R'][i][0][1]} f{_D['R'][i][1]} k{_D['R'][i][2]:g} {_D['R'][i][3] // 60}h" for i in c) + f" | risk {r} cap {cp} buf {bf:.0%} | training score {s:,.0f}")
        if all(ok):
            ok1.append((n, pl[3], a[0]))
    for n, pl, y in ok1:
        with fk.Pool(4) as p:
            fl = np.array(p.map(rnd, [(n, pl, s) for s in range(100)], chunksize=5))
        print(f"  C5 {n}: random directions median {np.median(fl):,.0f}, beaten {np.mean(fl < y):.0%} -> " + ("STAGE 2 PASS" if np.mean(fl < y) >= .95 else "fail C5"), flush=True)


if __name__ == "__main__":
    main()
