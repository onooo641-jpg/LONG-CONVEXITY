"""CFDPHONE (docs/PREREG_CFDPHONE_20261224.md): the bot's trade placed by hand from a phone at FundingPips.
(env as cfdlast) uv run python -u -m scripts.cfdphone_20261224"""
import copy
import multiprocessing as mp
import zoneinfo

import numpy as np
import pandas as pd

import scripts.cfdlast_20261224 as T
from ict import data as D

F, K, A, C, G, Q, FP, N = T.F, T.K, T.A, T.C, T.G, T.Q, T.FP, T.N
NYC = zoneinfo.ZoneInfo("America/New_York")
COLS = ["S", "px", "pts", "mae", "mfe"]
ARMS = {"bot (PC on)": (0, "close", "close"), "SLEEP, 1 min late": (1, "wake", "auto"), "SLEEP, 2 min late": (2, "wake", "auto"), "SLEEP, 3 min late": (3, "wake", "auto"),
        "SLEEP, 5 min late": (5, "wake", "auto"), "ALARM, 2 min late": (2, "close", "close"), "MIDNIGHT, 2 min late": (2, "mid", "mid")}


def bars():
    b = D.load("1m")
    b = b[b.ts >= "2015-10-01"].drop_duplicates("ts").sort_values("ts")
    return b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64), b[["open", "high", "low", "close"]].to_numpy(float), b


def utc(day, hh, mm):
    return int(np.datetime64(pd.Timestamp(day.year, day.month, day.day, hh, mm, tz=NYC).tz_convert("UTC").tz_localize(None), "m").astype(np.int64))


def one(late, exits):
    """-> per trade day a row: entry time, exit time, S, px, pts, mae, mfe"""
    out = []
    for day, S in DAYS:
        t935 = utc(day, 9, 35)
        i0, i5, i = np.searchsorted(TS, (t935 - 5, t935, t935 + late))
        if i >= len(TS) or TS[i0] != t935 - 5 or TS[i5 - 1] != t935 - 1 or TS[i] != t935 + late or P[i5 - 1, 3] == P[i0, 0]:
            out.append(None)
            continue
        d = np.sign(P[i5 - 1, 3] - P[i0, 0])
        px = P[i, 0]
        fri = day.weekday() == 4
        end = {"close": utc(day, 15, 56), "auto": utc(day, 16, 45), "mid": (t935 // 1440) * 1440 + 16 * 60,             # 00:00 Malaysia = 16:00 UTC
               "wake": (t935 // 1440) * 1440 + 23 * 60 + 5 + (2 * 1440 if fri else 0)}[exits]                            # 07:05 Malaysia = 23:05 UTC
        j = np.searchsorted(TS, end)                                       # bars before the exit time
        o, h, l, c = P[i:j].T
        adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
        s, t = np.flatnonzero(adv >= S), np.flatnonzero(fav >= 8 * S)
        s, t = (s[0] if len(s) else 10**9), (t[0] if len(t) else 10**9)
        if s <= t and s < 10**9:
            pts, e = -max(S, (px - o[s]) * d), s
        elif t < 10**9:
            pts, e = 8 * S, t
        else:
            e = len(o) - 1
            pts = ((P[j, 0] if exits == "wake" and j < len(TS) else c[-1]) - px) * d
        te = TS[i + e]
        if te >= utc(day, 16, 0):
            pts -= 2.
        if te >= utc(day, 17, 0):
            pts -= .0002 * px * (3 if fri else 1)
        out.append((t935 + late, te, S, px, pts, max(adv[:e + 1].max() if pts > -S else S, 0., -pts), max(0., fav[:e].max() if e else 0., pts)))
    return out


def build(a):
    late, ev, fu = ARMS[a]
    return a, one(late, ev), one(late, fu)


def job(j):
    a, q = j
    ev, fu, nz = TR[a]
    base = C.frame

    def frame(R, lev, risk, extra=0.0):
        G["real"] = ev if risk == .015 else fu
        return base(R, lev, risk, extra)
    C.frame, G["real"], G["nz"], A.NZ = frame, fu, nz, nz
    A.BK = copy.deepcopy(T.BK)
    T.limit(A.BK[N][0], .02)
    evs = A.job((N, q, 0.))[2]
    C.frame = base
    o = []
    for e in evs:
        x = np.array([-77. if v < 0 else v / 10 - (15 if v < 5000 else 0) for _, v in e])
        dd = np.array([(w - e[0][0]).days if hasattr(w - e[0][0], "days") else (w - e[0][0]) / np.timedelta64(1, "D") for w, _ in e], float)
        i = np.flatnonzero(x > 0)
        o.append((x.sum() / T.YRS * .985, -x[:i[0]].sum() if len(i) else np.inf, x[dd <= 365].sum(), dd[i[0]] if len(i) else np.inf))
    return j, np.array(o)


def main():
    global TS, P, DAYS, TR
    TS, P, _ = bars()
    t = K.trades()[0]
    DAYS = [(pd.Timestamp(d).date(), s) for d, s in zip(t.day, t.S)]
    with mp.get_context("fork").Pool(4) as p:
        raw = {a: (e, f) for a, e, f in p.imap_unordered(build, ARMS)}
    ok = np.array([all(x is not None for a in raw for x in (raw[a][0][i], raw[a][1][i])) for i in range(len(t))])
    print(f"days with bars for every arm: {ok.sum()} of {len(t)}")
    yr = np.array([str(d)[:4] for d in t.day])
    C.setup()
    Q.reset_engine()
    T.BK = A.book()
    real = t[ok].reset_index(drop=True)
    y = yr[ok]
    G["skip"], G["real"] = np.zeros(len(real), bool), real
    C.lay_paths()
    r = (-t.pts / t.S)[(yr >= "2024") & (t.pts <= -.98 * t.S).to_numpy()].to_numpy()
    u, px0 = np.random.default_rng(5).choice(r, len(real)), float(real.px.iloc[-1])

    def table(rows):
        h = real.copy()
        x = np.array([v for v, k in zip(rows, ok) if k], float)
        h[COLS] = x[:, 2:]
        st = (h.pts <= -.98 * h.S).to_numpy() & (h.pts >= -1.3 * h.S).to_numpy()
        h.loc[st, "pts"] = np.minimum(h.pts, -h.S * u)[st]
        h["mae"] = np.maximum(h.mae, -h.pts)
        return h, x[:, 1] - x[:, 0]
    tb = {a: (table(raw[a][0]), table(raw[a][1])) for a in ARMS}
    b = tb["bot (PC on)"][0][0]
    f = {}
    for q, (lo, hi) in K.POOL.items():
        m = (y >= lo) & (y < hi)
        z, c, S = b.pts[m].to_numpy(), FP.FRAC * b.px[m].to_numpy(), b.S[m].to_numpy()
        k = z > 0
        f[q] = (m, (K.rr(b)[m].sum() * .66 + (c / S).sum() - (z[~k] / S[~k]).sum()) / (z[k] / S[k]).sum())
    print("average result / risk after costs, full edge: arm | challenge exit 2016-23, 2024-26 | funded exit 2016-23, 2024-26")
    TR = {}
    for a, ((e, _), (g, mins)) in tb.items():
        print(f"  {a:22s} | " + " | ".join(", ".join(f"{K.rr(x)[f[q][0]].mean():+.3f}" for q in K.POOL) for x in (e, g)))
        o = []
        for x in (e, g):
            h = x.copy()
            for q, (m, w) in f.items():
                k = m & (x.pts > 0).to_numpy()
                h.loc[k, "pts"], h.loc[k, "mfe"] = x.pts[k] * w, np.maximum(x.mfe[k] * w, x.pts[k] * w)
            o.append(F.worse(h, 1, px0))
        late = ARMS[a][0]
        nz = ((mins + late >= 20) & (mins + late <= 30)) & (g.pts > 0).to_numpy()      # winners closed 09:55-10:05
        TR[a] = (*o, nz)
    with mp.get_context("fork").Pool(4) as p:
        res = dict(p.imap_unordered(job, [(a, q) for a in ARMS for q in K.POOL]))
    print("FundingPips $10K, 2% limit, 66% edge | market | profit/yr | kept | payout within $750 | year 1 bad / typical | in profit after year 1 | days to payout")
    for a in ARMS:
        for q in K.POOL:
            o, b0 = res[(a, q)], res[("bot (PC on)", q)]
            print(f"  {a:22s} | {q} | {o[:, 0].mean():,.0f} | {o[:, 0].mean() / b0[:, 0].mean():.0%} | {np.mean(o[:, 1] <= 750):.1%} | {np.percentile(o[:, 2], 5):,.0f} / {np.median(o[:, 2]):,.0f} | {np.mean(o[:, 2] > 0):.1%} | {np.median(o[:, 3]):.0f}")
    m = "SLEEP, 2 min late"
    print("RULE:", "PASS" if all(res[(m, q)][:, 0].mean() >= .8 * res[("bot (PC on)", q)][:, 0].mean() and np.mean(res[(m, q)][:, 1] <= 750) >= .95 for q in K.POOL) else "FAIL")


if __name__ == "__main__":
    main()
