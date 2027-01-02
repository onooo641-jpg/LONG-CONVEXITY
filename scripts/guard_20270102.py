"""GUARD (docs/PREREG_GUARD_20270102.md): on the funded account, until the first payout, a winning trade's stop moves to "smallest payout safe"; the winner runs on.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.guard_20270102 check | s1 [HISTORIES] | s2 T W R2 main|stress [HISTORIES] | s3 T W R2"""
import multiprocessing as mp
import sys
from bisect import bisect_left
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.afterpay_20270101 as P
import scripts.lockc_20270102 as K

F, Q = K.F, K.Q
line, key = K.line, K.key
FLOOR, SLIP = .012, 1.5
KMAP = {}
NEWSMIN = {*range(579, 591), *range(594, 606)}                              # the bot's own minutes (InpNewsWait)
FEDMIN = {*range(835, 846), *range(865, 936)}
TODAY = (None, .03, .011)
ARMS = [(t, w, b) for t in (.02, .03, .04) for w in (.01, .03) for b in (.011, .0155)]


def paths():
    """per trade: open, low, close and best price so far per minute from the entry (points in the trade's direction, before the one point of the table), minutes, first stop distance, one point at today's price"""
    out = []
    for n, (i, M) in enumerate(zip(Q.IX, Q.RNG)):
        o, h, l, c = Q.BARS[:, i]
        S, px = .125 * M, o[6]
        d, _ = Q.signal(o, h, l, c, 6)
        if not np.isfinite(d * px) or not d or not np.isfinite(o[5] + o[7]):
            out.append(None)
            continue
        f = (lambda x: x - px) if d > 0 else (lambda x: px - x)
        op, cl, hi, lo = f(o), f(c), f(h if d > 0 else l), f(l if d > 0 else h)
        m = np.flatnonzero(np.isfinite(op + cl + hi + lo) & (np.arange(386) >= 6))
        a, t = np.flatnonzero(lo[m] <= -S), np.flatnonzero(hi[m] >= 8 * S)
        e = min(a[0] if len(a) else 999, t[0] if len(t) else 999, len(m) - 1)
        m = m[:e + 1]
        out.append((op[m], lo[m], cl[m], np.maximum.accumulate(hi[m]).clip(0), (m + 570).tolist(), S, px / Q.PX0))
    return out


class Guard:
    """called by the account simulator for every funded trade before the first payout was asked for"""

    def __init__(s, T, e, log=None):
        w = {"66": Q.W, "full": [1., 1.], "weak": [.9 * x for x in Q.W], "stops": Q.W}[e]
        s.T, s.log, s.win = T, log, RAW[:, 2] > 0
        s.k = np.where(s.win, np.where(Q.OLD, *w), np.array(Q.N._P["cut"]["66"])[:len(RAW)])
        for i, v in KMAP.items():                                           # JOINT: rows that hold the trades of 2010-15
            s.k[i] = v
        s.fed, s.speech, s.n = Q.N._P["fedday"], Q.N._P["speech"], 0

    def __call__(s, i, u, cost, net, mae, bal, K_):
        p = PATHS[i]
        if p is None or u <= 0:
            return net, mae
        op, lo, cl, cm, mi, S, one = p
        k = s.k[i]
        pts = lambda usd: (usd + cost) / u + one                            # index points the price must have moved for this profit after costs
        need, b, e0, gap, slip = pts(s.T * K_ - bal) / k, pts(FLOOR * K_ - bal), pts(0.), .1 * S, SLIP * one
        if b <= e0 or cm[-1] < need:                                        # the balance is above the floor already, or the level is never reached
            return net, mae
        kt, on = bisect_left(cm.tolist(), need), False
        for m in range(kt, len(mi)):
            news = mi[m] in NEWSMIN
            o, c, low = (x[m] * k if x[m] > 0 else x[m] for x in (op, cl, lo))
            if m == kt:                                                     # the level is reached inside this minute: only its close can be after it
                o, low = np.inf, c
            if news:
                on = False
            elif not on and (m == kt or o > b + gap):
                on = True
            stop = b if on else e0
            if low <= stop:
                v = u * (min(stop, o) - slip - one) - cost
                if v > 0 and (s.speech[i] or s.fed[i] and mi[m] in FEDMIN):
                    v = 0.
                s.n += 1
                if s.log is not None:
                    s.log.append((i, kt, m, mi[m], "floor" if on else "entry", round(bal), round(net), round(v)))
                return v, min(mae, u * max(0., -float(lo[:m + 1].min())) + cost)
            if not news and not on and c > b + gap:
                on = True
        return net, mae


def hook(arm, e, log=None):
    """the account simulator with the guard"""
    x = Q.G.E.sub(Q.A.T.x, "        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n",
                  "        if GUARD and funded and not three and W.chain and t0 <= W.paid:\n            net, mae = GUARD(i, u, cost, net, mae, bal, K)\n        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n")
    Q.N.__dict__["GUARD"] = Guard(arm[0], e, log) if arm[0] else None
    exec(x, Q.N.__dict__)


def plan(arm, z):
    return replace(Q.G.T.V[Q.G.C.FP][1], er=.014, rf00=.014, rf0=arm[2], cc=.5, pause=arm[1], p2=.03, **(Q.N.QUICK if z else {}))


def one(p, arm, z):
    w = Q.G.Leave(p, None, plan(arm, z), "66", None)
    w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
    ev, _, lo = w.run()
    pay = next((float(x) for _, x in ev if x > 0 and not isinstance(x, Q.N.Back)), 0.)
    return (*Q.A.totals(ev, lo, 154.5), pay)


def job(j):
    arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    hook(arm, e)
    return j, np.array([one(p, arm, z) for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def setup():
    global RAW, PATHS
    RAW = F.setup()
    PATHS = paths()


lab = lambda a: "today" if a == TODAY else f"{'guard from +' + format(a[0], '.0%') if a[0] else 'no guard'}, wait from +{a[1]:.0%}, then {a[2]:.2%}"


def against(y, arms, c=""):
    o = key(y[TODAY])
    for a in arms:
        v, f = key(y[a]), y[a][y[a][:, 4] > 0, 4]
        print(f"{c}{lab(a):46s} {line(y[a])} | first payout {np.median(f):.0f} (average {f.mean():.0f})" + ("" if a == TODAY else f" | average {v['avg'] / o['avg'] - 1:+.1%}, typical {v['typ'] / o['typ'] - 1:+.1%}"), flush=True)


def final(cells, a, sd, k):
    r = many([(x, *c, s, k) for c in cells for s in sd for x in (TODAY, a)])
    allbad, T, D = [], [], []
    for c in cells:
        y = {x: np.concatenate([r[x, *c, s, k] for s in sd]) for x in (TODAY, a)}
        o, v = key(y[TODAY]), key(y[a])
        if c[2] == "66":
            T.append(v["typ"] / o["typ"] - 1)
            D.append(v["tday"] - o["tday"])
            bad = [n for n, t in (("average", v["avg"] < o["avg"]), ("two years", v["two"] < o["two"]), ("typical", v["typ"] < .99 * o["typ"]), ("paid", v["paid"] < o["paid"] + .02), ("day", v["tday"] > o["tday"]),
                                  ("below zero", v["loss"] > o["loss"]), ("cash", v["cash"] > o["cash"])) if t]
        else:
            bad = [n for n, t in (("average", v["avg"] < .98 * o["avg"]), ("paid", v["paid"] < o["paid"])) if t]
        allbad += bad
        print(f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}: {'OK' if not bad else 'FAIL: ' + ', '.join(bad)}")
        against(y, (TODAY, a), "   ")
    if T:
        print(f"typical on average {np.mean(T):+.1%} (not below 0), typical day on average {np.mean(D):+.1f} (at most -1)")
        allbad += (["typical on average"] if np.mean(T) < 0 else []) + (["day on average"] if np.mean(D) > -1 else [])
    print("PASS" if not allbad else "FAIL")


if __name__ == "__main__":
    setup()
    if ARGS[0] == "check":
        cells = [(q, z) for q in Q.N.POOLS for z in (False, True)]
        A = [TODAY, (9., .03, .011), (.03, .01, .011), (.03, .03, .011)]
        r = many([(a, q, z, "66", 3255, 60) for a in A for q, z in cells])
        b = K.many([(x, q, z, "66", 3255, 60) for x in ("plan",) for q, z in cells])
        d = lambda x, y: int((abs(x[:, :4] - y[:, :4]) > 1e-6).any(1).sum())
        for q, z in cells:
            c = (q, z, "66", 3255, 60)
            print(q, "quick" if z else "slow", "| histories of 60 that differ: today = plan C", d(r[TODAY, *c], b["plan", *c]), "| level never reached", d(r[A[1], *c], r[TODAY, *c]), "| guard from 3% (must not be 0)", d(r[A[2], *c], r[TODAY, *c]), d(r[A[3], *c], r[TODAY, *c]))
        g, sh = Guard(.03, "66", []), []
        u = [.014 * 10000 / PATHS[i][5] if PATHS[i] else 0. for i in range(len(PATHS))]
        t = F.TAB["now", "66"][0]
        for i in range(len(PATHS)):                                         # every trade once from a fresh account
            cost = u[i] * Q.N._P["FRAC"] * t["px"][i]
            sh.append(g(i, u[i], cost, u[i] * t["pts"][i] - cost, u[i] * t["mae"][i] + cost, 0., 10000.)[0])
        sh, base = np.array(sh), np.array([u[i] * (t["pts"][i] - Q.N._P["FRAC"] * t["px"][i]) for i in range(len(PATHS))])
        cl = F.TAB["now", "66"][1] > 0
        for name, m in zip(Q.N.POOLS, Q.PER):
            f = lambda x: f"average {x[m & cl].mean() / 100:+.2f}%, at least +1%: {(x[m & cl] >= 100).mean():.1%}, at least +3%: {(x[m & cl] >= 300).mean():.1%}"
            print(name, "one trade of a fresh account, clean mornings | today", f(base), "| guard from 3%", f(sh))
        for x in ([y for y in g.log if y[4] == "floor"][50], [y for y in g.log if y[4] == "entry"][50]):
            i, a, m = x[:3]
            print("trade", i, Q.N._P["real"].day.iloc[i], "level reached at minute", PATHS[i][4][a], "closed at", x[3], x[4], "| today's result", x[6], "guard", x[7])
            print("   minutes around the exit (minute, open, low, close, best in points):", [(PATHS[i][4][j], *(round(float(PATHS[i][q][j]), 1) for q in range(4))) for j in range(max(a, m - 2), m + 1)], "stop distance", round(PATHS[i][5], 1))
    if ARGS[0] == "s1":
        k, sd = int(ARGS[1]) if len(ARGS) > 1 else 1000, range(3255, 3259)
        A = [TODAY, *ARMS]
        r = many([(a, "16-23", False, "66", s, k) for a in A for s in sd])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in sd]) for a in A}
        against(y, A)
        o, good = key(y[TODAY]), []
        for a in ARMS:
            v = key(y[a])
            bad = [n for n, c in (("average", v["avg"] < o["avg"]), ("two years", v["two"] < o["two"]), ("typical", v["typ"] < .99 * o["typ"]), ("paid", v["paid"] < o["paid"] + .04), ("day", v["tday"] > o["tday"] - 1),
                                  ("below zero", v["loss"] > o["loss"] - .02), ("cash", v["cash"] >= o["cash"])) if c]
            print(f"   {lab(a):46s} {'GOES ON' if not bad else 'no: ' + ', '.join(bad)}")
            good += [] if bad else [(v["avg"], a)]
        print("CHOSEN", *max(good)[1]) if good else print("KILL")
    if ARGS[0] == "s2":
        a, k = tuple(float(x) for x in ARGS[1:4]), int(ARGS[5]) if len(ARGS) > 5 else 1000
        P.stress()
        final([(q, z, "66") for q in Q.N.POOLS for z in (False, True)] if ARGS[4] == "main" else [(q, False, e) for q in Q.N.POOLS for e in ("full", "weak", "stops")], a, range(3259, 3267), k)
