"""PERPBOOK Addendum B: Velotrade 2-Step, ten coins, exact rules on 5-minute bars (shares no code with perpbook).

    uv run --with numba python -u -m scripts.velotrade_book_20261223
"""
import multiprocessing as mp

import numpy as np
import pandas as pd
from numba import njit

COINS = ("BTC", "ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "LINK", "AVAX", "LTC")
T0, T1 = pd.Timestamp("2023-11-01", tz="UTC"), pd.Timestamp("2026-10-28", tz="UTC")
IX = pd.date_range(T0, T1, freq="5min", inclusive="left")
Z = {k: np.full((len(IX), len(COINS)), np.nan) for k in "ohlcr"}
for m, s in enumerate(COINS):
    b = pd.read_parquet(f"data/cache/{s}USDT_5m.parquet")
    b = b[(b.ts >= T0) & (b.ts < T1)].set_index("ts")
    d = b.resample("D").agg({"high": "max", "low": "min"})
    r = ((d.high - d.low) / d.low).rolling(20).median().shift(1)
    b = b.reindex(IX)
    for k, n in zip("ohlc", ("open", "high", "low", "close")):
        Z[k][:, m] = b[n].to_numpy()
    Z["r"][:, m] = r.reindex(IX.floor("D")).to_numpy()
MIN = ((IX.hour * 60 + IX.minute).to_numpy()).astype(np.int64)
DAY = ((IX.normalize() - T0).days.to_numpy()).astype(np.int64)
YEAR = IX.year.to_numpy()
START = int(np.argmax(YEAR == 2024))


@njit(cache=True)
def replay(o, h, l, c, r, mn, day, yr, start, sg, fee, cm, S, risk, f, out):
    n, K = o.shape
    cash, top, dip, buys, pays, big = -fee, 0.0, fee, 1, 0, 0.0
    ph, bal, base, dayp, good, first, last, npay = 0, 0.0, 0.0, 0.0, 0, -1, -1, 0
    B = np.zeros((8, K))
    pos, px, q, sl, tp, t0, op, lastc = B[0], B[1], B[2], B[3], B[4], B[5], B[6], B[7]
    tg = (.10 * S, .05 * S)
    for i in range(start, n):
        u = 0.0
        for m in range(K):
            if pos[m] != 0:
                u += pos[m] * q[m] * ((o[i, m] if o[i, m] == o[i, m] else lastc[m]) - px[m])
        if mn[i] == 30:
            if dayp >= .008 * S:
                good += 1
            dayp = 0.0
            for m in range(K):
                if pos[m] != 0:
                    x = 3e-4 * q[m] * px[m] * cm
                    bal -= x
                    dayp -= x
            base = max(bal, bal + u)
        flat = True
        w = bal
        for m in range(K):
            if pos[m] == 0:
                continue
            if o[i, m] != o[i, m]:                                     # no bar: keep the last value
                w += pos[m] * q[m] * (lastc[m] - px[m])
                continue
            adv = l[i, m] if pos[m] > 0 else h[i, m]
            p = max(adv, min(sl[m], o[i, m])) if pos[m] > 0 else min(adv, max(sl[m], o[i, m]))
            w += pos[m] * q[m] * (p - px[m])
        breach = w <= -.10 * S or w <= base - .05 * S
        if breach:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            ph, bal, base, dayp, good, first, last, npay = 0, 0.0, 0.0, 0.0, 0, -1, -1, 0
            pos[:] = 0
        for m in range(K):
            if o[i, m] != o[i, m]:
                continue
            side = (4e-4 if m < 2 else 5e-4) * cm
            if pos[m] != 0:
                adv, fav = (l[i, m], h[i, m]) if pos[m] > 0 else (h[i, m], l[i, m])
                ex = 0.0
                if pos[m] * (o[i, m] - sl[m]) <= 0:
                    ex = o[i, m]
                elif pos[m] * (adv - sl[m]) <= 0:
                    ex = sl[m]
                elif pos[m] * (fav - tp[m]) >= 0:
                    ex = tp[m]
                elif i - t0[m] >= 288:
                    ex = c[i, m]
                if ex > 0:
                    v = pos[m] * q[m] * (ex - px[m]) - q[m] * ex * side
                    bal += v
                    dayp += v
                    pos[m] = 0.0
            if mn[i] == 0:
                op[m] = o[i, m]
            lastc[m] = c[i, m]
            if pos[m] != 0:
                flat = False
        g = good + (1 if dayp >= .008 * S else 0)
        if flat:                                                       # phase end and payout only with nothing open
            if ph < 2 and bal >= tg[ph] and g >= 5:
                ph += 1
                bal, base, dayp, good = 0.0, 0.0, 0.0, 0
            elif ph == 2 and first >= 0 and bal >= 100 and g >= 5 and (i - last >= 2016 if npay else i - first >= 4032):
                p = .8 * bal
                if npay < 2:
                    p = min(p, 20 * fee)
                cash += p
                big = max(big, p)
                top = max(top, cash)
                pays += 1
                npay += 1
                bal, base, dayp, good, last = 0.0, 0.0, 0.0, 0, i
        if mn[i] == 55:
            for m in range(K):
                if pos[m] != 0 or not (r[i, m] > 0) or c[i, m] != c[i, m] or op[m] == 0 or c[i, m] == op[m]:
                    continue
                dr = -1.0 if c[i, m] > op[m] else 1.0
                dr *= sg[day[i], m]
                st = f * r[i, m]
                k = 20.0 if yr[i] == 2026 else 2.0
                px[m], pos[m] = c[i, m], dr
                sl[m], tp[m] = px[m] * (1 - dr * st), px[m] * (1 + dr * k * st)
                q[m] = risk / st * S / px[m]
                t0[m] = i
                x = q[m] * px[m] * (4e-4 if m < 2 else 5e-4) * cm
                bal -= x
                dayp -= x
                if ph == 2 and first < 0:
                    first = i
    out[0], out[1], out[2], out[3], out[4] = cash, dip, buys, pays, big


def go(fee=769.0, cm=1.0, seed=None, risk=.004):
    sg = np.ones((int(DAY[-1]) + 1, len(COINS))) if seed is None else np.random.default_rng(seed).choice([-1.0, 1.0], (int(DAY[-1]) + 1, len(COINS)))
    x = np.empty(5)
    replay(Z["o"], Z["h"], Z["l"], Z["c"], Z["r"], MIN, DAY, YEAR, START, sg, fee, cm, 1e5, risk, .7, x)
    y = x[0] / ((len(IX) - START) / 105192)
    return y * (.98 if y > 0 else 1), *x[1:]


def flip(s):
    return go(seed=s)[0]


if __name__ == "__main__":
    a = go()
    with mp.get_context("fork").Pool(4) as p:
        fl = np.array(p.map(flip, range(200)))
    for lab, v in (("list $769", a), ("own 20% code $615", go(615.0)), ("2x cost", go(cm=2.0))):
        print(f"Velotrade 2-Step 100K ten coins, {lab}: 2024-26 {v[0]:,.0f}/yr on {v[1]:,.0f} (ratio {v[0] / v[1]:.1f}), {v[2]:.0f} bought, {v[3]:.0f} payouts, biggest {v[4]:,.0f}")
    print(f"random directions: median {np.median(fl):,.0f}, beaten {np.mean(fl < a[0]):.0%}")
    ok = [a[0] >= 1e4 and a[0] / a[1] >= 2, go(cm=2.0)[0] > 0, np.mean(fl < a[0]) >= .95]
    print("PASS" if all(ok) else "FAIL " + ",".join(n for n, v in zip(("C1", "C3", "C5"), ok) if not v))
