"""CFDZERO (docs/PREREG_CFDZERO_20261225.md): the FundingPips figures rebuilt from raw prices with no code from the old engine.
uv run python -u scripts/zero_20261225.py      (ZERO_EARLY=1: signal and entry one minute earlier, the first run)"""
import glob
import multiprocessing as mp
import os
import statistics

import numpy as np
import pandas as pd

SIG = 574 if os.environ.get("ZERO_EARLY") else 575                         # signal = close of this bar, entry = open of the next
LAST = 29919.0                                                             # price level at which "1 point worse" is meant


def load():
    x = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob("data/raw/NQ_v_0_1m_*.parquet"))])
    x["ts"] = pd.to_datetime(x.ts, utc=True)
    x = x.drop_duplicates("ts").sort_values("ts")
    ny = x.ts.dt.tz_convert("America/New_York")
    x["m"] = ny.dt.hour * 60 + ny.dt.minute
    x["d"] = ny.dt.date
    x = x[(x.m >= 570) & (x.m <= 955) & (x.d >= pd.Timestamp("2015-06-01").date())]
    return {d: g[["m", "open", "high", "low", "close"]].to_numpy(float) for d, g in x.groupby("d", sort=True)}


def walk(days, side=lambda i, s: s):
    """one trade a day, in calendar order; nothing after the entry bar's open is read before the entry"""
    ranges, out = [], []
    for i, (d, b) in enumerate(days.items()):
        at = {int(r[0]): r for r in b}
        if len(ranges) >= 20 and all(k in at for k in (570, SIG, SIG + 1)) and max(at) >= 950:
            s = 0 if at[SIG][4] == at[570][1] else (1 if at[SIG][4] > at[570][1] else -1)
            s = side(i, s)
            if s:
                px, stop = at[SIG + 1][1], .125 * statistics.median(ranges[-20:])
                worst = best = 0.
                for m, o, h, l, c in b[b[:, 0] >= SIG + 1]:
                    down, up = ((px - l), (h - px)) if s > 0 else ((h - px), (px - l))
                    if down >= stop:
                        gap = max(stop, (px - o) * s)
                        res, how = -1.066 * gap, "stop"
                        worst = max(worst, 1.066 * gap)
                        break
                    worst = max(worst, down)
                    if up >= 8 * stop:
                        res, how, best = 8 * stop, "target", 8 * stop
                        break
                    best = max(best, up)
                    res, how = (o - px) * s if m == 955 else (c - px) * s, "time"
                    if m == 955:
                        break
                out.append((d, s, px, stop, res, worst, best, m, how))
        ranges.append(b[:, 2].max() - b[:, 3].min())
    return out


def account(tr, size=10000., fee=77., day_lim=.02, new=False):
    """tr: (date, side, entry, stop, points, worst, best, exit minute, how) -> list of (date, dollars)"""
    ev, funded, bal, review, paid = [(tr[0][0], -fee)], False, 0., None, False
    for d, _, px, stop, pts, worst, best, m, _ in tr:
        if funded and review is not None:
            while review <= d:
                if bal >= .01 * size:
                    x = .8 * bal
                    ev.append((review, x - (15 if x < 500 else 0)))
                    bal, paid = 0., True
                review += pd.Timedelta(days=14)
        if funded and review is None:
            review = d + pd.Timedelta(days=14)
        risk, lev = (.015, 20) if not funded else (.008, 15) if new and paid else (.009, 5)
        q = np.floor(min(risk * size / stop, lev * size / px) / .2 + 1e-9) * .2          # dollars a point: 0.01 lots of 20
        cost = q * (.000075 * px + px / LAST)
        if q * worst + cost >= min(day_lim * (size + bal), .12 * size + bal):
            ev.append((d + pd.Timedelta(days=1), -fee))                                  # account lost: buy the next one
            funded, bal, review = False, 0., None
            continue
        if not funded and q * best - cost >= .12 * size - bal:
            funded, bal = True, 0.
            continue
        net = q * pts - cost
        if funded and net > 0 and 595 <= m <= 605:
            net = 0.
        bal += net
        if not funded and bal >= .12 * size:
            funded, bal = True, 0.
    return ev


def shuffled(tr, seed, n=200, weeks=148):
    """the same weeks in a different order, four at a time, on a new calendar"""
    wk = {}
    for t in tr:
        wk.setdefault(t[0] - pd.Timedelta(days=t[0].weekday()), []).append(t)
    keys, g, base = sorted(wk), np.random.default_rng(seed), pd.Timestamp("2024-01-01").date()
    for _ in range(n):
        order = [keys[(a + b) % len(keys)] for a in g.integers(0, len(keys), weeks // 4) for b in range(4)]
        yield [(base + pd.Timedelta(days=7 * j + t[0].weekday()), *t[1:]) for j, k in enumerate(order) for t in wk[k]]


def yearly(tr, seed=101, n=200, **kw):
    x = np.array([sum(v for _, v in account(h, **kw)) for h in shuffled(tr, seed, n)]) / (148 * 7 / 365.25) * .985
    return x


def cut(tr, a, b):
    return [t for t in tr if a <= str(t[0]) < b]


MK = {"2016-23": ("2016-01-01", "2024-01-01"), "2024-26": ("2024-01-01", "2026-11-01")}


def per_trade(tr):
    return np.array([(t[4] - .000075 * t[2] - t[2] / LAST) / t[3] for t in tr])


def coin(seed):
    g = np.random.default_rng(1000 + seed)
    flips = g.choice([-1, 1], len(DAYS) + 1)
    tr = walk(DAYS, lambda i, s: int(flips[i]) if s else 0)
    return [(per_trade(cut(tr, *v)).mean(), yearly(cut(tr, *v), n=60).mean()) for v in MK.values()]


def main():
    global DAYS
    DAYS = load()
    real = walk(DAYS)
    pd.DataFrame(real, columns="day side entry stop points worst best minute how".split()).to_csv("data/cache/zero_trades.csv", index=False)
    print(f"{len(DAYS)} days read, {len(real)} trades, {real[0][0]} to {real[-1][0]}")
    prev = {"s": 0}

    def yesterday(i, s):
        p, prev["s"] = prev["s"], s or prev["s"]
        return p
    late, flip = walk(DAYS, yesterday), walk(DAYS, lambda i, s: -s)
    with mp.get_context("fork").Pool(4) as p:
        c = np.array(p.map(coin, range(40), chunksize=1))
    print("market | rule | trades | wins | average result per trade, in stops, after costs (t) | $10K account a year, average of 200 shuffles | losing")
    for j, (q, v) in enumerate(MK.items()):
        for n, tr in (("the bot", real), ("opposite side", flip), ("yesterday's side", late)):
            x, y = per_trade(cut(tr, *v)), yearly(cut(tr, *v))
            print(f"  {q} | {n:16s} | {len(x)} | {np.mean(x > 0):.0%} | {x.mean():+.3f} ({x.mean() / x.std() * len(x) ** .5:+.1f}) | {y.mean():,.0f} | {np.mean(y < 0):.0%}")
        y, y0, e = yearly(cut(real, *v), new=True), yearly(cut(real, *v)), c[:, j]
        print(f"  {q} | the bot, new file after payout 1 | | | | {y.mean():,.0f} ({y.mean() / y0.mean() - 1:+.0%})")
        print(f"  {q} | 40 coin flips: per trade average {e[:, 0].mean():+.3f}, best {e[:, 0].max():+.3f}; account average {e[:, 1].mean():,.0f}, 95% {np.percentile(e[:, 1], 95):,.0f}, best {e[:, 1].max():,.0f}; bot beats {np.mean(e[:, 1] < y0.mean()):.0%}")
    ds = sorted({str(t[0])[:7] for t in real if "2016" <= str(t[0]) < "2025-11"})
    r = []
    for m in ds:
        a = pd.Timestamp(m + "-01").date()
        r.append(sum(v for _, v in account([t for t in real if a <= t[0] < a + pd.Timedelta(days=365)])))
    r = np.array(r)
    y = np.array([d[:4] for d in ds])
    print(f"real calendar, start every month, one year: {len(r)} starts, in profit {np.mean(r > 0):.0%}, typical {np.median(r):,.0f}, worst {r.min():,.0f}, best {r.max():,.0f}")
    print("  by start year, typical: " + ", ".join(f"{k} {np.median(r[y == k]):,.0f} ({np.mean(r[y == k] > 0):.0%})" for k in sorted(set(y))))


if __name__ == "__main__":
    main()
