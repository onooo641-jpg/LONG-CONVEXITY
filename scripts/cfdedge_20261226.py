"""CFDEDGE stage 1 (docs/PREREG_CFDEDGE_20261226.md): uv run python -u -m scripts.cfdedge_20261226"""
import warnings

import numpy as np
import pandas as pd

from ict import data as D

warnings.filterwarnings("ignore")
FRAC, F, K = .000075, .125, 8


def tables(mk="NQ"):
    b = D.load("1m") if mk == "NQ" else D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
    b = b.drop_duplicates("ts").sort_values("ts")
    m, day = b.minutes_from_midnight.to_numpy(), pd.to_datetime(b.ny_date).to_numpy().astype("datetime64[D]")
    k = (m >= 570) & (m <= 955)
    days, i = np.unique(day[k], return_inverse=True)
    a = np.full((5, len(days), 386), np.nan)
    a[:, i, m[k] - 570] = b.loc[k, ["open", "high", "low", "close", "volume"]].to_numpy(float).T
    n = m < 570                                                                 # midnight to 09:29 of the same day
    g = b[n].groupby(day[n])
    night = (g.high.max() - g.low.min()).reindex(days).to_numpy()
    p = b[(m >= 510) & (m < 570)]
    pre = p.groupby(day[(m >= 510) & (m < 570)]).open.first().reindex(days).to_numpy()
    return days, a, night, pre


def go(a, i, e, d, S, k=K, leave=None):
    """result of one trade in points before costs, and the minute it ended; leave = minutes at whose open it closes at market"""
    o, h, l, c = a[:4]
    px = o[i, e]
    z = leave if leave is not None else 385
    hi, lo = h[i, e:z + (leave is None)], l[i, e:z + (leave is None)]
    adv, fav = (px - lo, hi - px) if d > 0 else (hi - px, px - lo)
    s, t = np.flatnonzero(adv >= S), np.flatnonzero(fav >= k * S)
    s, t = (s[0] if len(s) else 999), (t[0] if len(t) else 999)
    if s <= t and s < 999:
        return -max(S, (px - o[i, e + s]) * d), e + s
    if t < 999:
        return k * S, e + t
    return ((o[i, z] if leave is not None else c[i, 385]) - px) * d, z


def main():
    days, a, night, pre = tables()
    o, h, l, c, v = a
    n = len(days)
    sr = lambda x: pd.Series(x)
    R = sr(np.nanmax(h, 1) - np.nanmin(l, 1))
    past = lambda x: x.shift(1).to_numpy()
    base = past(R.rolling(20, min_periods=20).median())
    alt = {f"A median {w} days": past(R.rolling(w, min_periods=w).median()) for w in (5, 10, 40)}
    alt["A exponential 5"] = past(R.ewm(halflife=5, min_periods=20).mean())
    nm = past(sr(night).rolling(20, min_periods=15).median())
    alt["A last night's range"] = base * np.sqrt(night / nm)
    for x in alt:
        q = past(sr(base / alt[x]).rolling(250, min_periods=100).median()) if "night" not in x else sr(base / alt[x]).shift(1).rolling(250, min_periods=100).median().to_numpy()
        alt[x] = alt[x] * q
    d = np.sign(c[:, 5] - o[:, 0])
    ok = np.isfinite(base + o[:, 6] + o[:, 0] + c[:, 5] + c[:, 385]) & (d != 0)
    tp = (np.nan_to_num(h) + np.nan_to_num(l) + np.nan_to_num(c)) / 3
    vv = np.nan_to_num(v)
    vwap = np.cumsum(tp * vv, 1) / np.maximum(np.cumsum(vv, 1), 1)
    cl = pd.DataFrame(c).ffill(axis=1).to_numpy()
    sig = pd.DataFrame(np.abs(cl / o[:, [0]] - 1)).rolling(14, min_periods=14).mean().shift(1).to_numpy()
    pc = np.r_[np.nan, cl[:-1, 385]]
    up, dn = np.maximum(o[:, 0], pc)[:, None] * (1 + sig), np.minimum(o[:, 0], pc)[:, None] * (1 - sig)
    marks = range(30, 361, 30)                                                  # 10:00 ... 15:30: decided on the bar before, done at the open
    eff = np.abs(c[:, 5] - o[:, 0]) / (np.nanmax(h[:, :6], 1) - np.nanmin(l[:, :6], 1))
    T = {}                                                                      # name -> result in stops per day (nan = no trade)
    new = lambda: np.full(n, np.nan)
    net = lambda r, i, e, S: (r - FRAC * o[i, e]) / S
    b, end = new(), np.full(n, 999)
    B = {x: new() for x in ("B average price, target", "B average price, no target", "B with noise band, target", "B with noise band, no target")}
    A = {x: new() for x in alt}
    C = {x: new() for x in ("C1 noise entry, every day", "C2 noise entry, messy days", "C3 noise entry, after a stop")}
    for i in np.flatnonzero(ok):
        S = F * base[i]
        r, end[i] = go(a, i, 6, d[i], S)
        b[i] = net(r, i, 6, S)
        for x, y in alt.items():
            if np.isfinite(y[i]):
                A[x][i] = net(go(a, i, 6, d[i], F * y[i])[0], i, 6, F * y[i])
        for x in B:
            z = None
            for m in marks:
                lv = vwap[i, m - 1]
                if "noise" in x and np.isfinite(sig[i, m - 1]):
                    lv = max(lv, up[i, m - 1]) if d[i] > 0 else min(lv, dn[i, m - 1])
                if (cl[i, m - 1] - lv) * d[i] < 0 and np.isfinite(o[i, m]):
                    z = m
                    break
            B[x][i] = net(go(a, i, 6, d[i], S, 8 if ", target" in x else 1e9, z)[0], i, 6, S)
        if np.isfinite(sig[i, 60] + pc[i]):
            for x, first in (("C1 noise entry, every day", 0), ("C2 noise entry, messy days", 0 if eff[i] < .5 else 999), ("C3 noise entry, after a stop", end[i] + 1 if r < 0 and end[i] < 385 else 999)):
                for m in marks:
                    if m < first or not np.isfinite(o[i, m]):
                        continue
                    s = 1 if cl[i, m - 1] > up[i, m - 1] else -1 if cl[i, m - 1] < dn[i, m - 1] else 0
                    if s:
                        C[x][i] = net(go(a, i, m, s, S)[0], i, m, S)
                        break
    yr = days.astype("datetime64[Y]").astype(int) + 1970
    W = (yr >= 2016) & (yr <= 2023)
    H = (W & (yr < 2020), W & (yr >= 2020))
    ts = lambda x: x.mean() / x.std(ddof=1) * len(x) ** .5
    f = np.isfinite
    x = b[W & f(b)]
    print(f"the bot 2016-23: {len(x)} trades, average {x.mean():+.3f} stops, t {ts(x):.2f}")
    say = lambda nm, mean, t, h, extra="": print(f"{nm:32s} {mean:+.3f} | t {t:+.2f} | 2016-19 {h[0]:+.3f}, 2020-23 {h[1]:+.3f}{extra} | {'STAGE 2' if t >= 2.5 and min(h) > 0 else 'out'}")
    print("average minus the bot's on the same days")
    for nm, y in {**A, **B}.items():
        q = f(y) & f(b)
        z = y - b
        say(nm, z[W & q].mean(), ts(z[W & q]), [z[k & q].mean() for k in H], f" | own average {y[W & q].mean():+.3f}")
    y = C["C1 noise entry, every day"]
    q = f(b)
    z = np.nan_to_num(y) - b
    say("C1 noise entry, every day", z[W & q].mean(), ts(z[W & q]), [z[k & q].mean() for k in H], f" | own average {y[W & f(y)].mean():+.3f} on {(W & f(y)).sum()} trades")
    print("extra trades, own average")
    for nm in list(C)[1:]:
        y = C[nm]
        say(nm, y[W & f(y)].mean(), ts(y[W & f(y)]), [y[k & f(y)].mean() for k in H], f" | {(W & f(y)).sum()} trades")
    # D
    other = {}
    for mk in ("ES", "YM"):
        dd, x, _, _ = tables(mk)
        other[mk] = pd.Series(np.sign(x[3][:, 5] - x[0][:, 0]), dd).reindex(days).to_numpy() * d
    trend = past(sr(np.abs(cl[:, 385] - o[:, 0]) / R.to_numpy()))
    vo = np.nansum(v[:, :6], 1)
    wd = (days.astype(int) + 3) % 7
    X = np.c_[eff, np.abs(c[:, 5] - o[:, 0]) / base, (o[:, 0] - pc) * d / base, (o[:, 0] - pre) * d / base, np.abs(o[:, 0] - pc) / base, past(R.rolling(5).median()) / base, trend,
              other["ES"], other["YM"], np.log(vo / past(sr(vo).rolling(20).median())), wd == 0, wd == 4]
    y = np.clip(b, -1.2, 8)
    g = f(b) & f(X).all(1)
    pred, cut = new(), {.2: new(), .33: new()}
    for Y in range(2016, 2024):
        tr, te = g & (yr >= 2011) & (yr < Y), g & (yr == Y)
        mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-9
        Z = (X[tr] - mu) / sd
        w = np.linalg.solve(Z.T @ Z + tr.sum() / 10 * np.eye(12), Z.T @ (y[tr] - y[tr].mean()))
        pred[te] = (X[te] - mu) / sd @ w
        for z in cut:
            cut[z][te] = np.quantile(Z @ w, z)
    print("D taken minus skipped")
    for z in cut:
        t1 = lambda k: (b[k & (pred >= cut[z])], b[k & (pred < cut[z])])
        u, s = t1(W & f(pred))
        t = (u.mean() - s.mean()) / np.hypot(u.std() / len(u) ** .5, s.std() / len(s) ** .5)
        say(f"D model, skip lowest {z:.0%}", u.mean() - s.mean(), t, [t1(k & f(pred))[0].mean() - t1(k & f(pred))[1].mean() for k in H], f" | taken {u.mean():+.3f} ({len(u)}), skipped {s.mean():+.3f} ({len(s)})")


if __name__ == "__main__":
    main()
