"""SMALLFIRST (docs/PREREG_SMALLFIRST_20261230.md): plan C with a $5K account until the first payout, $10K afterwards
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.smallfirst_20261230 check | s1 | s2 ARM ..."""
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np

import scripts.nexttry_20261230 as A
from scripts.simready import init

ARGS = sys.argv[1:]
DAY, LEVEL = 1440, 28000.
FIVE, RESET, TEN = 52., 45.76, 77.
OWN = {"now": 77 + 67.76, "S1": 2 * FIVE + RESET, "S2": TEN + FIVE, "S3": FIVE + TEN, "S4": FIVE + RESET}


def ready(level=True):
    global G, N, T, C, FP, Stop
    G = init()
    N, T, C, FP = G.N, G.T, G.C, G.FP
    A.G, A.N, A.T, A.C = G, N, T, C
    if level:                                                               # every trade at today's index level: the 0.01 lot steps then round as they would now
        for e, t in list(N._P["t"].items()):
            f = LEVEL / np.asarray(t["px"], float)
            N._P["t"][e] = {k: (np.asarray(v, float) * f if k in ("S", "px", "pts", "mae", "mfe") else v) for k, v in dict(t).items()}

    class Stop(C.World):
        gone = None

        def failed(self, t, fee):
            self.gone = t


def account(p, t, before, K, price, fee, e="66", z=False, rs=None):
    """one FundingPips account with plan C's percentages, bought at minute t, until it fails -> all events, minute of the failure"""
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **(N.QUICK if z else {}))
    b = replace(b, n1=b.n1 * N.FEE2 / price, n3=1e9)
    ent, hi = N._P["ent"], int(np.datetime64(N._P["HI"], "m").astype("int64"))
    lo = int(np.datetime64(N._P["LO"], "m").astype("int64"))
    keep, N.K, N.FEE2 = (N.K, N.FEE2), K, price
    x, big = 0., np.inf
    for w, v in sorted(before, key=lambda y: y[0]):
        x += v
    w = Stop([(i, sh) for i, sh in p if ent[i] + sh * DAY > t] if t > lo else p, None, b, e, None)
    w.first, w.rule, w.ea = True, None, None
    w.acc, w.bought = {0: w.mk(False)}, {0: 0}
    next(w.acc[0])
    w.ev[0], w.pt = (t, -fee), x - fee
    for i, sh in w.path:
        w.t = ent[i] + sh * DAY
        if w.gone or w.t >= hi:
            break
        if w.t >= lo:
            w.acc[0].send((i, sh, True))
    N.K, N.FEE2 = keep
    return list(before) + w.ev, w.gone


def life(arm, p, e="66", z=False):
    lo = int(np.datetime64(N._P["LO"], "m").astype("int64"))
    ev, t = [], lo
    if arm == "now":
        return sorted(G.first(FP, p, e, z, A.never)[0], key=lambda y: y[0]), lo
    if arm == "S2":
        ev, gone, _ = G.first(FP, p, e, z, lambda t, ev, fail: fail and not A.paid(ev))
        if not gone:
            return sorted(ev, key=lambda y: y[0]), lo
        t = gone[0]
    for fee in {"S1": (FIVE, RESET, FIVE), "S2": (FIVE,), "S3": (FIVE,), "S4": (FIVE, RESET)}[arm]:
        ev, t = account(p, t, list(ev), 5000., FIVE, fee, e, z)
        if t is None or A.paid(ev):
            break
    if t is not None and (A.paid(ev) or arm == "S3"):
        ev = list(ev) + A.plan_c(p, t, ev, e, z)
    return sorted(ev, key=lambda y: y[0]), lo


def job(j):
    arm, q, z, sd, e, m = j
    cap = 154.5 if arm == "now" else 1.025 * OWN[arm] + .5                    # plan C keeps $154: a funded account that fails is reset for $71.61, not $67.76
    return j, np.array([A.totals(*life(arm, p, e, z), cap) for p in T.paths_y(q, sd, m, A.WEEKS)], float)


def pool(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def check():
    """$10K at $77 in every try, no resets = plan C without resets; and the same with $5K must differ"""
    old = T.V[C.FP]
    T.V[C.FP] = (old[0], replace(old[1], rs=0))
    same = lambda a, b: sorted((t, round(float(v), 6)) for t, v in a) == sorted((t, round(float(v), 6)) for t, v in b)
    for K, price in ((10000., 77.), (5000., 52.)):
        bad = n = 0
        for q in N.POOLS:
            for p in T.paths_y(q, 2800, 60, A.WEEKS):
                o, _, lo = G.first(FP, p, "66", False, A.never)
                ev, t = [], lo
                while t is not None and not A.paid(ev):
                    ev, t = account(p, t, list(ev), K, price, price)
                ev = ev + A.plan_c(p, t, ev) if t is not None else ev
                bad, n = bad + (not same(o, ev)), n + 1
        print(f"tries of ${K:,.0f} at ${price:.0f}, then plan C, against plan C: {bad} of {n} histories differ")
    T.V[C.FP] = old
    t = N._P["t"]["66"]
    for K in (10000., 5000.):
        for rk in (.014, .011):
            u = np.floor(rk * K / t["S"] / N.UNIT + 1e-9) * N.UNIT * t["S"] / K
            print(f"   ${K:,.0f}, {rk:.1%} asked: real risk after rounding to 0.01 lot, middle {np.median(u):.2%}, average {u.mean():.2%}, no trade possible on {np.mean(u == 0):.1%}")


def show(x):
    d = x[x[:, 1] < 730, 1]
    return (f"first year {x[:, 0].mean():6,.0f} (typical {np.median(x[:, 0]):6,.0f}) | below zero {np.mean(x[:, 0] < 0):4.0%} | paid by day {'/'.join(map(str, A.MARKS))}: "
            f"{'/'.join(f'{np.mean(x[:, 1] <= m):.0%}' for m in A.MARKS)} | if paid, typical day {np.median(d):.0f} | two years {x[:, 3].mean():6,.0f}")


if __name__ == "__main__":
    ready()
    ARMS = ("S1", "S2", "S3", "S4")
    if ARGS[0] == "check":
        check()
    if ARGS[0] == "s1":
        sd = range(2801, 2805)
        r = pool([(a, "16-23", False, s, "66", 250) for a in ("now", *ARMS) for s in sd])
        al = {a: np.concatenate([r[a, "16-23", False, s, "66", 250] for s in sd]) for a in ("now", *ARMS)}
        o = al["now"]
        for a, x in al.items():
            by = lambda y, m: np.mean(y[:, 1] <= m)
            out = [k for k, b in (("money", x[:, 0].mean() < .98 * o[:, 0].mean()), ("paid by day 90", by(x, 90) <= by(o, 90) - .02), ("paid by day 365", by(x, 365) <= by(o, 365) - .02)) if b]
            print(f"{a:3s} own money ${1.025 * OWN[a]:.0f} | {show(x)}" + ("" if a == "now" else f" | {x[:, 0].mean() / o[:, 0].mean() - 1:+.0%} | {'KILLED: ' + ', '.join(out) if out else 'goes on'}"))
    if ARGS[0] == "s2":
        sd = range(2811, 2815)
        r = pool([(a, q, z, s, e, 500) for a in ("now", *ARGS[1:]) for q in N.POOLS for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad")) for s in sd])
        al = lambda a, q, z, e="66": np.concatenate([r[a, q, z, s, e, 500] for s in sd])
        for a in ARGS[1:]:
            bad = [] if OWN[a] <= OWN["now"] else [f"own money ${1.025 * OWN[a]:.0f} against ${1.025 * OWN['now']:.0f}"]
            print(f"\n## {a}")
            for q in N.POOLS:
                for z in (False, True):
                    o, x, k = al("now", q, z), al(a, q, z), f"{q} {'quick' if z else 'slow'}"
                    bad += [f"{k}: {w}" for w in A.worse(o, x) if w in ("first-year average", "first-year typical", "below zero") or w.startswith("paid by")]
                    print(f"   {k:11s} plan C {show(o)}\n   {'':11s} {a:6s} {show(x)}")
                for e in ("full", "bad"):
                    o, x = al("now", q, False, e), al(a, q, False, e)
                    bad += [f"{q} {e} edge"] if x[:, 0].mean() < o[:, 0].mean() else []
                    print(f"   {q} {e:4s} edge: first year {o[:, 0].mean():,.0f} -> {x[:, 0].mean():,.0f}, paid within a year {np.mean(o[:, 1] < 365):.0%} -> {np.mean(x[:, 1] < 365):.0%}")
            print(f"RESULT|{a}|{'FAIL' if bad else 'PASS'}|{'; '.join(bad)}")
