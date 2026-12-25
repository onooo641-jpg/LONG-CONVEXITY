"""CFDLUCK2 (docs/PREREG_CFDLUCK2_20261224.md): the four luck points, from raw 1-minute bars with new code.
uv run python -u -m scripts.cfdluck2_20261224   (needs data/cache/cfdluck_trades.pkl from cfdluck_20261224 for the tick rows)"""
import os
import itertools
import multiprocessing as mp
import pickle

import numpy as np
import pandas as pd

from ict import data as D

FRAC = 0.000075
T0, FS, KS = (575, 585, 600), (.05, .075, .10, .125, .15), (4, 6, 8, 10)
BOT = (575, .125, 8)


def tables(mk):
    """-> days, and open/high/low/close arrays [day, minute 09:30..15:55]; missing minutes are nan."""
    b = D.load("1m") if mk == "NQ" else D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
    b = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight <= 955)].drop_duplicates("ts")
    day = pd.to_datetime(b.ny_date)
    days, i = np.unique(day.to_numpy().astype("datetime64[D]"), return_inverse=True)
    a = np.full((4, len(days), 386), np.nan)
    a[:, i, b.minutes_from_midnight.to_numpy() - 570] = b[["open", "high", "low", "close"]].to_numpy(float).T
    return days, a


def trade(days, a, t0, f, k, side=1):
    """One trade a day -> (day, result / stop distance after costs)."""
    o, h, l, c = a
    e = t0 - 570 + (0 if os.environ.get("CFD_EARLY") else 1)       # signal = close of the t0 bar, entry = next open, as the bot (25 Dec; was one minute early)
    rng = pd.Series(np.nanmax(h, 1) - np.nanmin(l, 1)).rolling(20, min_periods=20).median().shift(1).to_numpy()
    out = []
    for i in range(len(days)):
        px, op, cl = o[i, e], o[i, 0], c[i, e - 1]
        if not np.isfinite(rng[i] + px + op + cl + c[i, 385]) or cl == op or rng[i] <= 0:
            continue
        d = np.sign(cl - op) * side
        S = f * rng[i]
        adv = (px - l[i, e:]) if d > 0 else (h[i, e:] - px)
        fav = (h[i, e:] - px) if d > 0 else (px - l[i, e:])
        s, t = np.flatnonzero(adv >= S), np.flatnonzero(fav >= k * S)
        s, t = (s[0] if len(s) else 999), (t[0] if len(t) else 999)
        if s <= t and s < 999:
            gap = (px - o[i, e + s]) * d
            r = -max(S, gap)
        elif t < 999:
            r = k * S
        else:
            r = (c[i, 385] - px) * d
        out.append((days[i], (r - FRAC * px) / S))
    return np.array([x[0] for x in out]), np.array([x[1] for x in out])


def boot(day, r, n=10000, seed=1):
    """Share of re-drawn histories (4-week blocks) with average <= 0, and the 5-95% range."""
    wk = (day.astype("datetime64[D]").astype(int) - 4) // 28
    u, i = np.unique(wk, return_inverse=True)
    s, m = np.bincount(i, r), np.bincount(i)
    g = np.random.default_rng(seed).integers(0, len(u), (n, len(u)))
    x = s[g].sum(1) / m[g].sum(1)
    return np.mean(x <= 0), np.percentile(x, 5), np.percentile(x, 95)


def line(n, day, r):
    t = r.mean() / r.std(ddof=1) * len(r) ** .5
    p, lo, hi = boot(day, r)
    print(f"  {n:34s} {len(r):5d} trades | average {r.mean():+.3f} | t {t:+.2f} | winners {np.mean(r > 0):.0%} | re-drawn histories <= 0: {p:.1%} | range {lo:+.2f} to {hi:+.2f}")
    return p


def cell(x):
    return x, trade(*NQ, *x)


def main():
    global NQ
    Y = lambda d, a, b: (d >= np.datetime64(a)) & (d < np.datetime64(b))
    NQ = tables("NQ")
    print("1. IS THE EDGE CERTAIN? result / stop distance after costs, new code")
    d, r = trade(*NQ, *BOT)
    for n, a, b in (("NQ 2016-23 (settings chosen here)", "2016-01-01", "2024-01-01"), ("NQ 2024 - 28 Oct 2026", "2024-01-01", "2026-10-29"), ("NQ 2010-15", "2010-01-01", "2016-01-01"), ("NQ 29 Oct - 1 Dec 2026", "2026-10-29", "2027-01-01")):
        m = Y(d, a, b)
        line(n, d[m], r[m])
    tk = pickle.load(open("data/cache/cfdluck_trades.pkl", "rb"))[0]
    td, tr = tk.day.to_numpy().astype("datetime64[D]"), ((tk.pts - FRAC * tk.px) / tk.S).to_numpy()
    m = td >= np.datetime64("2024-01-01")
    line("US100 ticks 2024-26 (audited list)", td[m], tr[m])
    print(f"     trades needed for t = 2 at that average: {(2 * tr[m].std(ddof=1) / tr[m].mean()) ** 2:,.0f} (about 250 a year)")
    k = np.isin(d, td[m])
    j = np.isin(td, d) & m
    print(f"     same days, new code on bars against the audited ticks: {np.mean(np.abs(r[k] - tr[j]) < .25):.0%} of trades within 0.25; averages {r[k].mean():+.3f} / {tr[j].mean():+.3f}")
    un = [(d[Y(d, "2010-01-01", "2016-01-01")], r[Y(d, "2010-01-01", "2016-01-01")])]
    for mk, a, b in (("ES", "2010-01-01", "2016-01-01"), ("YM", "2010-01-01", "2016-01-01"), ("RTY", "2017-01-01", "2026-10-29")):
        try:
            q, x = trade(*tables(mk), *BOT)
        except (FileNotFoundError, ValueError) as e:
            print(f"  {mk}: no data here ({type(e).__name__})")
            continue
        m = Y(q, a, b)
        line(f"{mk} {a[:4]}-{int(b[:4]) - (b[5:7] == '01')}", q[m], x[m])
        un.append((q[m], x[m]))
    line("all unused sets together", np.concatenate([u[0] for u in un]), np.concatenate([u[1] for u in un]))

    print("\n2. DO A FEW WINNERS CARRY IT?")
    od, oo = trade(*NQ, *BOT, side=-1)
    for n, q, x, a in (("2016-23", d, r, "2016-01-01"), ("2024-26 bars", d, r, "2024-01-01"), ("2024-26 ticks", td, tr, "2024-01-01")):
        m = Y(q, a, "2024-01-01" if a[:4] == "2016" else "2026-10-29")
        z, qq = np.sort(x[m])[::-1], q[m]
        left = z.sum() - np.cumsum(z)
        kz = int(np.argmax(left <= 0)) + 1
        mo = pd.Series(x[m]).groupby(qq.astype("datetime64[M]")).sum()
        qt = pd.Series(x[m]).groupby(pd.PeriodIndex(qq, freq="Q")).sum()
        print(f"  {n:14s}: {len(z)} trades, {np.mean(z > 7):.0%} hit the full target ({(z > 7).sum()}); {kz} best trades ({kz / len(z):.1%}) carry the whole profit; without 20 best {z[20:].mean():+.3f}; without 20 best and 20 worst {z[20:-20].mean():+.3f}; months above 0: {np.mean(mo > 0):.0%}, quarters {np.mean(qt > 0):.0%}")
    m, mo = Y(d, "2024-01-01", "2026-10-29"), Y(od, "2024-01-01", "2026-10-29")
    z = np.sort(np.concatenate([r[m], oo[mo]]))[::-1]
    print(f"  coin bot 2024-26 (both directions): without its best {20 / m.sum():.1%} of trades {z[int(len(z) * 20 / m.sum()):].mean():+.3f} (with them {z.mean():+.3f})")

    print("\n3. IS 2026 FLAT, AND IS THAT UNUSUAL?")
    for n, q, x in (("bars", d, r), ("ticks", td, tr)):
        m = Y(q, "2026-01-01", "2026-10-29")
        b = Y(q, "2016-01-01", "2026-01-01")
        N, a = m.sum(), x[m].mean()
        g = np.random.default_rng(1)
        s = np.array([x[b][g.integers(0, b.sum(), N)].mean() for _ in range(10000)])
        c = np.convolve(x[b], np.ones(N) / N, "valid")
        print(f"  {n}: {N} trades, average {a:+.3f}; 2016-25 average {x[b].mean():+.3f}; chance of a year this weak with that edge {np.mean(s <= a):.0%}; past stretches of {N} trades this weak or weaker: {np.mean(c <= a):.0%}")
        mm = pd.Series(x[m]).groupby(q[m].astype("datetime64[M]")).agg(["sum", "size"])
        print("     by month, total result in units of risk: " + "  ".join(f"{str(i)[:7][5:]} {v['sum']:+.1f}" for i, v in mm.iterrows()))
    m = Y(d, "2026-01-01", "2027-01-01")
    print(f"  bars including 29 Oct - 1 Dec: average {r[m].mean():+.3f}")

    print("\n4. DOES 2016-23 FLATTER? 60 settings on NQ")
    with mp.get_context("fork").Pool(4) as p:
        G = dict(p.map(cell, list(itertools.product(T0, FS, KS)), chunksize=4))
    w = {q: {x: v[1][Y(v[0], a, b)].mean() for x, v in G.items()} for q, a, b in (("2010-15", "2010-01-01", "2016-01-01"), ("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2026-10-29"))}
    for q, v in w.items():
        a = np.array(list(v.values()))
        print(f"  {q}: chosen {v[BOT]:+.3f} (rank {1 + (a > v[BOT]).sum()} of {len(a)}) | average of all settings {a.mean():+.3f} | best {a.max():+.3f} | settings above 0: {np.mean(a > 0):.0%}")
    for t0 in T0:
        print(f"     entry {t0 // 60:02d}:{t0 % 60:02d}: " + " / ".join(f"{q} {np.mean([v[x] for x in v if x[0] == t0]):+.3f}" for q, v in w.items()))
    wf, wd = [], []
    for y in range(2016, 2027):
        past = {x: v[1][Y(v[0], "2013-01-01", f"{y}-01-01")].mean() for x, v in G.items()}
        x = max(past, key=past.get)
        q, v = G[x]
        m = Y(q, f"{y}-01-01", min(f"{y + 1}-01-01", "2026-10-29"))
        wf.append(v[m]); wd.append(q[m])
        print(f"     {y}: best before it {x[0] // 60:02d}:{x[0] % 60:02d}, stop {x[1]}, target {x[2]}x -> {v[m].mean():+.3f}   (bot's fixed setting {r[Y(d, f'{y}-01-01', min(f'{y + 1}-01-01', '2026-10-29'))].mean():+.3f})")
    line("walk-forward 2016-26", np.concatenate(wd), np.concatenate(wf))
    m = Y(d, "2016-01-01", "2026-10-29")
    line("bot's fixed setting 2016-26", d[m], r[m])


if __name__ == "__main__":
    main()
