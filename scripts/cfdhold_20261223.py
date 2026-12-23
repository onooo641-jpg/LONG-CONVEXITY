"""CFDHOLD Stage 1 (docs/PREREG_CFDHOLD_20261223.md): entry 09:35 vs 10:30, same-day vs up to 3 days.

    uv run --with numba python -u -m scripts.cfdhold_20261223
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from numba import njit

import scripts.cfdbest_20261217 as B

COST, SWAP, FX = 1.5e-4, 3e-4, .015
# size, fee at start, fee at pass, target, dd, daily, trailing (locks at start), split, payout every n days, min traded days, min profitable days, buffer, lev, er, rf, no weekend, refund at 1st payout
FIRMS = {
    "Finotive 1-Phase Pro": (1e5, 914., 0., .10, .08, .04, 0, .8, 7, 0, 3, 0., 20., .02, .0125, 0, 0),
    "Finotive 1-Phase": (1e5, 650., 0., .10, .075, .04, 0, .8, 7, 0, 3, 0., 20., .01, .01, 0, 0),
    "Venus 1-Step": (1e5, 450., 0., .08, .15, .06, 0, .95, 14, 5, 0, 0., 20., .01, .01, 0, 0),
    "FXIFY Pay Later 200K": (2e5, 5., 1029., .05, .08, .04, 1, .8, 14, 0, 0, .02, 4., .0075, .005, 1, 0),
    "CMC Direct": (1e5, 549., 0., .10, .06, .04, 0, .8, 1, 0, 0, 0., 20., .01, .01, 0, 1)}


@njit(cache=True)
def walk(e, d, S, last, o, h, l, c, t, k, hold, wk):
    """hold 0 = flat at `last` (15:55 bar); else up to `hold` minutes, and at the Friday 15:55 bar if wk. Columns: entry, exit, R, worst, best, stop/price, worst loss inside one UTC day."""
    out = np.empty((len(e), 7))
    m, busy = 0, -1
    for x in range(len(e)):
        i = e[x]
        if i <= busy or not S[x] > 0:
            continue
        px, s, dr = c[i], S[x], d[x]
        mae = mfe = give = start = eq = 0.0
        day = t[i] // 1440
        j = i
        while True:
            j += 1
            if j >= len(c):
                j -= 1
                r = dr * (c[j] - px)
                break
            if t[j] // 1440 != day:
                day, start = t[j] // 1440, max(eq, 0.0)
            op = dr * (o[j] - px)
            if op <= -s:
                r = op
                break
            adv, fav = (px - l[j], h[j] - px) if dr > 0 else (h[j] - px, px - l[j])
            if adv >= s:
                r = -s
                break
            mae, give = max(mae, adv), max(give, start + adv)
            if fav >= k * s:
                r = max(k * s, op)
                mfe = max(mfe, r)
                break
            mfe = max(mfe, fav)
            eq = dr * (c[j] - px)
            if (hold == 0 and j >= last[x]) or (hold > 0 and t[j] - t[i] >= hold) or (wk and hold > 0 and (t[j] // 1440 + 4) % 7 == 5 and j >= last[x] and _fri(t[j], t[last[x]], last, x, j)):
                r = eq
                break
        mae, give = max(mae, -r), max(give, start - r)
        out[m] = np.array([i, j, r / s, mae / s, mfe / s, s / px, give / s])
        m += 1
        busy = j
    return out[:m]


@njit(cache=True)
def _fri(tj, tl, last, x, j):
    """True at or after the cash close (15:55 bar) of the Friday that contains bar j."""
    for y in range(x, min(x + 8, len(last))):
        if last[y] == j:
            return True
    return False


@njit(cache=True)
def acct(tr, t, lo, hi, F):
    size, fee, act, tg, dd, daily, trail, split, every, mind, minpd, buf, lev, er, rf, _, refund = F
    cash, top, dip, buys, pays = -fee, 0.0, fee, 1, 0
    fund = False
    bal = peak = 0.0
    days = pdays = npay = 0
    lock = False
    rev = 0.0
    for x in range(len(tr)):
        i, j = int(tr[x, 0]), int(tr[x, 1])
        if t[i] < lo:
            continue
        if t[i] >= hi:
            break
        while fund and rev <= t[i]:
            if bal > buf * size and days >= mind:
                cash += split * (bal - buf * size) + (fee if refund and npay == 0 else 0.0)
                bal, days = buf * size, 0
                npay += 1
                pays += 1
                top = max(top, cash)
                lock = lock or trail > 0
            rev += every * 1440
        sp = tr[x, 5]
        rr = min(rf if fund else er, lev * sp)
        cst = rr / sp * (COST + SWAP * ((t[j] - t[i]) // 1440)) * size
        a, g, v, gv = rr * size * tr[x, 3] + cst, rr * size * tr[x, 4] - cst, rr * size * tr[x, 2] - cst, rr * size * tr[x, 6] + cst
        if trail:
            peak = max(peak, bal + g)
            fl = 0.0 if lock else min(peak - dd * size, 0.0)
        else:
            fl = -dd * size
        if bal - a <= fl or gv >= daily * size:
            cash -= fee
            buys += 1
            dip = max(dip, top - cash)
            fund, lock, bal, peak, days, pdays, npay = False, False, 0.0, 0.0, 0, 0, 0
            continue
        bal += v
        days += 1
        pdays += v >= .005 * size
        if not fund and bal >= tg * size and pdays >= minpd:
            fund, bal, peak, days, pdays = True, 0.0, 0.0, 0, 0
            rev = t[j] + every * 1440
            cash -= act
            dip = max(dip, top - cash)
    yrs = (hi - lo) / 525960
    y = cash / yrs
    return (y * (1 - FX) if y > 0 else y), dip, buys, pays


def main():
    b = B.bars("NQ", "2015-01-01", "2026-10-29")
    st, (h, l, c, ts), M = B.family_setups(b)
    o = b.open.to_numpy(float)
    j = np.r_[1.0, o[1:] / c[:-1]]
    tt = b.ts.dt
    m = (tt.month.isin([3, 6, 9, 12]) & tt.day.between(6, 22) & (tt.hour == 0) & (tt.minute <= 1)).to_numpy()
    q = pd.DataFrame({"i": np.flatnonzero(m), "j": j[m], "q": b.ts[m].dt.strftime("%Y%m").to_numpy()})
    r = q.loc[q.groupby("q").j.apply(lambda s: (s - 1).abs().idxmax())]
    adj = np.ones(len(b))
    for i, x in zip(r.i, r.j):
        adj[:i] *= x
    raw = adj.copy()
    o, h, l, c = o * adj, h * adj, l * adj, c * adj
    t = b.ts.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    tm = lambda s: pd.Timestamp(s, tz="UTC").value // 60_000_000_000
    W = {"2024-26": (tm("2024-01-01"), tm("2026-10-28")), "2021-23": (tm("2021-01-01"), tm("2024-01-01")), "2016-20": (tm("2016-01-01"), tm("2021-01-01"))}
    res = {}
    for nm, T, hold in (("A 09:35 same day (bot)", 575, 0), ("B 10:30 same day", 630, 0), ("C 09:35 up to 3 days", 575, 4320), ("D 10:30 up to 3 days", 630, 4320)):
        s = st[("OD", T)]
        e = np.array([x["e"] for x in s])
        d = np.array([x["drive"] for x in s], float)
        la = np.array([x["last"] for x in s])
        S = np.array([.125 * M.get(pd.Timestamp(x["day"]), np.nan) for x in s]) * raw[e]
        S = np.nan_to_num(S)
        tr = {w: walk(e, d, S, la, o, h, l, c, t, 8.0, hold, w) for w in (0, 1)}
        z = tr[0]
        net = z[:, 2] - (COST + SWAP * ((t[z[:, 1].astype(int)] - t[z[:, 0].astype(int)]) // 1440)) / z[:, 5]
        y = t[z[:, 0].astype(int)]
        print(f"{nm}: " + ", ".join(f"{w} {((y >= a) & (y < b_)).sum()} trades net {net[(y >= a) & (y < b_)].mean():+.3f} R" for w, (a, b_) in W.items()))
        for n, F in FIRMS.items():
            res[n, nm] = {w: acct(tr[F[15]], t, a, b_, F) for w, (a, b_) in W.items()}
    names = list(dict.fromkeys(k[1] for k in res))
    print()
    for n in FIRMS:
        for nm in names:
            r = res[n, nm]
            y, cash = r["2024-26"][:2]
            print(f"  {n:22s} {nm:24s} " + " ".join(f"{w} {r[w][0]:>8,.0f}" for w in W) + f" | cash {cash:>6,.0f} ratio {y / cash:>5.1f} bought {r['2024-26'][2]:>3d} payouts {r['2024-26'][3]:>3d}")
    print()
    for nm in names[1:]:
        win = [n for n in FIRMS if all(res[n, nm][w][0] > res[n, names[0]][w][0] for w in W)]
        print(f"{nm}: beats the bot in all three periods at {len(win)} of {len(FIRMS)} firms ({', '.join(win) or 'none'}) -> {'SURVIVES' if len(win) >= 4 else 'DROPPED'}")


if __name__ == "__main__":
    main()
