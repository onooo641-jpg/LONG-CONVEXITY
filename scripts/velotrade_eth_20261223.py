"""OTHERTYPES Addendum C: Velotrade x ETH, exact rules, bar-by-bar replay written separately from cfdother2.

    uv run --with numba python -u -m scripts.velotrade_eth_20261223
"""
import itertools as it
import multiprocessing as mp

import numpy as np
import pandas as pd
from numba import njit

b = pd.read_parquet("data/cache/ETHUSDT_5m.parquet")
b = b[b.ts < pd.Timestamp("2026-10-28", tz="UTC")].sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
T = (b.ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64"))          # bar start, minutes
O, H, L, C = (b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
g = pd.DataFrame({"d": T // 1440, "h": H, "l": L}).groupby("d").agg(h=("h", "max"), l=("l", "min"))
RNG = pd.Series(T // 1440).map(((g.h - g.l) / g.l).rolling(20).median().shift(1)).to_numpy()
PLAN = {"2-Step": (769.0, np.array([.10, .05]), .10, .05), "1-Step": (1075.0, np.array([.10]), .07, .04)}
S = 1e5


@njit(cache=True)
def replay(T, O, H, L, C, R, sgn, lo, hi, fee, tg, mdd, dll, f, k, er, rf, cm, out):
    """Every number used at a decision is known at that bar's close."""
    side, slip, fund = 3e-4, 1e-4, 3e-4
    cash, top, dip, buys, pays = -fee, 0.0, fee, 1, 0
    ph, bal, base, dayp, good, first, last, npay = 0, 0.0, 0.0, 0.0, 0, -1, -1, 0
    pos, px, q, sl, tp, t0, sig = 0.0, 0.0, 0.0, 0.0, 0.0, 0, 0
    op, ds = 0.0, 0
    for i in range(1, len(T)):
        if T[i] < lo:
            continue
        if T[i] >= hi:
            break
        m = T[i] % 1440
        if m == 30:                                                    # new Velotrade day
            if dayp >= .008 * S:
                good += 1
            dayp = 0.0
            if pos != 0:
                c = fund * q * O[i] * cm
                bal -= c
                dayp -= c
            eq = bal + pos * q * (O[i] - px)
            base = max(bal, eq)
            if ph == len(tg) and pos == 0 and bal >= 100 and good >= 5 and first >= 0 and (T[i] - last >= 10080 if npay else T[i] - first >= 14 * 1440):
                p = .8 * bal
                if npay < 2:
                    p = min(p, 20 * fee)
                cash += p
                top = max(top, cash)
                pays += 1
                npay += 1
                bal, base, good, last = 0.0, 0.0, 0, T[i]
        if pos != 0:                                                   # manage the open trade on this bar
            adv, fav = (L[i], H[i]) if pos > 0 else (H[i], L[i])
            ex = 0.0
            if pos * (O[i] - sl) <= 0:
                ex = O[i]
            elif pos * (adv - sl) <= 0:
                ex = sl
            worst = ex if ex > 0 else adv
            e = bal + pos * q * (worst - px) - (q * worst * (side + slip) * cm if ex > 0 else 0.0)
            if e <= -mdd * S or e <= base - dll * S:                   # breach: buy again
                cash -= fee
                buys += 1
                dip = max(dip, top - cash)
                ph, bal, base, dayp, good, first, last, npay, pos = 0, 0.0, 0.0, 0.0, 0, -1, -1, 0, 0.0
                continue
            if ex == 0 and pos * (fav - tp) >= 0:
                ex = tp
            if ex == 0 and T[i] + 5 - t0 >= 1440:
                ex = C[i]
            if ex > 0:
                v = pos * q * (ex - px) - q * ex * (side + slip) * cm
                bal += v
                dayp += v
                pos = 0.0
                if ph < len(tg) and bal >= tg[ph] * S and good + (dayp >= .008 * S) >= 5:
                    ph += 1
                    bal, base, dayp, good = 0.0, 0.0, 0.0, 0
        if m == 0:
            op, ds = O[i], T[i]
        if m == 55 and pos == 0 and T[i] - ds == 55 and R[i] > 0 and C[i] != op:   # 01:00 UTC
            if ph < len(tg) and bal >= tg[ph] * S and good >= 5:
                ph += 1
                bal, base, dayp, good = 0.0, 0.0, 0.0, 0
            d = -1.0 if C[i] > op else 1.0
            if sgn[T[i] // 1440 - T[0] // 1440] < 0:
                d = -d
            st = f * R[i]
            fd = ph == len(tg)
            q = min((rf if fd else er) / st, 5.0 if fd else 6.0) * S / C[i]
            px, pos, sl, tp, t0 = C[i], d, C[i] * (1 - d * st), C[i] * (1 + d * k * st), T[i] + 5
            c = q * px * (side + slip) * cm
            bal -= c
            dayp -= c
            if fd and first < 0:
                first = T[i]
    out[0], out[1], out[2], out[3] = cash, dip, buys, pays


W = {w: tuple(int(pd.Timestamp(x).value // 60_000_000_000) for x in v) for w, v in
     {"18-20": ("2018-01-01", "2021-01-01"), "21-23": ("2021-01-01", "2024-01-01"), "24-26": ("2024-01-01", "2026-10-28")}.items()}
ND = int(T[-1] // 1440 - T[0] // 1440 + 2)
ONE = np.ones(ND)


def go(pl, w, ce, cm=1.0, sgn=ONE):
    fee, tg, mdd, dll = PLAN[pl]
    o = np.empty(4)
    replay(T, O, H, L, C, RNG, sgn, *W[w], fee, tg, mdd, dll, *ce, cm, o)
    y = o[0] / ((W[w][1] - W[w][0]) / 525960)
    return y * (.98 if y > 0 else 1), o[1], int(o[2]), int(o[3])


def score(j):
    pl, ce = j
    s = 1e9
    for w in ("18-20", "21-23"):
        y, c = go(pl, w, ce)[:2]
        s = min(s, y * min(1, y / c / 2) if y > 0 else y)
    return j, s


def flip(j):
    pl, ce, sd = j
    return go(pl, "24-26", ce, 1.0, np.random.default_rng(sd).choice([-1.0, 1.0], ND))[0]


def main():
    go("2-Step", "18-20", (.2, 20., .015, .015))
    cells = list(it.product((.1, .2, .35), (5., 8., 20.), (.01, .015, .02), (.005, .01, .015)))
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.map(score, [(pl, c) for pl in PLAN for c in cells]))
        for pl in PLAN:
            rk = sorted(cells, key=lambda c: (-round(R[pl, c], 4), c))
            for lab, ce in (("chosen", rk[0]), ("stage-1 cell", (.2, 20., .015, .015))):
                r = {w: go(pl, w, ce) for w in W}
                y, c, n, k = r["24-26"]
                x2 = go(pl, "24-26", ce, 2.0)[0]
                fl = np.array(p.map(flip, [(pl, ce, s) for s in range(200)]))
                print(f"Velotrade {pl} 100K ETH {lab}: stop {ce[0]} target {ce[1]:g} risk {ce[2]:.1%}/{ce[3]:.1%} | 2018-20 {r['18-20'][0]:,.0f} 2021-23 {r['21-23'][0]:,.0f} 2024-26 {y:,.0f} | cash {c:,.0f} ratio {y / c:.1f} "
                      f"bought {n} payouts {k} | 2x cost {x2:,.0f} | coin flip median {np.median(fl):,.0f}, beaten {np.mean(fl < y):.0%} | top-20 median {np.median([go(pl, '24-26', q)[0] for q in rk[:20]]):,.0f}", flush=True)


if __name__ == "__main__":
    main()
