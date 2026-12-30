"""Description only: the bot's trade entered at other minutes, and one more trade after the target is hit (NQ 1-minute bars, 2016 to 28 Nov 2026).
Same rule each time: side = price now against the 09:30 open, stop 0.125 x median range of 20 days, target 8 stops, out at the end of the 15:54 bar, 1 point + 0.0075% cost.
uv run python -W ignore scripts/entrytimes_20261230.py"""
import glob

import numpy as np
import pandas as pd

b = pd.concat([pd.read_parquet(f)[["ts", "open", "high", "low", "close"]] for f in sorted(glob.glob("data/raw/NQ_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")
b = b[b.ts >= "2015-10-01"]
t = b.ts.dt.tz_convert("America/New_York")
b["m"], b["day"] = t.dt.hour * 60 + t.dt.minute, t.dt.date
b = b[(b.m >= 570) & (b.m < 955)]
rng = b.groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
rng = rng[rng.n >= 200]
med = (rng.h - rng.l).rolling(20).median().shift(1)
D = [(d, med.get(d, np.nan), z.m.to_numpy(), *(z[c].to_numpy(float) for c in ("open", "high", "low", "close"))) for d, z in b.groupby("day") if str(d) >= "2016"]
D = [x for x in D if x[1] == x[1] and x[2][0] == 570]


def trade(x, j, d):
    """enter at the open of bar j; returns stops after costs, before costs and the bar it ended on"""
    _, M, _, O, H, L, C = x
    e, S = O[j], .125 * M
    up, dn = (H[j:] - e, e - L[j:]) if d > 0 else (e - L[j:], H[j:] - e)
    a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (dn >= S, up >= 8 * S))
    r = -1. if a <= q and a < 10**6 else 8. if q < 10**6 else d * (C[-1] - e) / S
    return r - (1 + 7.5e-5 * e) / S, r, j + min(a, q, len(up) - 1)


def line(name, r):
    r = pd.DataFrame(r, columns=["day", "net", "raw"])
    y = pd.to_datetime(r.day).dt.year
    p = [r[(y >= a) & (y <= c)] for a, c in ((2016, 2026), (2016, 2023), (2024, 2026))]
    print(f"{name} | " + " | ".join(f"{len(g):5d} trades, win {np.mean(g.raw > 0):5.1%}, {g.net.mean():+.3f} a trade, {g.net.sum():+7.1f}" for g in p))


print("entry New York (Malaysia winter) | 2016-26 | 2016-23 | 2024-26")
for E in (571, 573, 575, 576, 577, 580, 585, 590, 600, 615, 630, 660, 720, 780, 840, 900):
    out = []
    for x in D:
        j = np.searchsorted(x[2], E)
        if j < len(x[2]) and x[6][j - 1] != x[3][0]:
            out.append((x[0], *trade(x, j, np.sign(x[6][j - 1] - x[3][0]))[:2]))
    line(f"{E // 60:02d}:{E % 60:02d} ({(E + 780) // 60 % 12 or 12}:{E % 60:02d}{'pm' if E + 780 < 1440 else 'am'})", out)
same, back, when = [], [], []
for x in D:
    j = np.searchsorted(x[2], 576)
    if x[6][j - 1] == x[3][0]:
        continue
    d = np.sign(x[6][j - 1] - x[3][0])
    _, r, i = trade(x, j, d)
    if r == 8. and i + 1 < len(x[2]) and x[2][i + 1] < 930:
        same.append((x[0], *trade(x, i + 1, d)[:2])); back.append((x[0], *trade(x, i + 1, -d)[:2])); when.append(x[2][i + 1])
print(f"\nafter the 09:36 trade hit its target before 15:30: {len(when)} days of {len(D)}, typical time {int(np.median(when)) // 60:02d}:{int(np.median(when)) % 60:02d}")
line("one more, same side", same)
line("one more, other side", back)
