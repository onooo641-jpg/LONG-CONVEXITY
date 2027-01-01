"""INTRADE (docs/PREREG_INTRADE_20270101.md)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.intrade_20270101 check | s1 ACCOUNT|ACCOUNT.. | s2 "ACCOUNT:arm:where|.." """
import sys

ARGS = sys.argv[1:]

import numpy as np

CACHE = "/tmp/claude-0/s/310140017339/scratchpad"                          # signs of close minus 09:30 open per minute

import scripts.finestop_20261231 as F
from scripts.simready import init as Q_init

Q = F.Q
T_ = {"T1": (.125, .09, 10), "T2": (.125, .09, 30), "T3": (.125, .06, 30), "T4": (.125, .06, 60), "T5": (.16, .125, 10), "T6": (.16, .09, 10)}
X_ = {"X1": [30], "X2": list(range(30, 151, 30)), "X3": list(range(30, 361, 30)), "Xn": list(range(30, 361, 30))}
ARMS = [*T_, "C1", "C2", "C3", *X_]


def leg(o, h, l, c, d, sd, T, slip, cut=999):
    """entry at the open of minute 6; sd = stop distance per minute; cut = minute at whose open the trade is closed -> as Q.leg"""
    j, px = 6, o[6]
    adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
    adv, fav = np.nan_to_num(adv, nan=0.), np.nan_to_num(fav, nan=0.)
    a, t = np.flatnonzero(adv[j:] >= sd[j:]), np.flatnonzero(fav[j:] >= T)
    a, t = (j + a[0] if len(a) else 999), (j + t[0] if len(t) else 999)
    if cut < 999 and cut <= min(a, t):                                      # the open comes before the bar's high and low
        pts, e = (o[cut] - px) * d, cut
        pts = pts - slip if pts < 0 else pts
    elif a <= t and a < 999:
        pts, e = -max(sd[a] + slip, (px - o[a]) * d), a
    elif t < 999:
        pts, e = T, t
    else:
        e = int(np.flatnonzero(np.isfinite(c))[-1])
        pts = (c[e] - px) * d
    lo, hi = np.full(Q.LAST + 1, pts), np.full(Q.LAST + 1, pts)
    lo[:j], hi[:j] = 0., 0.
    lo[j:e], hi[j:e] = -adv[j:e], fav[j:e]
    lo[e] = min(pts, -adv[e]) if (a > t or a == 999) and e != cut else pts
    return pts, lo, hi


def others():
    """side of each other index against its own 09:30 open at the close of each minute, per day of the simulators: [index, day, minute], nan = no bar"""
    out = []                                                               # files made by side() below, one per index
    for mk in ("ES", "YM", "RTY", "NQ"):
        z = np.load(f"{CACHE}/side_{mk}.npz")
        at = {d: i for i, d in enumerate(z["d"])}
        y = np.full((len(Q.IX), 386), np.nan)
        for n, d in enumerate(Q.N._P["real"].day):
            if np.datetime64(d, "D") in at:
                y[n] = z["s"][at[np.datetime64(d, "D")]]
        out.append(y)
    return np.array(out)


def side(mk):
    """once per index, in parallel: uv run python -c "import scripts.intrade_20270101 as I; I.side('ES')" """
    import scripts.cfdluck2_20261224 as L
    d, b = L.tables(mk)
    np.savez(f"{CACHE}/side_{mk}.npz", d=d, s=np.sign(b[3] - b[0, :, :1]))


def build(arm, SIDE):
    out, n_cut = np.zeros((len(Q.IX), 7)), 0
    for n, (i, M) in enumerate(zip(Q.IX, Q.RNG)):
        o, h, l, c = Q.BARS[:, i]
        px = o[6]
        d, k = Q.signal(o, h, l, c, 6)
        if not np.isfinite(d * px) or not d or not np.isfinite(o[5] + o[7]):
            S = .125 * M
            v = max(Q.REAL[n, 2], -S)
            out[n] = S, Q.REAL[n, 1], v, max(-v, 0.), max(v, 0.), 1., Q.EFF[n] >= .5
            continue
        sd, cut = np.full(386, .125 * M), 999
        if arm in T_:
            f0, f1, m = T_[arm]
            sd[:] = f0 * M
            sd[6 + m:] = f1 * M
        elif arm[0] == "C":
            H, Lw = np.nanmax(h[:6]), np.nanmin(l[:6])
            lev = {"C1": Lw if d > 0 else H, "C2": o[0], "C3": (H + Lw) / 2}[arm]
            sd[:] = np.clip((px - lev) * d + .01 * M, .08 * M, .20 * M)
        elif arm in X_:
            for m in X_[arm]:                                               # the bar that closes at the check time is known, out at the next open
                z = SIDE[3:, n, m - 1] if arm == "Xn" else SIDE[:3, n, m - 1]
                z = z[np.isfinite(z)]
                if len(z) and (z * d < 0).all() and np.isfinite(o[m]):
                    cut = m
                    break
        n_cut += cut < 999
        out[n] = sd[6], px, *Q.join([(1., leg(o, h, l, c, d, sd, M, Q.SLIP[n], cut))]), 1., k >= .5
    return out


def prep():
    """builds every trade table once and saves it"""
    import pickle
    base = F.setup()
    S = others()
    raw = {"now": base, **{a: build(a, S) for a in ARMS}}
    tab = {(a, e): (Q.table(x, w), x[:, 6]) for e, w in (("66", Q.W), ("full", [1., 1.]), ("weak", [.9 * x for x in Q.W])) for a, x in raw.items()}
    same, bars = np.allclose(build("now", S), base), np.isfinite(S[:, :, 29]).sum(1).tolist()
    pickle.dump((tab, Q.PER, Q.EXTRA, Q.BUDGET, same, bars, len(base)), open(f"{CACHE}/intrade.pkl", "wb"))
    print("saved")


def setup():
    """today's simulators with the saved tables"""
    global G, TAB
    import pickle
    G = F.G = Q.G = Q.A.G = Q_init()
    N = F.N = Q.N = Q.A.N = G.N
    Q.A.T, Q.A.C, Q.OWN_T = G.T, G.C, N._P["t"]
    TAB, Q.PER, Q.EXTRA, Q.BUDGET, same, bars, n = pickle.load(open(f"{CACHE}/intrade.pkl", "rb"))
    F.TAB = Q.TAB = TAB
    return same, bars, n


if __name__ == "__main__":
    if ARGS[0] == "prep":
        prep()
        sys.exit()
    same, bars, days = setup()
    sh = lambda n: G.FP if n == "FP" else n
    if ARGS[0] == "check":
        print("unchanged stop through this leg = today's trade:", same, "| days with S&P, Dow, Russell, Nasdaq bars:", bars, "of", days)
        b = Q.net(TAB["now", "66"][0])
        m = Q.PER[0] & (TAB["now", "66"][1] > 0)
        print(f"today: {b[m].mean():+.3f} stops, {m.sum()} clean mornings 2016-23")
        for a in ARMS:
            t = TAB[a, "66"][0]
            r = Q.net(t)
            print(f"{a}: per own stop {r[m].mean():+.3f}, wins {(r[m] > 0).mean():.0%}, first stop / today's {np.mean(np.array(t['S'])[m] / np.array(TAB['now', '66'][0]['S'])[m]):.2f}, trades changed {(np.abs(np.array(t['pts']) - np.array(TAB['now', '66'][0]['pts']))[m] > .01).mean():.0%}")
    if ARGS[0] == "s1":
        go = []
        for n in map(sh, " ".join(ARGS[1:]).split("|")):
            sd, k = (range(3053, 3057), 500) if n == G.FP else (range(3053, 3055), 400)
            A = [("now", "all")] + [(a, w) for a in ARMS for w in ("all", "ch", "rest")]
            r = F.many([(n, a, w, "16-23", False, "66", s, k) for a, w in A for s in sd])
            y = {x: np.concatenate([r[n, *x, "16-23", False, "66", s, k] for s in sd]) for x in A}
            b, ok = Q.key(y["now", "all"]), []
            print(f"\n## {n}\n{'today':11s} {Q.show(y['now', 'all'])}")
            gain = {x: Q.key(v)[0] / b[0] - 1 for x, v in y.items()}
            for a, w in A[1:]:
                v = Q.key(y[a, w])
                bad = [t for t, c in (("money", gain[a, w] < .03), ("paid", v[1] < b[1]), ("day", v[2] > b[2]), ("cash", v[3] > b[3] + 1e-9), ("family", all(gain[x, w] < 0 for x in ARMS if x[0] == a[0] and x not in (a, "Xn"))), ("control", a == "Xn")) if c]
                ok += [] if bad else [(gain[a, w], a, w)]
                print(f"{a:6s}{w:5s} {Q.show(y[a, w])} | {gain[a, w]:+.1%} {'GOES ON' if not bad else ', '.join(bad)}", flush=True)
            go += [f"{n}:{a}:{w}" for _, a, w in sorted(ok, key=lambda x: -x[0])[:2]]
        print("\nGO|" + "|".join(go))
    if ARGS[0] == "s2":
        for g in " ".join(ARGS[1:]).split("|"):
            n, a, w = g.split(":")
            n = sh(n)
            sd = range(3061, 3069) if n == G.FP else range(3061, 3065)
            cells = [(q, z, "66") for q in F.N.POOLS for z in (False, True)] + [(q, False, e) for q in F.N.POOLS for e in ("full", "weak")]
            r = F.many([(n, x, v, *c, s, 500) for x, v in (("now", "all"), (a, w)) for c in cells for s in sd])
            bad, G4 = [], []
            print(f"\n## {n}: {a} {w}")
            for c in cells:
                o, v = (np.concatenate([r[n, *x, *c, s, 500] for s in sd]) for x in (("now", "all"), (a, w)))
                i, k = Q.key(o), Q.key(v)
                lab = f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}"
                if c[2] == "66":
                    G4.append(k[0] / i[0] - 1)
                    bad += [f"{lab} {t}" for t, x in (("money", k[0] < i[0]), ("paid", k[1] < i[1]), ("day", k[2] > i[2]), ("cash", k[3] > 1.01 * i[3])) if x]
                else:
                    bad += [f"{lab} money"] if k[0] < i[0] else []
                print(f"{lab:17s} today {Q.show(o)}\n{'':17s} new   {Q.show(v)} | {k[0] / i[0] - 1:+.1%}", flush=True)
            bad += ["average gain under 3%"] if np.mean(G4) < .03 else []
            print(f"RESULT|{n}|{a}|{w}|{'FAIL' if bad else 'PASS'}|{np.mean(G4):+.1%}|{'; '.join(bad)}", flush=True)
