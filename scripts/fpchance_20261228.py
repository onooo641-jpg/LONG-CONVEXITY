"""FPCHANCE (docs/PREREG_FPCHANCE_20261228.md): COSTLIM=1 uv run python -u -m scripts.fpchance_20261228 s1 a | s1 b | s2 "(.2, 2, .014, 0)" """
import itertools
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdluck2_20261224 as L
import scripts.cfdrelay_20261226 as C

N, CAP, COLS = C.N, 154.5, ("S", "px", "pts", "mae", "mfe")
s = C.sub(C.gen_fp(), "        # today's position\n", "        S, PX, PTS, MAE, MFE = p['fu'] if funded else p['ch']\n        # today's position\n")
exec(s, N.__dict__)
F, KS, NOW = (.125, .2, .3, .4, .5), (1., 1.5, 2., 3., 8.), (.125, 8., .014, 0.)


def build(f, k):
    """rows S, px, pts, mae, mfe before costs, one per day of the engine; stop fills carry the measured slip"""
    out = np.zeros((len(IX), 5))
    for n, (i, rng) in enumerate(zip(IX, RNG)):
        o, h, l, c = BARS[:, i, 6:]
        d, px, S = np.sign(BARS[3, i, 5] - BARS[0, i, 0]), o[0], f * rng
        adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
        if not np.isfinite(d * px):                                         # trading halt at the open (9 and 16 March 2020): the table's own result, not better than the stop
            v = max(REAL[n, 2], -S)
            out[n] = S, REAL[n, 1], min(v, k * S), max(-v, 0.), max(min(v, k * S), 0.)
            continue
        a, t = np.flatnonzero(np.nan_to_num(adv, nan=-1.) >= S), np.flatnonzero(np.nan_to_num(fav, nan=-1.) >= k * S)
        a, t = (a[0] if len(a) else 999), (t[0] if len(t) else 999)
        if a <= t and a < 999:
            pts, e = -max(S + SLIP[n], (px - o[a]) * d), a
        elif t < 999:
            pts, e = k * S, t
        else:
            e = np.flatnonzero(np.isfinite(c))[-1]
            pts = (c[e] - px) * d
        out[n] = S, px, pts, max(np.nanmax(adv[:e + 1]) if t < a or a == 999 else S, -pts, 0.), max(np.nanmax(fav[:e]) if e else 0., pts, 0.)
    return out


def table(x, edge):
    y = x.copy()
    w = (np.where(OLD, W[0], W[1]) if edge == "66" else 1.) * np.ones(len(y))
    m = y[:, 2] > 0
    y[m, 2] *= w[m]
    y[m, 4] = np.maximum(y[m, 4] * w[m], y[m, 2])
    z = y[:, 1] / PX0                                                       # 1 point worse at today's price
    y[:, 2] -= z
    y[:, 4] = np.maximum(y[:, 4] - z, y[:, 2])
    y[:, 3] = np.maximum(y[:, 3], -y[:, 2])
    return [y[:, i].tolist() for i in range(5)]


net = lambda t: (np.array(t[2]) - N._P["FRAC"] * np.array(t[1])) / np.array(t[0])


def prepare():
    global BARS, IX, RNG, SLIP, OLD, PX0, W, REAL
    days, BARS = L.tables("NQ")
    r = N._P["real"]
    REAL = r[["S", "px", "pts"]].to_numpy(float)
    at = {d: i for i, d in enumerate(days)}
    IX, RNG = [at[np.datetime64(d, "D")] for d in r.day], r.S.to_numpy() / .125
    OLD, PX0 = np.array([str(d)[:4] < "2024" for d in r.day]), float(r.px.iloc[-1])
    st = ~OLD & (r.pts <= -.98 * r.S).to_numpy()
    SLIP = np.random.default_rng(5).choice(np.maximum((-r.pts - r.S)[st].to_numpy(), 0.), len(r)) * r.px.to_numpy() / PX0
    b, W = build(.125, 8.), [1., 1.]
    yr = np.array([str(d)[:4] for d in r.day])
    for j, m in enumerate((OLD & (yr >= "2016"), ~OLD)):                     # one factor per period: today's trade gets the table's 57% edge
        want, lo, hi = net([N._P["t"]["66"][c] for c in COLS])[m].mean(), .5, 1.5
        for _ in range(40):
            W[j] = (lo + hi) / 2
            lo, hi = (W[j], hi) if net(table(b, "66"))[m].mean() < want else (lo, W[j])
    return b


def job(j):
    arm, q, s, z, e = j
    a, out = replace(C.ends(None, V, z), er=arm[2] if arm else .014, rf00=.014, cc=arm[3] if arm else 0.), []
    N._P["fu"] = [N._P["t"][e][c] for c in COLS]
    N._P["ch"] = table(RAW[arm[:2]], e) if arm and arm[0] != "own" else N._P["fu"]
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, None, a, e, None).run()
        x, d = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        stop = np.flatnonzero(np.cumsum(x) < -CAP)
        x, d = (x[:stop[0]], d[:stop[0]]) if len(stop) else (x, d)
        w = np.flatnonzero(x > 0)
        out.append((len(w) > 0, d[w[0]] if len(w) else np.nan, x[w[0]] if len(w) else np.nan, x[d <= 365].sum()))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


key = lambda o: (o[:, 0].mean(), np.nanmedian(o[:, 1]), o[:, 3].mean())
show = lambda o: f"payout {o[:, 0].mean():5.1%} day {np.nanmedian(o[:, 1]):3.0f} ${np.nanmedian(o[:, 2]):4.0f} | after a year average ${o[:, 3].mean():6,.0f}"
name = lambda a: f"stop {a[0]:.3f} target {a[1]:3.1f} risk {a[2]:.1%} {'clean' if a[3] else 'all  '}" if a else "engine's own trade table               "

if __name__ == "__main__":
    assert C.COSTLIM
    C.R.load()
    V = C.arms()[C.FP][1]
    base = prepare()
    if ARGS[0] == "s1":
        G = [(f, k, r, c) for f in F for k in KS for r in (.014, .017) for c in (0., .5)]
        A = [None, NOW] + [g for g in G if g != NOW and (g[0] in F[:3]) == (ARGS[1] == "a")]
        RAW = {x: build(*x) for x in {g[:2] for g in A if g}}
        if ARGS[1] == "a":
            print("winner factors", [round(w, 3) for w in W], "| today's trade, table against rebuilt, net stops a trade 2016-23:", *(f"{net(t)[OLD & (np.array([str(d)[:4] for d in N._P['real'].day]) >= '2016')].mean():+.3f}" for t in ([N._P["t"]["66"][c] for c in COLS], table(base, "66"))))
        r = many([(a, "16-23", s, 0, "66") for a in A for s in (2001, 2002)])
        o = {a: np.concatenate([r[a, "16-23", s, 0, "66"] for s in (2001, 2002)]) for a in A}
        n = key(o[NOW])
        yr = np.array([str(d)[:4] for d in N._P["real"].day])
        for a in A:
            m = OLD & (yr >= "2016")
            wr = f"wins {(net(table(RAW[a[:2]], '66'))[m] > 0).mean():.0%}, {net(table(RAW[a[:2]], '66'))[m].mean():+.3f} stops" if a else ""
            k = key(o[a])
            print(f"{name(a)} | {show(o[a])} | {k[0] - n[0]:+.1%} {'NOW' if a == NOW else 'OK' if k[1] <= n[1] and k[2] >= n[2] else '-'} | {wr}", flush=True)
    elif ARGS[0] == "s3":
        A = {"every morning": ("own", 8., .014, 0.), "clean only": ("own", 8., .014, .5), "clean, stop 0.20": (.2, 8., .014, .5)}
        RAW, SS, bad = {(.2, 8.): build(.2, 8.)}, range(2011, 2015), []
        E3 = [(z, q, "66") for z in (0, 1) for q in N.POOLS] + [(0, q, e) for q in N.POOLS for e in ("full", "bad")]
        r = many([(a, q, s, z, e) for n, a in A.items() for z, q, e in E3 for s in SS if e != "bad" or a[0] == "own"])
        for z, q, e in E3:
            o = {n: np.concatenate([r[a, q, s, z, e] for s in SS]) for n, a in A.items() if e != "bad" or a[0] == "own"}
            n, k = key(o["every morning"]), key(o["clean only"])
            f = [c for c, x in (("chance", k[0] - n[0] < (.05 if e == "66" else 0.)), ("day", e == "66" and k[1] - n[1] > 20), ("money", e == "66" and k[2] < .98 * n[2])) if x]
            bad += f
            for m, x in o.items():
                y = x[~np.isnan(x[:, 1]), 1]
                print(f"{('slow', 'quick')[z]:5s} {q} {e:4s} {m:17s} | {show(x)}, typical ${np.median(x[:, 3]):6,.0f}, below zero {np.mean(x[:, 3] < 0):.0%} | slow case (75%) day {np.quantile(y, .75):.0f} | {key(x)[0] - n[0]:+.1%} {(f or 'ok') if m == 'clean only' else ''}", flush=True)
        print("RESULT", "FAIL" if bad else "PASS as a choice")
    else:
        arm = eval(ARGS[1])
        RAW, bad = {x: build(*x) for x in {arm[:2], NOW[:2]}}, []
        SS = range(2011, 2015)
        r = many([(a, q, s, z, e) for a in (NOW, arm) for q in N.POOLS for s in SS for z in (0, 1) for e in ("66", "full")])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full")):
            o, w = (np.concatenate([r[a, q, s, z, e] for s in SS]) for a in (NOW, arm))
            k, n = key(w), key(o)
            f = [c for c, x in (("chance", e == "66" and k[0] - n[0] < .05), ("day", e == "66" and k[1] > n[1]), ("money", k[2] < n[2])) if x]
            bad += f
            print(f"{('slow', 'quick')[z]:5s} {q} {e:4s} now {show(o)}\n{('slow', 'quick')[z]:5s} {q} {e:4s} new {show(w)} | {k[0] - n[0]:+.1%} {f or 'ok'}", flush=True)
        print("RESULT", "FAIL" if bad else "PASS")
