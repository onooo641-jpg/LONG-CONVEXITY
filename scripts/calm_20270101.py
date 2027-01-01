"""CALM (docs/PREREG_CALM_20270101.md): bars MARKET | a1 | b1 | idle MARKET | pair MARKET MARKET"""
import sys

import numpy as np
import pandas as pd

from ict import data as D

CACHE = "/tmp/claude-0/s/310140017339/scratchpad"
END, R0, R1, FLAT = 1380, 930, 1320, 1315                                     # minutes after 18:00: 17:00, 09:30, 16:00, 15:55
IN, OUT = 6, {"09:25": 925, "15:55": FLAT}


def bars(mk):
    """-> sessions 18:00-17:00 as [open/high/low/close, day, minute]"""
    d = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet") if mk == "NQ" else D.load_raw(f"{mk}_v_0_1m_*.parquet")
    t = pd.to_datetime(d.ts, utc=True).dt.tz_convert("America/New_York") + pd.Timedelta(hours=6)
    m, day = (t.dt.hour * 60 + t.dt.minute).to_numpy(), t.dt.tz_localize(None).dt.normalize().to_numpy()
    k = m < END
    days, i = np.unique(day[k], return_inverse=True)
    a = np.full((4, len(days), END), np.nan, np.float32)
    for j, c in enumerate(("open", "high", "low", "close")):
        a[j, i, m[k]] = d[c].to_numpy()[k]
    ok = np.isfinite(a[3][:, R0:R1]).sum(1) > 150                              # half days stay in
    np.savez(f"{CACHE}/calm_{mk}.npz", days=days[ok], a=a[:, ok])
    print(mk, ok.sum(), "sessions", str(days[ok][0])[:10], str(days[ok][-1])[:10])


def night(mk):
    """one row per evening: signal from the session before, results in % of price and in stops, before costs"""
    z = np.load(f"{CACHE}/calm_{mk}.npz")
    days, (o, h, l, c) = pd.DatetimeIndex(z["days"]), z["a"].astype(float)
    H, L = np.nanmax(h[:, R0:R1], 1), np.nanmin(l[:, R0:R1], 1)
    F = pd.DataFrame(c[:, R0:R1]).ffill(axis=1).to_numpy()[:, -1]
    ibs, down = (F - L) / (H - L), np.r_[np.nan, F[1:] / F[:-1] - 1]
    M = pd.Series(np.nanmax(h[:, R0:FLAT], 1) - np.nanmin(l[:, R0:FLAT], 1)).rolling(20).median().shift(1).to_numpy()
    rows = []
    for i in range(1, len(days)):
        px = o[i, IN]
        if (days[i] - days[i - 1]).days > 5 or not np.isfinite(px + M[i] + ibs[i - 1]):
            continue
        r = {"day": days[i], "ibs": ibs[i - 1], "ret": down[i - 1], "M": M[i], "px": px}
        for x, e in OUT.items():
            q = o[i, e] if np.isfinite(o[i, e]) else c[i, :e][np.isfinite(c[i, :e])][-1]
            for s in (.5, 1.):
                lev = px - s * M[i]
                b = np.flatnonzero(l[i, IN:e] <= lev)
                r[x, s] = ((min(lev, o[i, IN + b[0]]) if len(b) else q) - px) / px
        rows.append(r)
    return pd.DataFrame(rows)


def t(x):
    return x.mean() / x.std(ddof=1) * len(x) ** .5 if len(x) > 2 else np.nan


def a1():
    T = {m: night(m) for m in ("NQ", "ES", "YM", "RTY")}
    n, C = T["NQ"], 2.5e-4
    yr = n.day.dt.year
    A, B = yr <= 2019, yr >= 2020
    lab = lambda x: f"{1e4 * x.mean():+6.1f} bp a night, t {t(x):+.2f}, {np.mean(x > 0):.0%} win, n {len(x)}"
    for thr, x, s in ((.2, "09:25", .5), (.1, "09:25", .5), (.2, "15:55", .5), (.1, "15:55", .5), (.2, "09:25", 1.), (.2, "15:55", 1.)):
        v, w = n[x, s] - C, n.ibs < thr
        print(f"{'PRIMARY ' if (thr, x, s) == (.2, '09:25', .5) else ''}IBS < {thr}, out {x}, stop {s} M: 2010-19 {lab(v[w & A])} | 2020-26 {lab(v[w & B])} | all {lab(v[w])}; other nights {lab(v[~w])}")
    v, w = n["09:25", .5] - C, n.ibs < .2
    a, b = v[w], v[~w]
    diff = (a.mean() - b.mean()) / (a.var() / len(a) + b.var() / len(b)) ** .5
    other = {m: (T[m]["09:25", .5] - C)[T[m].ibs < .2] for m in ("ES", "YM", "RTY")}
    for m, y in other.items():
        print(f"{m}: {lab(y)}")
    print("by year, primary, sum in % of price:", ", ".join(f"{y} {100 * g.sum():+.1f} ({len(g)})" for y, g in a.groupby(yr[w])))
    print(f"harsh cost: {lab(a - C)}; weak nights against the others t {diff:+.2f}; best five nights {a.nlargest(5).sum() / a.sum():.0%} of the total")
    ok = {"2010-19 t 1.65": t(v[w & A]) >= 1.65, "2020-26 above 0": v[w & B].mean() > 0, "all t 2.5": t(a) >= 2.5, "beats other nights": diff >= 1.65, "two other indices": sum(y.mean() > 0 for y in other.values()) >= 2, "harsh cost": (a - C).mean() > 0}
    print("STAGE 1 A:", "GOES ON" if all(ok.values()) else "KILLED by " + ", ".join(k for k, g in ok.items() if not g))


def b1():
    d = pd.read_parquet("data/cache/PAXGUSDT_5m.parquet")
    print("columns", list(d.columns)[:8], "rows", len(d))
    k = next(c for c in ("ts", "time", "open_time", "t") if c in d.columns)
    s = pd.to_datetime(d[k], unit=None if "datetime" in str(d[k].dtype) else "ms", utc=True).dt.tz_convert("America/New_York")
    p = pd.DataFrame({x: d[x].to_numpy(float) for x in ("open", "low", "close")}, index=s).sort_index()
    hm = p.index.hour * 60 + p.index.minute
    px = {m: p.open[hm == m] for m in (1085, 565, 570, 1020)}                   # 18:05, 09:25, 09:30, 17:00
    for q in px.values():
        q.index = q.index.date
    rows = []
    for day, a in px[1085].items():
        if day.weekday() in (4, 5):                                             # no Friday or Saturday evening
            continue
        nx = day + pd.Timedelta(days=1)
        if nx not in px[565].index or nx not in px[1020].index:
            continue
        lo = p.low[pd.Timestamp(day, tz="America/New_York") + pd.Timedelta(minutes=1085):pd.Timestamp(nx, tz="America/New_York") + pd.Timedelta(minutes=560)]
        g = px[565][nx] / a - 1
        rows.append((nx, -.01 if lo.min() <= .99 * a else g, px[1020][nx] / px[570][nx] - 1))
    r = pd.DataFrame(rows, columns=["day", "night", "ny"])
    y = pd.to_datetime(r.day).dt.year
    lab = lambda x: f"{1e4 * x.mean():+5.1f} bp, t {t(x):+.2f}, {np.mean(x > 0):.0%} win, n {len(x)}"
    v = r.night - 1.5e-4
    print("night net:", "2020-23", lab(v[y <= 2023]), "| 2024-26", lab(v[y >= 2024]), "| all", lab(v), "| harsh", lab(v - 1.5e-4))
    print("New York hours before costs:", "2020-23", lab(r.ny[y <= 2023]), "| 2024-26", lab(r.ny[y >= 2024]), "| all", lab(r.ny))
    print("by year, net %:", ", ".join(f"{k} {100 * g.sum():+.1f}" for k, g in v.groupby(y)))
    ok = {"2020-23 above 0": v[y <= 2023].mean() > 0, "2024-26 above 0": v[y >= 2024].mean() > 0, "all t 1.65": t(v) >= 1.65, "night beats New York": r.night.mean() > r.ny.mean()}
    print("STAGE 1 B:", "GOES ON (needs real gold bars)" if all(ok.values()) else "KILLED by " + ", ".join(k for k, g in ok.items() if not g))


def messy():
    """days on which the Nasdaq's opening move was under half of its range at 09:36"""
    z = np.load(f"{CACHE}/calm_NQ.npz")
    o, h, l, c = z["a"][:, :, R0:R0 + 6].astype(float)
    k = np.abs(c[:, 5] - o[:, 0]) / (np.nanmax(h, 1) - np.nanmin(l, 1))
    return set(z["days"][k < .5])


def idle(mk):
    z, MESSY = np.load(f"{CACHE}/calm_{mk}.npz"), messy()
    days, (o, h, l, c) = z["days"], z["a"].astype(float)
    F = pd.DataFrame(c).ffill(axis=1).to_numpy()
    H, L = np.nanmax(h[:, R0:R1], 1), np.nanmin(l[:, R0:R1], 1)
    M = pd.Series(np.nanmax(h[:, R0:FLAT], 1) - np.nanmin(l[:, R0:FLAT], 1)).rolling(20).median().shift(1).to_numpy()
    lag = lambda x: np.r_[np.nan, x[:-1]]
    op, first, last = o[:, R0], np.array([r[np.isfinite(r)][0] for r in o]), F[:, R1 - 1]
    ibs = lag((last - L) / (H - L))
    fixed = {"09:30-09:36": F[:, R0 + 5] - op, "gap": op - lag(last), "08:30-09:30": op - F[:, R0 - 61], "night": op - first, "yesterday": lag(last - op),
             "close at the edge": np.where(ibs >= .8, -1., np.where(ibs <= .2, 1., 0.)), "always": np.ones(len(op))}
    yr = pd.DatetimeIndex(days).year.to_numpy()
    use = np.isin(days, np.array(sorted(MESSY))) & np.isfinite(M)
    A, B, B1, B2 = use & (yr <= 2019), use & (yr >= 2020), use & (yr >= 2020) & (yr <= 2023), use & (yr >= 2024)
    rows = []
    for name, e in (("09:36", 936), ("10:00", 960), ("10:30", 990), ("11:00", 1020), ("12:00", 1080), ("13:30", 1170), ("15:00", 1260)):
        sig = {**fixed, "since 09:30": F[:, e - 1] - op, "last 30 min": F[:, e - 1] - F[:, e - 31]}
        px = o[:, e]
        for out, x in (("12:00", 1080), ("15:55", FLAT)):
            if x - e < 30:
                continue
            q = np.where(np.isfinite(o[:, x]), o[:, x], F[:, x - 1])
            for s in (.25, .5):
                R = {}
                for tg in (1, 0):
                    for w in (1, -1):
                        st = s * M
                        adv = np.nan_to_num(((px[:, None] - l[:, e:x]) if w > 0 else (h[:, e:x] - px[:, None])) / st[:, None], nan=-9.)
                        fav = np.nan_to_num(((h[:, e:x] - px[:, None]) if w > 0 else (px[:, None] - l[:, e:x])) / st[:, None], nan=-9.)
                        a = np.where((adv >= 1).any(1), (adv >= 1).argmax(1), 9999)
                        f = np.where((fav >= 1).any(1), (fav >= 1).argmax(1), 9999) if tg else np.full(len(px), 9999)
                        at = w * (o[np.arange(len(px)), e + np.minimum(a, x - e - 1)] - px) / st
                        R[tg, w] = np.where((a <= f) & (a < 9999), np.minimum(-1., np.nan_to_num(at, nan=-1.)), np.where(f < 9999, 1., w * (q - px) / st)) - 1.1e-4 * px / st
                for k, g in sig.items():
                    for w in (1, -1):
                        d = np.sign(g) * w
                        for tg in (1, 0):
                            r = np.where(d > 0, R[tg, 1], R[tg, -1])
                            ok = np.isfinite(r) & np.isfinite(d) & (d != 0)
                            v = [r[m & ok] for m in (A, B, B1, B2)]
                            rows.append((k, "with" if w > 0 else "against", name, out, s, tg, len(v[0]), v[0].mean() if len(v[0]) else np.nan, t(v[0]), np.mean(v[0] > 0) if len(v[0]) else np.nan, len(v[1]), v[1].mean(), t(v[1]), v[2].mean(), v[3].mean()))
    d = pd.DataFrame(rows, columns="side way entry out stop target nA mA tA winA nB mB tB m2023 m2026".split())
    go = d[(d.mA >= .15) & (d.tA >= 3) & (d.mB >= .10) & (d.tB >= 2) & (d.m2023 > 0) & (d.m2026 > 0)]
    print(f"\n## {mk}: {len(d)} settings, {A.sum()} idle mornings 2010-19, {B.sum()} in 2020-26")
    print(f"at least +0.15 in 2010-19: {(d.mA >= .15).sum()} | t >= 3: {(d.tA >= 3).sum()} | both: {((d.mA >= .15) & (d.tA >= 3)).sum()} | best average 2010-19 {d.mA.max():+.3f}, 2020-26 {d.mB.max():+.3f} | settings above 0 in both periods {np.mean((d.mA > 0) & (d.mB > 0)):.0%}")
    print(f"average of all settings 2010-19 {d.mA.mean():+.3f}, 2020-26 {d.mB.mean():+.3f}; correlation of the two {np.corrcoef(d.mA.fillna(0), d.mB)[0, 1]:+.2f}")
    print("five best of 2010-19 by t, and what they did after:")
    print(d.sort_values("tA", ascending=False).head(5).round(3).to_string(index=False))
    print(f"GOES ON: {len(go)}" + ("\n" + go.round(3).to_string(index=False) if len(go) else " -> KILLED"))


def pair(m1, m2):
    z1, z2, MESSY = np.load(f"{CACHE}/calm_{m1}.npz"), np.load(f"{CACHE}/calm_{m2}.npz"), messy()
    days, i, j = np.intersect1d(z1["days"], z2["days"], return_indices=True)
    ff = lambda a: pd.DataFrame(a.astype(float)).ffill(axis=1).to_numpy()
    C = np.log(ff(z1["a"][3][i])) - np.log(ff(z2["a"][3][j]))                  # the pair at each minute's close
    op, last = C[:, R0 - 1], C[:, R1 - 1]                                      # 09:30 = the close of 09:29
    seg = C[:, R0:FLAT]
    M = pd.Series(np.nanmax(seg, 1) - np.nanmin(seg, 1)).rolling(20).median().shift(1).to_numpy()
    lag = lambda x: np.r_[np.nan, x[:-1]]
    first = np.array([r[np.isfinite(r)][0] for r in C])
    H, L = np.nanmax(C[:, R0:R1], 1), np.nanmin(C[:, R0:R1], 1)
    ibs = lag((last - L) / (H - L))
    fixed = {"09:30-09:36": C[:, R0 + 5] - op, "gap": op - lag(last), "08:30-09:30": op - C[:, R0 - 61], "night": op - first, "yesterday": lag(last - op),
             "close at the edge": np.where(ibs >= .8, -1., np.where(ibs <= .2, 1., 0.)), "always": np.ones(len(op))}
    yr = pd.DatetimeIndex(days).year.to_numpy()
    gapd = np.r_[99, np.diff(days).astype("timedelta64[D]").astype(int)] <= 5
    quiet = np.isin(days, np.array(sorted(MESSY)))

    def result(e, x, s, tg, w):
        """result in stops of a trade opened at the close of the minute before e"""
        st, px = s * M, C[:, e - 1]
        g = w * (C[:, e:x] - px[:, None]) / st[:, None]
        a, f = g <= -1, g >= tg if tg else np.zeros_like(g, bool)
        k = np.where((a | f).any(1), (a | f).argmax(1), x - e - 1)
        return g[np.arange(len(px)), k] - 2.2e-4 / st

    rows = []
    for name, e in (("09:36", 936), ("10:00", 960), ("10:30", 990), ("11:00", 1020), ("12:00", 1080), ("13:30", 1170), ("15:00", 1260)):
        sig = {**fixed, "since 09:30": C[:, e - 1] - op, "last 30 min": C[:, e - 1] - C[:, e - 31]}
        for out, x in (("12:00", 1080), ("15:55", FLAT)):
            if x - e < 30:
                continue
            for s, tg in ((.25, 1), (.25, 0), (.5, 1), (.5, 0), (.125, 8)):
                if s == .125 and (name, out) != ("09:36", "15:55"):
                    continue
                R = {w: result(e, x, s, tg, w) for w in (1, -1)}
                for k, g in sig.items():
                    if s == .125 and k != "09:30-09:36":
                        continue
                    for w in (1, -1):
                        d = np.sign(g) * w
                        if s == .125:
                            r6 = np.nanmax(C[:, R0:R0 + 6], 1) - np.nanmin(C[:, R0:R0 + 6], 1)
                            d = np.where(np.abs(g) >= .5 * np.maximum(r6, np.abs(g)), d, 0.)
                        r = np.where(d > 0, R[1], R[-1])
                        for on, u in (("all", gapd), ("idle", gapd & quiet)):
                            ok = np.isfinite(r) & np.isfinite(d) & (d != 0) & np.isfinite(M) & u
                            v = [r[ok & q] for q in (yr <= 2019, yr >= 2020, (yr >= 2020) & (yr <= 2023), yr >= 2024)]
                            rows.append((on, k, "with" if w > 0 else "against", name, out, s, tg, len(v[0]), v[0].mean(), t(v[0]), np.mean(v[0] > 0), len(v[1]), v[1].mean(), t(v[1]), v[2].mean(), v[3].mean()))
    d = pd.DataFrame(rows, columns="days side way entry out stop target nA mA tA winA nB mB tB m2023 m2026".split())
    b = d.stop == .125
    go = d[(d.mA >= np.where(b, .35, .15)) & (d.tA >= 3) & (d.mB >= np.where(b, .2, .1)) & (d.tB >= 2) & (d.m2023 > 0) & (d.m2026 > 0)]
    print(f"\n## {m1} against {m2}: {len(d)} settings, {(yr <= 2019).sum()} days 2010-19, {(yr >= 2020).sum()} in 2020-26; median stop of 0.5 M = {1e4 * np.nanmedian(.5 * M):.0f} bp, cost 2.2")
    e = d[~b]
    print(f"t >= 3 in 2010-19: {(e.tA >= 3).sum()} | at least +0.15: {(e.mA >= .15).sum()} | best average 2010-19 {e.mA.max():+.3f}, 2020-26 {e.mB.max():+.3f} | above 0 in both {np.mean((e.mA > 0) & (e.mB > 0)):.0%} | correlation of the two periods {np.corrcoef(e.mA.fillna(0), e.mB)[0, 1]:+.2f}")
    print("five best of 2010-19 by t, and what they did after:")
    print(e.sort_values("tA", ascending=False).head(5).round(3).to_string(index=False))
    print("the bot's own idea on the pair:")
    print(d[b].round(3).to_string(index=False))
    print(f"GOES ON: {len(go)}" + ("\n" + go.round(3).to_string(index=False) if len(go) else " -> KILLED"))


if __name__ == "__main__":
    {"bars": lambda: bars(sys.argv[2]), "a1": a1, "b1": b1, "idle": lambda: idle(sys.argv[2]), "pair": lambda: pair(*sys.argv[2:4])}[sys.argv[1]]()
