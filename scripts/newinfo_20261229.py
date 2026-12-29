"""NEWINFO (docs/PREREG_NEWINFO_20261229.md): does information the trade never used tell good mornings from bad ones? uv run python -u -m scripts.newinfo_20261229 s1 | s2"""
import io
import json
import os
import pickle
import sys
from pathlib import Path

ARGS = sys.argv[1:]

import numpy as np
import pandas as pd

from ict import data as D
from scripts.cfdedge_20261226 import F, FRAC, go, tables
from scripts.fp10k_20261225 import _fomc

f = np.isfinite
ts = lambda x: x.mean() / x.std(ddof=1) * len(x) ** .5
welch = lambda x, y: (x.mean() - y.mean()) / (x.var(ddof=1) / len(x) + y.var(ddof=1) / len(y)) ** .5


def evening(days):
    """high and low from 18:00 last evening to 09:29 of each day, and the cash session's high and low (09:30-15:59)"""
    b = D.load("1m").drop_duplicates("ts").sort_values("ts")
    m, day = b.minutes_from_midnight.to_numpy(), pd.to_datetime(b.ny_date).to_numpy().astype("datetime64[D]")
    on = (m >= 1080) | (m < 570)                                                # evening bars belong to the next trading day in the list
    k = np.where(m >= 1080, np.searchsorted(days, day, side="right"), np.searchsorted(days, day, side="left"))
    g = b[on & (k < len(days))].groupby(k[on & (k < len(days))])
    cs = (m >= 570) & (m < 960)
    c = b[cs].groupby(np.searchsorted(days, day[cs]))
    r = lambda s: s.reindex(range(len(days))).to_numpy()
    return r(g.high.max()), r(g.low.min()), r(c.high.max()), r(c.low.min())


def cboe(days):
    """closing values of the day before"""
    d = json.load(open("data/public/batch9_cboe.json"))
    out = {}
    for n in ("VIX", "VIX3M", "VIX9D"):
        x = pd.read_csv(io.StringIO(d[n]))
        out[n] = pd.Series(x.CLOSE.to_numpy(float), pd.to_datetime(x.DATE).to_numpy().astype("datetime64[D]"))
    x = pd.read_csv("data/public/vxn_vxncls.csv")
    out["VXN"] = pd.Series(pd.to_numeric(x.VXNCLS, errors="coerce").to_numpy(float), pd.to_datetime(x.observation_date).to_numpy().astype("datetime64[D]")).dropna()
    def before(s):
        at = s.index.to_numpy().astype("datetime64[D]")
        k = np.searchsorted(at, days) - 1                                       # last close strictly before the day, at most 5 days old
        return np.where((k >= 0) & ((days - at[k]).astype(int) <= 5), s.to_numpy()[k], np.nan)
    return {n: before(s) for n, s in out.items()} | {"VIX2": before(pd.Series(out["VIX"].to_numpy()[:-1], out["VIX"].index[1:]))}      # VIX2: the close one day earlier


def cached(name, fn):
    """price tables kept outside the repo (licensed data)"""
    p = Path(os.environ.get("NICACHE", "/tmp")) / f"newinfo_{name}.pkl"
    if not p.exists():
        pickle.dump(fn(), open(p, "wb"))
    return pickle.load(open(p, "rb"))


def facts():
    days, a, _, _ = cached("tables", tables)
    o, h, l, c, _ = a
    n = len(days)
    sr = pd.Series
    past = lambda x: sr(x).shift(1).to_numpy()
    base = past(sr(np.nanmax(h, 1) - np.nanmin(l, 1)).rolling(20, min_periods=20).median())
    d = np.sign(c[:, 5] - o[:, 0])
    eff = np.abs(c[:, 5] - o[:, 0]) / (np.nanmax(h[:, :6], 1) - np.nanmin(l[:, :6], 1))
    ok = f(base + o[:, 6] + o[:, 0] + c[:, 5] + c[:, 385]) & (d != 0)
    V = cboe(days)
    last = past(sr(pd.DataFrame(c).ffill(axis=1).to_numpy()[:, 385]))
    med = lambda x: sr(x).shift(1).rolling(250, min_periods=120).median().to_numpy()
    up = lambda x: np.where(f(x + med(x)), x > med(x), np.nan)                   # nan = unknown
    o2 = V["VXN"] / 100 / 252 ** .5 * last / base
    nh, nl, ch, cl = cached("evening", lambda: evening(days))
    rng = sr(ch - cl)
    small = np.where(f(rng.shift(1).rolling(7).min()), past(rng) <= rng.shift(1).rolling(7).min().to_numpy() + 1e-9, np.nan)
    D_ = pd.DatetimeIndex(days)
    first = D_ - pd.to_timedelta(D_.day - 1, "D")
    third = first + pd.to_timedelta((4 - first.weekday) % 7 + 14, "D")           # third Friday of the month
    exp = (D_ <= third) & (D_ >= third - pd.Timedelta(4, "D"))
    fd = _fomc()
    fed = np.array([x.date() in fd for x in D_])
    jobs = (D_.weekday == 4) & (D_.day <= 7)
    beyond = lambda H, L: np.where(f(H + L), np.where(d > 0, c[:, 5] > H, c[:, 5] < L), np.nan)
    X = {"O1 VIX / VIX3M high": up(V["VIX"] / V["VIX3M"]), "O2 implied / real range high": up(o2), "O3 VIX9D / VIX high": up(V["VIX9D"] / V["VIX"]), "O4 VIX high": up(V["VIX"]),
         "O5 VIX change agrees": np.where(f(V["VIX"] + V["VIX2"]), (V["VIX"] - V["VIX2"]) * -d > 0, np.nan),
         "L1 beyond last night's range": beyond(nh, nl), "L2 beyond yesterday's range": beyond(past(ch), past(cl)), "L3 smallest range of 7 days": small,
         "C1 not expiry week": (~exp).astype(float), "C2 not a Fed day": (~fed).astype(float), "C3 jobs report": jobs.astype(float)}
    S = F * base
    net = lambda i, s: (go(a, i, 6, d[i], s)[0] - FRAC * o[i, 6]) / s
    b = np.full(n, np.nan)
    st = {p: np.full(n, np.nan) for p in (.5, 1.)}
    k2 = o2 / med(o2)
    for i in np.flatnonzero(ok):
        b[i] = net(i, S[i])
        for p in st:
            if f(k2[i]):
                st[p][i] = net(i, S[i] * k2[i] ** p)
    return days, b, eff, X, st


def main():
    days, b, eff, X, st = facts()
    yr = days.astype("datetime64[Y]").astype(int) + 1970
    P = {"2016-19": (yr >= 2016) & (yr <= 2019), "2020-23": (yr >= 2020) & (yr <= 2023)} if ARGS[0] == "s1" else {"2010-15": yr <= 2015, "2024-26": yr >= 2024}
    W = np.logical_or.reduce(list(P.values()))
    T_ = 2.0 if ARGS[0] == "s1" else 1.65
    q = f(b) & f(eff)
    cl = eff >= .5
    print(f"clean mornings {b[W & q & cl].mean():+.3f} ({(W & q & cl).sum()}), messy {b[W & q & ~cl].mean():+.3f} ({(W & q & ~cl).sum()})")
    out = []
    for n, x in X.items():
        g, z = q & (x == 1), q & (x == 0)
        i, j = b[W & g & cl], b[W & z & cl]
        h = [b[p & g & cl].mean() - b[p & z & cl].mean() for p in P.values()]
        t = welch(i, j)
        ok = t >= T_ and min(h) > 0
        print(f"(a) clean, {n:30s} good {i.mean():+.3f} ({len(i):4d}) bad {j.mean():+.3f} ({len(j):4d}) | gap {i.mean() - j.mean():+.3f} t {t:+.2f} | " + ", ".join(f"{k} {v:+.3f}" for k, v in zip(P, h)) + f" | {'PASS' if ok else 'out'}")
        i, j = b[W & g & ~cl], b[W & z & ~cl]
        h = [b[p & g & ~cl].mean() for p in P.values()]
        t = ts(i)
        ok = t >= T_ and min(h) > 0 and i.mean() >= .20
        out.append(f"(b) messy, {n:30s} good {i.mean():+.3f} ({len(i):4d}) bad {j.mean():+.3f} ({len(j):4d}) | own average t {t:+.2f} | " + ", ".join(f"{k} {v:+.3f}" for k, v in zip(P, h)) + f" | {'PASS' if ok else 'out'}")
    print("\n".join(out))
    for p, y in st.items():
        g = q & f(y)
        z = y - b
        h = [z[k & g].mean() for k in P.values()]
        t = ts(z[W & g])
        c = z[W & g & cl]
        print(f"stop by implied move, power {p:.1f}: own average {y[W & g].mean():+.3f} against {b[W & g].mean():+.3f} | difference t {t:+.2f} | " + ", ".join(f"{k} {v:+.3f}" for k, v in zip(P, h))
              + f" | clean mornings only {c.mean():+.3f} t {ts(c):+.2f} | {'PASS' if t >= T_ and min(h) > 0 else 'out'}")


if __name__ == "__main__":
    main()
