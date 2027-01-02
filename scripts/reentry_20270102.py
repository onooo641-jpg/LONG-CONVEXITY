"""REENTRY stage 0 (docs/PREREG_REENTRY_20270102.md): the same trade once more after a stop, when a bar closes back beyond the first entry."""
import sys

import numpy as np
import pandas as pd

import scripts.cfdluck2_20261224 as L

LAST = 385


def leg(o, h, l, c, j, d, S, slip):
    """entry at the open of minute j -> points before costs, exit minute, stopped"""
    px = o[j]
    adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
    a, t = np.flatnonzero(np.nan_to_num(adv[j:], nan=0.) >= S), np.flatnonzero(np.nan_to_num(fav[j:], nan=0.) >= 8 * S)
    a, t = (j + a[0] if len(a) else 999), (j + t[0] if len(t) else 999)
    if a <= t and a < 999:
        return -max(S + slip, (px - o[a]) * d), a, True
    if t < 999:
        return 8 * S, t, False
    return (c[int(np.flatnonzero(np.isfinite(c))[-1])] - px) * d, LAST, False


def trades():
    days, B = L.tables("NQ")
    M = pd.Series(np.nanmax(B[1], 1) - np.nanmin(B[2], 1)).rolling(20, min_periods=20).median().shift(1).to_numpy()
    out = []
    for i, day in enumerate(days):
        o, h, l, c = B[:, i]
        if not np.isfinite(M[i] + o[0] + o[6] + c[5]) or M[i] <= 0:
            continue
        m, r = c[5] - o[0], np.nanmax(h[:6]) - np.nanmin(l[:6])
        if not m or r <= 0 or abs(m) / r < .5:
            continue
        d, S, slip, cost = np.sign(m), .125 * M[i], .00003 * o[6], 1 + .000075 * o[6]  # slip of a stop about 0.6 point at 20,000
        p1, e, hit = leg(o, h, l, c, 6, d, S, slip)
        row = [day, (p1 - cost) / S, hit, np.nan, np.nan]
        if hit:
            back = np.flatnonzero((c[e + 1:271] - o[6]) * d > 0)          # bar 270 = 14:00
            if len(back):
                j = e + 1 + back[0] + 1
                while j < LAST and not np.isfinite(o[j]):
                    j += 1
                p2, _, _ = leg(o, h, l, c, j, d, S, slip)
                row[3:] = (p2 - cost) / S, j
        out.append(row)
    return pd.DataFrame(out, columns=["day", "first", "stopped", "second", "minute"])


def show(t, name):
    s = t.second.dropna()
    q = lambda x: f"{x.mean():+.3f} stops (t {x.mean() / (x.std() / len(x) ** .5):+.1f}, wins {(x > 0).mean():.0%}, {len(x)} trades)"
    print(f"{name:10s} first trade {q(t['first'])} | stopped {t.stopped.mean():.0%}, of these the price comes back {t.second.notna().sum() / t.stopped.sum():.0%}, middle minute {np.nanmedian(t.minute):.0f} after 9:30 | second trade {q(s)}")


if __name__ == "__main__":
    t = trades()
    y = pd.to_datetime(t.day).dt.year
    for a, b in ((2010, 2023), (2010, 2015), (2016, 2023)):
        show(t[(y >= a) & (y <= b)], f"{a}-{b}")
    x = t[(y <= 2023)].second.dropna()
    ok = x.mean() >= .20 and x.mean() / (x.std() / len(x) ** .5) >= 2 and all(t[(y >= a) & (y <= b)].second.mean() > 0 for a, b in ((2010, 2015), (2016, 2023)))
    print("stage 0:", "GOES ON" if ok else "KILL")
    if ok or "all" in sys.argv:
        show(t[y >= 2024], "2024-2026")
