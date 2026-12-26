"""CFDPAPER (docs/PREREG_CFDPAPER_20261226.md): uv run python -m scripts.cfdpaper_20261226"""
import numpy as np
import pandas as pd

from scripts.cfdluck2_20261224 import tables

FRAC = 0.000075


def run(days, a, paper, side=1):
    """-> table day, r (gross, in stops), S (stop in points), px, clean."""
    o, h, l, c = a
    rng = pd.Series(np.nanmax(h, 1) - np.nanmin(l, 1)).rolling(20, min_periods=20).median().shift(1).to_numpy()
    e, k, out = (5, 10, []) if paper else (6, 8, [])
    for i in range(len(days)):
        px, op, cl = o[i, e], o[i, 0], c[i, e - 1]
        hi, lo = np.nanmax(h[i, :e]) if np.isfinite(h[i, :e]).any() else np.nan, np.nanmin(l[i, :e]) if np.isfinite(l[i, :e]).any() else np.nan
        if not np.isfinite(px + op + cl + c[i, 385]) or cl == op or (not paper and not rng[i] > 0):
            continue
        d0 = np.sign(cl - op)
        S = (px - lo if d0 > 0 else hi - px) if paper else .125 * rng[i]
        if S <= 0:
            continue
        d = d0 * side
        adv, fav = (px - l[i, e:], h[i, e:] - px) if d > 0 else (h[i, e:] - px, px - l[i, e:])
        s, t = np.flatnonzero(adv >= S), np.flatnonzero(fav >= k * S)
        s, t = s[0] if len(s) else 999, t[0] if len(t) else 999
        r = -max(S, (px - o[i, e + s]) * d) if s <= t and s < 999 else k * S if t < 999 else (c[i, 385] - px) * d
        out.append((days[i], r / S, S, px, abs(cl - op) >= .5 * (hi - lo)))
    return pd.DataFrame(out, columns=["day", "r", "S", "px", "clean"])


def line(n, x):
    x = np.asarray(x)
    print(f"  {n:46s} {len(x):5d} trades | average {x.mean():+.3f} | t {x.mean() / x.std(ddof=1) * len(x) ** .5:+.1f} | winners {np.mean(x > 0):.0%}")


if __name__ == "__main__":
    days, a = tables("NQ")
    Y = lambda t, p, q: t[(t.day >= np.datetime64(p)) & (t.day < np.datetime64(q))]
    p, q = Y(run(days, a, True), "2015-01-01", "2026-07-01"), Y(run(days, a, True, -1), "2015-01-01", "2026-07-01")
    print("PAPER'S RULE on our NQ, 2015 - June 2026 (outside test: gross +0.131, net +0.002, random direction beaten by 0.124)")
    line("gross", p.r)
    k = p.S >= 5
    line("net, 2.5 points a trade", (p.r - 2.5 / p.S)[k])
    line("net, our cost 0.0075% of price", p.r - FRAC * p.px / p.S)
    print(f"  stop, median points {p.S.median():.0f}; better than random direction by {((p.r - q.r.to_numpy()) / 2)[k].mean():+.3f}")
    b = Y(run(days, a, False), "2015-01-01", "2026-10-29")
    print(f"OUR BOT on the same data, 2015 - 28 Oct 2026; stop, median points {b.S.median():.0f}, in 2026 {Y(b, '2026-01-01', '2027-01-01').S.median():.0f}")
    for nm, t in (("all mornings", b), ("clean mornings", b[b.clean]), ("messy mornings", b[~b.clean])):
        print(nm)
        for x, y in ((2015, 2026), (2015, 2017), (2018, 2020), (2021, 2023), (2024, 2026)):
            u = Y(t, f"{x}-01-01", f"{y + 1}-01-01")
            line(f"{x}-{y}, our cost", u.r - FRAC * u.px / u.S)
            line(f"{x}-{y}, 2.5 points a trade", u.r - 2.5 / u.S)
