"""SPLIT (docs/PREREG_SPLIT_20261230.md): the trade in three parts, judged on the accounts.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.split_20261230 check | s1 | c0 | c1 | c2 | c3 ACCOUNT.. | c4 ACCOUNT.. (c = SPLIT2, three entries only in the challenge)"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdluck2_20261224 as L
from scripts import nexttry_20261230 as A
from scripts.simready import init

COLS, LAST = ("S", "px", "pts", "mae", "mfe"), 385


def leg(o, h, l, c, j, d, S, T, slip):
    """one part entered at the open of minute j -> points, worst and best open result per minute (0 before the entry, the result after the exit)"""
    px = o[j]
    adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
    adv, fav = np.nan_to_num(adv, nan=0.), np.nan_to_num(fav, nan=0.)
    a, t = np.flatnonzero(adv[j:] >= S), np.flatnonzero(fav[j:] >= T)
    a, t = (j + a[0] if len(a) else 999), (j + t[0] if len(t) else 999)
    if a <= t and a < 999:
        pts, e = -max(S + slip, (px - o[a]) * d), a
    elif t < 999:
        pts, e = T, t
    else:
        e = int(np.flatnonzero(np.isfinite(c))[-1])
        pts = (c[e] - px) * d
    lo, hi = np.full(LAST + 1, pts), np.full(LAST + 1, pts)
    lo[:j], hi[:j] = 0., 0.
    lo[j:e], hi[j:e] = -adv[j:e], fav[j:e]
    lo[e] = min(pts, -adv[e]) if a > t or a == 999 else pts
    return pts, lo, hi


def join(parts):
    """[(share of the units, leg)] -> pts, mae, mfe of the whole position, per unit"""
    pts = sum(w * x[0] for w, x in parts)
    lo, hi = sum(w * x[1] for w, x in parts), sum(w * x[2] for w, x in parts)
    return pts, max(-lo.min(), -pts, 0.), max(hi.max(), pts, 0.)


def signal(o, h, l, c, j):
    """side and clean score known at the open of minute j"""
    m, r = c[j - 1] - o[0], np.nanmax(h[:j]) - np.nanmin(l[:j])
    return np.sign(m), (abs(m) / r if r > 0 else 0.)


def build(arm):
    """rows S, px, pts, mae, mfe before costs, share entered, clean flag; one per day of the simulators"""
    out = np.zeros((len(IX), 7))
    for n, (i, M) in enumerate(zip(IX, RNG)):
        o, h, l, c = BARS[:, i]
        S, px, slip = .125 * M, o[6], SLIP[n]
        d, k = signal(o, h, l, c, 6)
        if not np.isfinite(d * px) or not d or not np.isfinite(o[5] + o[7]):  # trading halt at the open: the simulators' own result, as FPCHANCE
            v = max(REAL[n, 2], -S)
            out[n] = S, REAL[n, 1], v, max(-v, 0.), max(v, 0.), 1., EFF[n] >= .5
            continue
        clean, share = k >= .5, 1.
        if arm == "W3" and clean:
            f = np.array([.10, .125, .15]) * M
            w = (1 / f) / (1 / f).sum()
            parts, S = [(wi, leg(o, h, l, c, 6, d, fi, M, slip)) for wi, fi in zip(w, f)], 3 / (1 / f).sum()
        elif arm == "E3":
            side, parts = 0., []
            for j in (5, 6, 7):
                dj, kj = signal(o, h, l, c, j)
                if kj >= .5 and dj and (dj == side or not side) and (j < 7 or parts):
                    side = dj
                    parts.append((1 / 3, leg(o, h, l, c, j, dj, S, 8 * S, slip)))
            clean, share = bool(parts), len(parts) / 3
        if arm == "now" or not clean:
            parts, share = [(1., leg(o, h, l, c, 6, d, S, 8 * S, slip))], 1.
        out[n] = S, px, *join(parts), share, clean
    return out


def table(x, w):
    """winners times the factor of the period, costs on the entered share -> the lists the simulators read"""
    y = x.copy()
    f, m = np.where(OLD, w[0], w[1]), y[:, 2] > 0
    y[m, 2] *= f[m]
    y[m, 4] = np.maximum(y[m, 4] * f[m], y[m, 2])
    cost, back = y[:, 1] / PX0 * y[:, 5], N._P["FRAC"] * y[:, 1] * (1 - y[:, 5])     # the simulators charge the spread on the full size
    y[:, 2] += back - cost
    y[:, 4] = np.maximum(y[:, 4] + back - cost, y[:, 2])
    y[:, 3] = np.maximum(y[:, 3], -y[:, 2])
    return {k: y[:, i].tolist() for i, k in enumerate(COLS)}


net = lambda t: (np.array(t["pts"]) - N._P["FRAC"] * np.array(t["px"])) / np.array(t["S"])


def prepare():
    global BARS, IX, RNG, SLIP, OLD, PX0, REAL, EFF, PER, W
    days, BARS = L.tables("NQ")
    r = N._P["real"]
    REAL, EFF = r[["S", "px", "pts"]].to_numpy(float), np.asarray(N._P["eff"], float)[:len(r)]
    at = {d: i for i, d in enumerate(days)}
    IX, RNG = [at[np.datetime64(d, "D")] for d in r.day], r.S.to_numpy() / .125
    yr = np.array([str(d)[:4] for d in r.day])
    OLD, PX0 = yr < "2024", float(r.px.iloc[-1])
    PER = OLD & (yr >= "2016"), ~OLD
    st = ~OLD & (r.pts <= -.98 * r.S).to_numpy()
    SLIP = np.random.default_rng(5).choice(np.maximum((-r.pts - r.S)[st].to_numpy(), 0.), len(r)) * r.px.to_numpy() / PX0
    b, want = build("now"), net(N._P["t"]["66"])
    W = fit(b, [want[m].mean() for m in PER], [np.ones(len(b), bool)] * 2)
    return b


def fit(x, want, rows):
    """one factor for the winners per period so that the average over the rows is `want`"""
    w = [1., 1.]
    for j, m in enumerate(PER):
        lo, hi = .3, 2.5
        for _ in range(40):
            w[j] = (lo + hi) / 2
            lo, hi = (w[j], hi) if net(table(x, w))[m & rows[j]].mean() < want[j] else (lo, w[j])
    return w


def use(t, flag):
    N._P["t"] = {**OWN_T, "66": t}
    N._P["eff"] = [*np.where(flag > 0, 1., 0.), *EXTRA]


def hook():
    """SPLIT2: until the first payout has been asked for, challenges read the trades and clean flags of p["ch"]"""
    E = G.E
    line = "        day = t0 // DAY\n"
    x = E.sub(A.T.x, line, line + "        S, PX, PTS, MAE, MFE, eff = p['ch'] if p.get('ch') and not funded and W.paid == np.inf else p['fu']\n")
    exec(x.replace('p["eff"][i]', "eff[i]"), N.__dict__)
    s = G.s
    line = next(v for v in s.split("\n") if v.strip().startswith("day = t0 // DAY")) + "\n"
    s = E.sub(s, line, line + "        S, PX, PTS, MAE, MFE, eff = p['ch'] if p.get('ch') and not (ph == last) and not ever else p['fu']\n")
    exec(s.replace('p["eff"][i]', "eff[i]"), G.R.__dict__)


def put(name):
    """trades of the challenge until the first payout; everything else stays the rebuilt single trade"""
    N._P["fu"] = [*(TAB["now"][0][c] for c in COLS), [*np.where(TAB["now"][1] > 0, 1., 0.), *EXTRA]]
    N._P["ch"] = [*(TAB[name][0][c] for c in COLS), [*np.where(TAB[name][1] > 0, 1., 0.), *EXTRA]] if name != "now" else None


def job(j):
    n, arm, q, z, s, k = j
    only = arm.startswith("c:")
    name, er = arm[2 * only:].split("@") if "@" in arm else (arm[2 * only:], None)
    use(*TAB["now" if only else name])
    if only:
        hook()
        put(name)
    f = G.replace
    if er:
        G.replace = lambda b, **kw: f(b, **({**kw, "er": float(er)} if "er" in kw else kw))
        EA = A.C.World.ea
        A.C.World.ea = .014 if only else EA                                 # challenges bought after the first payout stay at 1.4%
    if n == G.FP:
        out = [A.totals(*G.first(n, p, "66", z, A.never)[::2], BUDGET[n]) for p in A.T.paths_y(q, s, k, A.WEEKS)]
    else:
        out = [A.totals(*A.life(n, "B", p, "66", z), BUDGET[n]) for p in A.T.paths_y(q, s, k, A.WEEKS)]
    G.replace = f
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


key = lambda y: (y[:, 0].mean(), np.mean(y[:, 1] < 366), np.median(y[:, 1]), y[:, 2].mean())
show = lambda y: f"first year {y[:, 0].mean():6,.0f} (typical {np.median(y[:, 0]):6,.0f}) | paid {np.mean(y[:, 1] < 366):.1%} | day {np.median(y[:, 1]):3.0f}, by 45/90 {np.mean(y[:, 1] <= 45):.0%}/{np.mean(y[:, 1] <= 90):.0%} | own cash {y[:, 2].mean():5.1f} | below zero {np.mean(y[:, 0] < 0):.0%}"


def compare(n, names, cells, seeds, k):
    r = many([(n, a, q, z, s, k) for a in names for q, z in cells for s in seeds])
    return {(a, q, z): np.concatenate([r[n, a, q, z, s, k] for s in seeds]) for a in names for q, z in cells}


if __name__ == "__main__":
    G = A.G = init()
    N, A.N, A.T, A.C = G.N, G.N, G.T, G.C
    OWN_T, OWN_E = N._P["t"], N._P["eff"]
    base = prepare()
    EXTRA = list(OWN_E)[len(base):]
    BUDGET = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in (G.FP, *G.W)}
    RAW = {"now": base, "E3": build("E3"), "W3": build("W3")}
    TAB = {"own": (OWN_T["66"], np.asarray(OWN_E, float)[:len(base)] >= .5), "now": (table(base, W), base[:, 6])}
    was = net(TAB["now"][0])
    for a in ("E3", "W3"):
        TAB[a] = table(RAW[a], W), RAW[a][:, 6]
        same = fit(RAW[a], [was[m & (base[:, 6] > 0)].mean() * (base[m, 6] > 0).sum() / (RAW[a][m, 6] > 0).sum() for m in PER], [RAW[a][:, 6] > 0] * 2)   # same total on clean mornings
        TAB[a + "="] = table(RAW[a], same), RAW[a][:, 6]
    if ARGS[0] == "check":
        o = net(TAB["own"][0])
        print("winner factors", [round(w, 3) for w in W], "| clean flag of the rebuilt trade differs from the simulators' on", int(((base[:, 6] > 0) != (EFF >= .5)).sum()), "of", len(base), "days")
        x = np.abs(o - was)
        print(f"rebuilt trade against the simulators' own table, stops: average {[round(float(o[m].mean()), 3) for m in PER]} against {[round(float(was[m].mean()), 3) for m in PER]}, days more than .3 apart {np.mean(x > .3):.1%}")
        one = [join([(1 / 3, leg(*BARS[:, i], 6, signal(*BARS[:, i], 6)[0], S, 8 * S, s))] * 3) for i, S, s in list(zip(IX, RNG * .125, SLIP))[2000:2200]]
        print("three equal parts at the same minute = the single trade:", np.allclose(np.array(one), base[2000:2200, 2:5]))
        for i in (IX[2500], IX[1500]):
            y = BARS[:, i].copy()
            y[:, 7:] += 500.
            print("side and clean score at 09:36 unchanged with other later prices:", signal(*y, 6) == signal(*BARS[:, i], 6) or bool(np.isnan(signal(*y, 6)[1])))
        for a in ("now", "E3", "E3=", "W3", "W3="):
            t, f = net(TAB[a][0]), TAB[a][1] > 0
            if a not in ("now",) and "2024" not in ARGS:
                print(a, " | ".join(f"2016-23 clean: {(m & f).sum()} days, total {t[m & f].sum():+.1f} stops, spread of a day {t[m & f].std():.2f}" for m in PER[:1]))
            elif a == "now":
                print(a, " | ".join(f"clean: {(m & f).sum()} days, total {t[m & f].sum():+.1f} stops, spread of a day {t[m & f].std():.2f}" for m in PER[:1]))
    if ARGS[0] == "s1":
        arms = ["own", "now", "E3", "E3=", "W3", "W3=", "E3@.016", "E3=@.016"]
        r = compare(G.FP, arms, [("16-23", False)], range(2871, 2875), 500)
        b = key(r["now", "16-23", False])
        for a in arms:
            k = key(r[a, "16-23", False])
            ok = k[1] >= b[1] + .01 and k[0] >= 1.01 * b[0] and k[2] <= b[2] and k[3] <= b[3] + 1
            print(f"{a:9s} {show(r[a, '16-23', False])} | {'' if a in ('own', 'now') else 'ok' if ok else '-'}")
    if ARGS[0] in ("s2", "s3"):
        names = [G.FP] if ARGS[0] == "s2" else [n for n in G.W if n != G.FP and any(x in n for x in ARGS[2:])]
        arms = ["now"] + [x for a in ([ARGS[1]] if ARGS[0] == "s3" else ARGS[1:]) for x in ((a, a + "=") if "@" not in a else (a, a.replace("@", "=@")))]
        cells = [(q, z) for q in N.POOLS for z in (False, True)]
        for n in names:
            r = compare(n, arms, cells, range(2875, 2883) if ARGS[0] == "s2" else range(2883, 2887), 500 if ARGS[0] == "s2" else 250)
            print(f"## {n}")
            for a in arms:
                g = []
                for q, z in cells:
                    k, b = key(r[a, q, z]), key(r["now", q, z])
                    bad = [w for w, x in (("money", k[0] < b[0]), ("paid", k[1] < b[1]), ("day", k[2] > b[2]), ("cash", k[3] > b[3] + 1)) if x]
                    g.append((k[0] / b[0] - 1, k[1] - b[1]))
                    print(f"{a:9s} {q} {('slow', 'quick')[z]:5s} {show(r[a, q, z])}" + ("" if a == "now" else f" | {k[0] / b[0] - 1:+.1%} {k[1] - b[1]:+.1%} {bad or 'ok'}"))
                if a != "now":
                    print(f"          average of the four cells: money {np.mean([x for x, _ in g]):+.1%}, paid {np.mean([x for _, x in g]):+.1%}")
