"""FREECUP (docs/PREREG_FREECUP_20261229.md): the bot's trade placed by hand in Audacity's free monthly competition.
uv run python -u -W ignore -m scripts.freecup_20261229 value | s1 | s2"""
import os
import pickle
import sys
from pathlib import Path

ARGS = sys.argv[1:]

import numpy as np
import pandas as pd

S_ = Path(os.environ.get("NICACHE", "/tmp"))
NOW, CAP = 27_700., 50.                                                     # index level the lot limit and point costs are read at; 5 lots x $10
FINAL = {"Sep": (138.2, 66.5, 40.0, 37.3, 32.2, 26.5, 24.8, 22.9, 16.9, 13.1), "Oct": (71.2, 63.4, 52.7, 47.6, 46.0, 44.3, 41.8, 38.6, 28.1, 24.6), "Nov": (155.5, 98.3, 81.8, 65.3, 49.5, 36.8, 32.7, 31.6, 31.2, 25.9)}
DEC = {"Dec live": (237.5, 221.2, 99.1, 96.6, 88.3, 80.5, 75.1, 57.2, 50.8, 50.1)}
SIZE = (200, 100, 50, 25, 10, 5, 5, 5, 5, 5)                                 # $K of the prize account, places 1 to 10
POOL = {"2016-23": ("2016", "2024"), "2024-26": ("2024", "2027"), "2010-15": ("2010", "2016")}
KS, RS = (4, 6, 8, 12), (.024, .035, .045)


def rows(late=1):
    """per trading day: S, entry, clean, and for every target the result in points before costs, worst open loss, nights held; the trade is held until 09:25 of the next trading day"""
    from ict import data as D
    b = D.load("1m").drop_duplicates("ts").sort_values("ts")
    m, day = b.minutes_from_midnight.to_numpy(), pd.to_datetime(b.ny_date).to_numpy().astype("datetime64[D]")
    P = b[["open", "high", "low", "close"]].to_numpy(float)
    key = day.astype(int) * 1440 + m
    cs = (m >= 570) & (m <= 955)
    g = pd.DataFrame({"d": day[cs], "h": P[cs, 1], "l": P[cs, 2]}).groupby("d")
    rg = (g.h.max() - g.l.min())
    base = rg.rolling(20, min_periods=20).median().shift(1)
    days = rg.index.to_numpy().astype("datetime64[D]")
    out = []
    for i, d0 in enumerate(days[:-1]):
        S = .125 * base.iloc[i]
        t = int(d0.astype(int)) * 1440
        a, z = np.searchsorted(key, (t + 570, t + 575))
        e = np.searchsorted(key, t + 576 + late - 1)                       # L = 1: the bot's own minute (09:36)
        if not S > 0 or z - a < 5 or e >= len(key) or key[e] != t + 576 + late - 1 or key[a] != t + 570:
            continue
        s = np.searchsorted(key, t + 575)
        c = P[s, 3] if key[s] == t + 575 else P[s - 1, 3]                   # the bot's signal: close of the 09:35 minute
        d = np.sign(c - P[a, 0])
        if not d:
            continue
        x = P[a:s + 1]
        eff = abs(c - P[a, 0]) / (x[:, 1].max() - x[:, 2].min())
        nx = days[i + 1]
        j = np.searchsorted(key, int(nx.astype(int)) * 1440 + 565)          # 09:25 New York of the next trading day
        px = P[e, 0]
        o, h, l, _ = P[e:j].T
        if not len(o):
            continue
        adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
        q = np.flatnonzero(adv >= S)
        q = q[0] if len(q) else 10 ** 9
        r = []
        for k in KS:
            f = np.flatnonzero(fav >= k * S)
            f = f[0] if len(f) else 10 ** 9
            if q <= f and q < 10 ** 9:
                r += [-max(S, (px - o[q]) * d), q]
            elif f < 10 ** 9:
                r += [k * S, f]
            else:
                r += [((P[j, 0] if j < len(P) else P[j - 1, 3]) - px) * d, len(o) - 1]
        n = lambda at: 0 if key[e + at] < t + 1020 else max(1, int((day[e + at] - d0).astype(int)) + (m[e + at] >= 1020))      # nights paid: every 17:00 New York passed
        out.append((d0, S, px, eff, *[v for k in range(len(KS)) for v in (r[2 * k], n(int(r[2 * k + 1])))]))
    return pd.DataFrame(out, columns=["day", "S", "px", "eff", *[f"{a}{k}" for k in KS for a in ("r", "n")]])


def cached(late):
    p = S_ / f"freecup_rows{late}.pkl"
    if not p.exists():
        rows(late).to_pickle(p)
    return pd.read_pickle(p)


def net(t, k, w=1.):
    """result after costs as a share of the entry price; winners x w"""
    r, z = t[f"r{k}"].to_numpy() / t.px.to_numpy(), t.S.to_numpy() / t.px.to_numpy()
    stop = r <= -z * .999
    r = np.where(r > 0, r * w, r)
    return r - 3.2 / NOW - stop * 1.25 / NOW - .0002 * t[f"n{k}"].to_numpy()


def edge(t, k):
    """factor on winners that leaves 57% of the average result before costs of this exit"""
    r = (t[f"r{k}"] / t.S).to_numpy()
    m = r.mean()
    return 1. if m <= 0 else (.57 * r.sum() - r[r <= 0].sum()) / r[r > 0].sum()


def play(t, k, R, clean, w):
    """every run of 21 trading days: net profit in % of the start, nan = out (limit, days, best-day rule)"""
    x, z, ok = net(t, k, w), t.S.to_numpy() / t.px.to_numpy() + 4.45 / NOW, (t.eff.to_numpy() >= .5) | (not clean)
    out = np.full(len(t) - 20, np.nan)
    for i in range(len(out)):
        bal, best, n = 0., 0., 0
        for j in range(i, i + 21):
            if not ok[j]:
                continue
            q = min(CAP * NOW / 1e5, R / z[j], max(0., .0995 + bal) / z[j])  # position as a multiple of the start balance
            if q * z[j] < .001:
                break
            v = q * x[j]
            bal, best, n = bal + v, max(best, v), n + 1
            if bal <= -.10:
                break
        if n >= 5 and bal > 0 and best <= .5 * bal + 1e-9:
            out[i] = 100 * bal
    return out


def worth(x, tab, val, top=200):
    """average prize value, chance of places 1-10, 1-5 and 1-3 over the finished months"""
    v, p = [], []
    for f in tab.values():
        place = np.array([sum(y > a for y in f) if a == a else 99 for a in x])
        v.append(np.mean([val(min(SIZE[c], top)) if c < 10 else 0. for c in place]))
        p.append([np.mean(place < c) for c in (10, 5, 3, 1)])
    return np.mean(v), np.mean(p, 0)


def value():
    """what one $10K Audacity 2-Step account pays until it is lost, today's settings, no re-buying"""
    import scripts.firms10k_20261229 as K
    V = K.setup()
    F, a, kw, plan = V[K.AUD]
    for q in K.N.POOLS:
        o = []
        for s in (2331, 2332):
            for p in K.N.paths(q, s):
                ev = K.R.run_s(p, F, a, "66", G=plan, **kw)[0]
                buy = [t for t, v in ev if v < 0]
                end = buy[1] if len(buy) > 1 else 10 ** 12
                pay = [v for t, v in ev if v > 0 and t <= end + 12 * 1440]   # payouts already asked for still arrive
                o.append((sum(pay), len(pay) > 0))
        o = np.array(o)
        print(f"VALUE|{q}|one $10K account pays {o[:, 0].mean():,.0f} on average, any payout {o[:, 1].mean():.1%}", flush=True)


def show(t, tab, r, val, late=""):
    k, R, c = r
    x = play(t, k, R, c, edge(t, k))
    v, p = worth(x, tab, val)
    ok = x[x == x]
    return v, p, (f"target {k:2d} stops, risk {R:.1%}, {'clean' if c else 'every'} morning{late} | worth ${v:5,.0f} a month | place 1-10 {p[0]:5.1%}, 1-5 {p[1]:5.1%}, 1-3 {p[2]:5.1%}, first {p[3]:5.1%} | "
                  f"keeps all rules with a profit {len(ok) / len(x):.0%}, +25% or more {np.mean(np.nan_to_num(x) >= 25):.1%}, +50% {np.mean(np.nan_to_num(x) >= 50):.1%}")


if __name__ == "__main__":
    if ARGS[0] == "value":
        value()
        sys.exit()
    T = {n: cached(n) for n in (1, 2)}
    pool = lambda late, q: T[late][(T[late].day.astype(str) >= POOL[q][0]) & (T[late].day.astype(str) < POOL[q][1])].reset_index(drop=True)
    unit = float(ARGS[1])                                                   # $ one $10K account pays (from `value`)
    val = lambda z: unit * z / 10
    if ARGS[0] == "s1":
        t = pool(1, "2016-23")
        print(f"2016-23: {len(t)} mornings | average result in stops before costs: " + ", ".join(f"target {k}: {(t[f'r{k}'] / t.S).mean():+.3f} (nights {t[f'n{k}'].mean():.2f})" for k in KS))
        a = sorted(((*show(t, FINAL, (k, R, c), val), (k, R, c)) for k in KS for R in RS for c in (0, 1)), key=lambda v: -v[0])
        for v in a:
            print(v[2])
        ok = a[0][0] >= 100 and a[0][1][0] >= .05
        print(f"STAGE1|{'goes on' if ok else 'KILLED'}|{a[0][3]}")
        pickle.dump(a[0][3], open(S_ / "freecup_pick.pkl", "wb"))
    if ARGS[0] == "s2":
        r = pickle.load(open(S_ / "freecup_pick.pkl", "rb"))
        w = {}
        for q in ("2024-26", "2010-15", "2016-23"):
            t = pool(1, q)
            v, p, line = show(t, FINAL, r, val)
            w[q] = (v, p[0])
            print(f"{q} | {line}")
            print(f"        December's live scores | {show(t, DEC, r, val)[2]}")
            print(f"        two minutes late       | {show(pool(2, q), FINAL, r, val)[2]}")
            x = play(t, *r, edge(t, r[0]))
            print(f"        prizes above $50K counted as $50K: ${worth(x, FINAL, val, 50)[0]:,.0f} a month")
        ok = w["2024-26"][0] >= 100 and w["2024-26"][1] >= .10 and w["2010-15"][0] >= 50
        print(f"STAGE2|{'PASS: offer' if ok else 'FAIL'}|{r}")
