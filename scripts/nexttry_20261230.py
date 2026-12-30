"""NEXTTRY (docs/PREREG_NEXTTRY_20261230.md): when a $10K account fails, the next one is bought at FundingPips with plan C's rules
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nexttry_20261230 check | s1 | s2 ACCOUNT:ARM ... | two | two2"""
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np

from scripts.simready import init

ARGS = sys.argv[1:]
DAY, WEEKS, MARKS = 1440, 105, (45, 60, 90, 120, 180, 365)
never = lambda t, ev, fail: False


def paid(ev):
    return any(v > 0 and not isinstance(v, N.Back) for _, v in ev)


def plan_c(p, t, before, e="66", z=False, flag=True, b=None):
    """FundingPips' $10K with plan C's rules, bought at minute t; before = the events so far (payouts still on the way included)"""
    b = b or replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **(N.QUICK if z else {}))
    ent, hi = N._P["ent"], int(np.datetime64(N._P["HI"], "m").astype("int64"))
    x, big = 0., np.inf
    for w, v in sorted(before, key=lambda y: y[0]):
        if w <= t:
            x += v
            big = min(big, w) if v > 0 and x >= b.n1 * N.FEE2 else big
    three = bool(b.v3) and x >= b.n3 * N.FEE2
    was = any(abs(v + N.FEE3) < 1e-6 for _, v in before) and paid(before)      # only in the check: plan C itself had a $111 account before
    w = C.World([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], None, replace(b, first3=b.er3) if three and not was else b, e, None)
    w.first, w.rule, w.ea, w.pt = True, None, None, x
    w.acc, w.bought = {0: w.mk(was)}, {0: 0}
    next(w.acc[0])
    if was:
        w.ev.append((t, -w.fee[0]))
    w.ev[0] = (t, w.ev[0][1])
    w.pt, w.big, w.chain = x + w.ev[0][1], big, not three and not was
    w.paid = t if flag and paid(before) else np.inf
    w.coming = sorted((y for y in before if y[0] > t), key=lambda y: y[0])
    for i, sh in w.path:
        w.t = ent[i] + sh * DAY
        if w.t >= hi:
            break
        w.acc[0].send((i, sh, True))
    return w.ev


def life(n, arm, p, e="66", z=False):
    """all events of one history: now = today's plan; A = FundingPips from the first failure on; B = only while no payout has been asked for"""
    ev, gone, lo = G.first(n, p, e, z, {"now": never, "A": lambda t, ev, fail: fail, "B": lambda t, ev, fail: fail and not paid(ev)}[arm])
    ev = list(ev) + (plan_c(p, gone[0], ev, e, z) if gone else [])
    return sorted(ev, key=lambda y: y[0]), lo


def totals(ev, lo, budget=np.inf):
    """first-year money, day of the first payout (730 = none), own cash in the first year, money after two years"""
    d = np.array([(t - lo) // DAY for t, _ in ev])
    v = np.array([float(x) * (1.025 if x < 0 else 1.) for _, x in ev])
    s = np.cumsum(v)
    if len(z := np.flatnonzero(s < -budget)):
        d, v, s, ev = d[:z[0]], v[:z[0]], s[:z[0]], ev[:z[0]]
    k = next((i for i, (_, x) in enumerate(ev) if x > 0 and not isinstance(x, N.Back)), None)
    return v[d < 365].sum(), min(d[k], 730) if k is not None else 730, max(0., -s[d < 365].min()), v[d < 730].sum()


def job(j):
    n, arm, q, z, sd, e, m, budget = j
    return j, np.array([totals(*life(n, arm, p, e, z), budget) for p in T.paths_y(q, sd, m, WEEKS)], float)


def pool(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def line(x):
    return (f"first year {x[:, 0].mean():6,.0f} (typical {np.median(x[:, 0]):6,.0f}) | first payout day {np.median(x[:, 1]):3.0f}, average {x[:, 1].mean():5.1f}, by day {'/'.join(map(str, MARKS))}: "
            f"{'/'.join(f'{np.mean(x[:, 1] <= m):.0%}' for m in MARKS)} | own cash {x[:, 2].mean():4.0f} / {np.median(x[:, 2]):4.0f} / {np.percentile(x[:, 2], 95):5.0f} | below zero {np.mean(x[:, 0] < 0):5.1%} | two years {x[:, 3].mean():7,.0f}")


def worse(o, x):
    f = [("first-year average", x[:, 0].mean() >= o[:, 0].mean()), ("first-year typical", np.median(x[:, 0]) >= np.median(o[:, 0])), ("average day", x[:, 1].mean() <= o[:, 1].mean()),
         ("typical day", np.median(x[:, 1]) <= np.median(o[:, 1])), ("own cash average", x[:, 2].mean() <= o[:, 2].mean()), ("own cash typical", np.median(x[:, 2]) <= np.median(o[:, 2])),
         ("own cash bad case", np.percentile(x[:, 2], 95) <= np.percentile(o[:, 2], 95)), ("below zero", np.mean(x[:, 0] < 0) <= np.mean(o[:, 0] < 0)), ("two years", x[:, 3].mean() >= o[:, 3].mean())]
    f += [(f"paid by day {m}", np.mean(x[:, 1] <= m) >= np.mean(o[:, 1] <= m) - .01) for m in MARKS]
    return [k for k, ok in f if not ok]


def chk(j):
    kind, n, q = j
    same = lambda a, b: sorted((t, round(float(v), 6)) for t, v in a) == sorted((t, round(float(v), 6)) for t, v in b)
    ps = T.paths_y(q, 2740, 60, WEEKS)
    if kind == "never":
        k = dict(size=1.277, lk=.03) if n == G.FT else {}
        return j, sum(not same(G.X.run(n, p, **k)[0], G.first(n, p, "66", False, never)[0]) for p in ps), len(ps)
    F0, a0 = T.V[C.FP]                                                       # FundingPips -> FundingPips at the k-th failure, no reset discounts
    T.V[C.FP] = (F0, replace(a0, rs=0))
    bad = 0
    for p in ps:
        old, _, lo = G.first(G.FP, p, "66", False, never)
        for k in (1, 2, 3, 4):
            left = [k]

            def quit(t, ev, fail):
                left[0] -= fail
                return fail and left[0] == 0
            ev, gone, _ = G.first(G.FP, p, "66", False, quit)
            new = list(ev) + (plan_c(p, gone[0], ev, flag=kind == "hand") if gone else [])
            bad += not same(old, new)
    T.V[C.FP] = (F0, a0)
    return j, bad, 4 * len(ps)


if __name__ == "__main__":
    G = init()
    N, T, C = G.N, G.T, G.C
    names = [n for n in G.W if n != G.FP]
    if ARGS[0] == "check":
        J = [("never", n, q) for n in [G.FP] + names for q in N.POOLS] + [(k, G.FP, q) for k in ("hand", "no flag") for q in N.POOLS]
        with mp.get_context("fork").Pool(4) as P:
            for j, bad, m in P.imap(chk, J, chunksize=1):
                print(f"{ {'never': 'never leaving = today', 'hand': 'FundingPips handed over to FundingPips = plan C', 'no flag': 'the same with the payout flag dropped (must differ)'}[j[0]]:52s} {j[1]:26s} {j[2]}: {bad} of {m} differ")
    if ARGS[0] == "s1":
        sd = range(2741, 2745)
        r = pool([(n, a, "16-23", False, s, "66", 250, np.inf) for n in names for a in ("now", "A", "B") for s in sd])
        go = []
        for n in names:
            al = {a: np.concatenate([r[n, a, "16-23", False, s, "66", 250, np.inf] for s in sd]) for a in ("now", "A", "B")}
            o = al["now"]
            print(f"\n## {n}\n   now {line(o)}")
            for a in "AB":
                x = al[a]
                out = [k for k, b in (("first-year money", x[:, 0].mean() < .98 * o[:, 0].mean()), ("own cash", x[:, 2].mean() > 1.02 * o[:, 2].mean()), ("days", x[:, 1].mean() > o[:, 1].mean() + 2)) if b]
                go += [] if out else [f"{n}:{a}"]
                print(f"   {a:3s} {line(x)} | {x[:, 0].mean() / o[:, 0].mean() - 1:+.0%} | {'KILLED: ' + ', '.join(out) if out else 'goes on'}")
        print("\nGO|" + "|".join(go))
    if ARGS[0] == "s2":
        go, sd = [g.rsplit(":", 1) for g in " ".join(ARGS[1:]).split("|")], range(2751, 2755)
        J = [(n, a, q, z, s, e, 500, np.inf) for n, b in go for a in ("now", b) for q in N.POOLS for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad")) for s in sd]
        r = pool(J)
        for n, b in go:
            al = lambda a, q, z, e="66": np.concatenate([r[n, a, q, z, s, e, 500, np.inf] for s in sd])
            bad, gain = [], []
            print(f"\n## {n}, arm {b}")
            for q in N.POOLS:
                for z in (False, True):
                    o, x, k = al("now", q, z), al(b, q, z), f"{q} {'quick' if z else 'slow'}"
                    bad += [f"{k}: {w}" for w in worse(o, x)]
                    gain.append((x[:, 0].mean() / o[:, 0].mean() - 1, o[:, 1].mean() - x[:, 1].mean(), 1 - x[:, 2].mean() / o[:, 2].mean()))
                    print(f"   {k:11s} now {line(o)}\n   {'':11s} {b:3s} {line(x)}")
                for e in ("full", "bad"):
                    o, x = al("now", q, False, e), al(b, q, False, e)
                    bad += [f"{q} {e} edge: {w}" for w, v in (("first-year average", x[:, 0].mean() < o[:, 0].mean()), ("own cash average", x[:, 2].mean() > o[:, 2].mean())) if v]
                    print(f"   {q} {e:4s} edge: first year {o[:, 0].mean():,.0f} -> {x[:, 0].mean():,.0f}, own cash {o[:, 2].mean():.0f} -> {x[:, 2].mean():.0f}, average day {o[:, 1].mean():.0f} -> {x[:, 1].mean():.0f}")
            g = np.array(gain).min(axis=0)
            bad += [] if g[0] >= .05 or g[1] >= 5 or g[2] >= .05 else ["no real gain"]
            print(f"RESULT|{n}|{b}|{'FAIL' if bad else 'PASS'}|worst cell: first year {g[0]:+.0%}, {g[1]:+.0f} days sooner, own cash {-g[2]:+.0%}|{'; '.join(bad)}")
    if ARGS[0] == "two":                                                     # description only: exactly two tries of own money
        fee = {n: 84. if "FXIFY" in n else G.W[n][0].fee for n in names}
        J = {(n, a): (n, a, 1.025 * (2 * fee[n] if a == "now" else fee[n] + N.FEE2) + .5) for n in names for a in ("now", "B")}
        r = pool([(n, a, q, False, s, "66", 250, b) for (n, a, b) in J.values() for q in N.POOLS for s in range(2761, 2765)])
        for n in names:
            for a in ("now", "B"):
                x = {q: np.concatenate([r[n, a, q, False, s, "66", 250, J[n, a][2]] for s in range(2761, 2765)]) for q in N.POOLS}
                f = lambda g: " / ".join(g(x[q]) for q in N.POOLS)
                print(f"{n:26s} {'both tries there' if a == 'now' else 'second at FundingPips':22s} own money {J[n, a][2]:4.0f} | chance of a payout in the first year {f(lambda y: f'{np.mean(y[:, 1] < 365):.0%}')} | first year average {f(lambda y: f'{y[:, 0].mean():,.0f}')} | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.0%}')}")
    if ARGS[0] == "two2":                                                    # amendment 1: money for exactly two tries
        fee, sd = {n: 84. if "FXIFY" in n else G.W[n][0].fee for n in names}, range(2791, 2795)
        own = {(n, a): 1.025 * (2 * fee[n] if a == "now" else fee[n] + N.FEE2) for n in names for a in ("now", "B")}
        r = pool([(n, a, q, z, s, e, 500, own[n, a] + .5) for n in names for a in ("now", "B") for q in N.POOLS for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad")) for s in sd])
        for n in names:
            al = lambda a, q, z, e="66": np.concatenate([r[n, a, q, z, s, e, 500, own[n, a] + .5] for s in sd])
            bad = [] if own[n, "B"] <= own[n, "now"] else ["own money"]
            print(f"\n## {n}: own money ${own[n, 'now']:.0f} -> ${own[n, 'B']:.0f}")
            for q in N.POOLS:
                for z in (False, True):
                    o, x, k = al("now", q, z), al("B", q, z), f"{q} {'quick' if z else 'slow'}"
                    bad += [f"{k}: {w}" for w in worse(o, x) if w not in ("typical day", "own cash average", "own cash typical", "own cash bad case", "two years")]
                    for w, y in (("both there", o), ("2nd FundingPips", x)):
                        d = y[y[:, 1] < 730, 1]
                        print(f"   {k:11s} {w:15s} first year {y[:, 0].mean():6,.0f} (typical {np.median(y[:, 0]):6,.0f}) | below zero {np.mean(y[:, 0] < 0):4.0%} | paid by day {'/'.join(map(str, MARKS))}: {'/'.join(f'{np.mean(y[:, 1] <= m):.0%}' for m in MARKS)} | if paid, typical day {np.median(d):.0f}")
                for e in ("full", "bad"):
                    o, x = al("now", q, False, e), al("B", q, False, e)
                    bad += [f"{q} {e} edge: first-year average"] if x[:, 0].mean() < o[:, 0].mean() else []
                    print(f"   {q} {e:4s} edge: first year {o[:, 0].mean():,.0f} -> {x[:, 0].mean():,.0f}, paid within a year {np.mean(o[:, 1] < 365):.0%} -> {np.mean(x[:, 1] < 365):.0%}")
            print(f"RESULT|{n}|{'FAIL' if bad else 'PASS'}|{'; '.join(bad)}")
