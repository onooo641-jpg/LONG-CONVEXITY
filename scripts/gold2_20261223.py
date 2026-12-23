"""CFDBIG3 Part 3 GOLD2 stage 1: opening drive on gold (PAXG bars), BTC and ETH as a second daily trade.

uv run python -u -m scripts.gold2_20261223
"""
import multiprocessing as mp

import numpy as np
import pandas as pd

STARTS, COST = ("03:00", "08:20", "08:30", "09:30", "10:00", "20:00"), {"PAXG": .0003, "BTC": .0008, "ETH": .0008}


def trades(mk):
    d = pd.read_parquet(f"data/cache/{mk}USDT_5m.parquet")
    if not isinstance(d.index, pd.DatetimeIndex):
        c = next(x for x in d.columns if "time" in x.lower() or x.lower() in ("ts", "date"))
        v = d[c]
        d.index = pd.to_datetime(v, unit="ms", utc=True) if pd.api.types.is_numeric_dtype(v) else pd.to_datetime(v, utc=True)
    d = d.tz_localize("UTC") if d.index.tz is None else d
    d = d[d.index >= "2020-07-01"].tz_convert("America/New_York")
    d = d[d.index.dayofweek < 5]
    g = d.groupby(d.index.date)
    med = (g.high.max() - g.low.min()).rolling(20).median().shift(1)
    o, h, l, c = (d[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    pos = pd.Series(np.arange(len(d)), index=d.index)
    out = []
    for st in STARTS:
        p0 = pos.at_time(st)
        for n in (1, 2, 3):
            for f in (.125, .25):
                for k in (4, 8):
                    for hold in (60, 78):
                        for ts, i in p0.items():
                            M = med.get(ts.date(), np.nan)
                            e = i + n                              # entered at the open of the bar after the drive
                            if not M > 0 or e + 2 >= len(c) or (d.index[e] - ts).seconds != 300 * n:
                                continue
                            dr = np.sign(c[e - 1] - o[i])
                            if dr == 0:
                                continue
                            S, px, last = f * M, o[e], min(e + hold, len(c)) - 1
                            hh, ll = h[e:last + 1], l[e:last + 1]
                            ad = (px - ll) if dr > 0 else (hh - px)
                            fa = (hh - px) if dr > 0 else (px - ll)
                            a, b = np.argmax(ad >= S), np.argmax(fa >= k * S)
                            sa, tb = ad[a] >= S, fa[b] >= k * S
                            if sa and (not tb or a <= b):          # same bar: stop first
                                pts = -S
                            elif tb:
                                pts = k * S
                            else:
                                pts = dr * (c[last] - px)
                            out.append((st, n, f, k, hold, ts.date(), pts / S - COST[mk] * px / S))
    return mk, pd.DataFrame(out, columns=["st", "n", "f", "k", "hold", "day", "R"])


def main():
    nq = pd.read_pickle("data/cache/cfdboot_prep.pkl")["real"]
    us = pd.Series(nq.pts.to_numpy() / nq.S.to_numpy(), index=pd.to_datetime(nq.day).dt.date)
    with mp.get_context("fork").Pool(3) as p:
        for mk, t in p.imap(trades, COST):
            y = pd.to_datetime(t.day)
            a, b = t[y < "2024-01-01"], t[y >= "2024-01-01"]
            ka = ["st", "n", "f", "k", "hold"]
            ma, mb = a.groupby(ka).R.agg(["mean", "std", "count"]), b.groupby(ka).R.agg(["mean", "std", "count"])
            z = ma["mean"].idxmax()
            s = b.set_index(ka).loc[[z]].set_index("day").R
            j = pd.concat([s, us], axis=1, join="inner")
            t_ = lambda m: m["mean"] / m["std"] * m["count"] ** .5
            print(f"{mk}: best of {len(ma)} on 2020-09..2023 {z}: {ma.loc[z, 'mean']:+.3f} R (t {t_(ma.loc[z]):.1f}, n {ma.loc[z, 'count']:.0f}); 2024-26 {mb.loc[z, 'mean']:+.3f} R (t {t_(mb.loc[z]):.1f}); correlation with US100 {j.corr().iloc[0, 1]:.2f}"
                  f" | cells >= 0.10 R in both: {((ma['mean'] >= .1) & (mb['mean'] >= .1)).sum()} | rank correlation of cells {ma['mean'].rank().corr(mb['mean'].rank()):.2f}"
                  f" -> {'SURVIVES stage 1' if min(ma.loc[z, 'mean'], mb.loc[z, 'mean']) >= .1 else 'KILL'}")
            for q in ma["mean"].nlargest(5).index:
                print("    ", q, f"{ma.loc[q, 'mean']:+.3f} -> {mb.loc[q, 'mean']:+.3f}")


if __name__ == "__main__":
    main()
