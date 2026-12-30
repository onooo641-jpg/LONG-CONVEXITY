"""NEXTTRY2 (docs/PREREG_NEXTTRY2_20261230.md): every pair of firms: X until it fails before any payout, then Y
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nexttry2_20261230 check | s1 | s2 "X>Y|X>Y" """
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np

import scripts.nexttry_20261230 as A
from scripts.simready import init

ARGS = sys.argv[1:]
DAY = 1440


def ready():
    global G, N, T, C, R, FP
    G = init()
    N, T, C, R, FP = G.N, G.T, G.C, G.R, G.FP
    A.G, A.N, A.T, A.C = G, N, T, C
    s = G.E.sub(G.s, "def run_q(", "def run_h(")                             # the general simulator, started at minute at0 with the events so far
    s = G.E.sub(s, "ever0=False, quit=None):", "ever0=False, quit=None, ev0=(), at0=None):")
    s = G.E.sub(s, "ev, reqs = [(lo, -F.fee)], []", "ev, reqs = [*ev0, (lo if at0 is None else at0, -F.fee)], []")
    exec(s, R.__dict__)


def begin(n, p, e, z, quit, ev0=(), t=None, plain=False):
    """today's plan at n, from the start or from minute t on with the events so far -> events, when it was left"""
    if n == FP:
        return G.first(FP, p, e, z, quit)[:2] if t is None else (list(ev0) + A.plan_c(p, t, ev0, e, z), None)
    F, a, kw, plan, mid = G.W[n]
    l, c = G.E.PASS.get(n, (None, 0.))
    k = dict(size=12770., lk=.03) if n == G.FT else {}
    k |= dict(reset=0.) if plain else {}
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    f = lambda v: G.X.firm(v, wk=0, brk=False, lo=.002, **{"size": v.size, "lk": 0., **k})
    y = lambda v: v and (f(v[0]), q(v[1]), v[2])
    if t is not None:
        ent = N._P["ent"]
        p = [(i, sh) for i, sh in p if ent[i] + sh * DAY > t]
    return R.run_h(p, f(F), q(a), e, G=plan, later=y(G.L[n][l]) if l else None, cushion=c, mid=y(mid), quit=quit, ev0=ev0, at0=t, ever0=A.paid(ev0), **kw)[:2]


def life(x, y, p, e="66", z=False, plain=False, keep=True):
    lo = int(np.datetime64(N._P["LO"], "m").astype("int64"))
    ev, gone = begin(x, p, e, z, A.never if y is None else lambda t, ev, fail: fail and not A.paid(ev), plain=plain)
    if gone:
        new, _ = begin(y, p, e, z, A.never, list(ev) if keep else (), gone[0], plain)
        ev = new if keep else list(ev) + list(new)
    return sorted(ev, key=lambda v: v[0]), lo


def job(j):
    x, y, q, z, sd, e, m = j
    return j, np.array([A.totals(*life(x, y, p, e, z), 154.5 if x == FP else np.inf) for p in T.paths_y(q, sd, m, A.WEEKS)], float)


def pool(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def chk(j):
    n, q, keep = j
    same = lambda a, b: sorted((t, round(float(v), 6)) for t, v in a) == sorted((t, round(float(v), 6)) for t, v in b)
    ps = T.paths_y(q, 2770, 120, A.WEEKS)
    old = T.V[C.FP]
    T.V[C.FP] = (old[0], replace(old[1], rs=0))
    bad = sum(not same(life(n, None, p, plain=True)[0], life(n, n, p, plain=True, keep=keep)[0]) for p in ps)
    T.V[C.FP] = old
    return j, bad, len(ps)


if __name__ == "__main__":
    ready()
    names = [FP] + [n for n in G.W if n != FP]
    if ARGS[0] == "check":
        with mp.get_context("fork").Pool(4) as P:
            for (n, q, keep), bad, m in P.imap(chk, [(n, q, k) for k in (True, False) for n in names for q in N.POOLS], chunksize=1):
                print(f"{'handed over to itself = today' if keep else 'the same, earlier fees forgotten':34s} {n:26s} {q}: {bad} of {m} differ")
    if ARGS[0] == "s1":
        sd, go = range(2771, 2775), []
        r = pool([(x, y, "16-23", False, s, "66", 250) for x in names for y in [None] + [n for n in names if n != x] for s in sd])
        for x in names:
            al = lambda y: np.concatenate([r[x, y, "16-23", False, s, "66", 250] for s in sd])
            o, ok = al(None), []
            f = lambda v: f"{v[:, 0].mean():6,.0f} | {v[:, 1].mean():4.0f} | {v[:, 2].mean():4.0f} | {np.mean(v[:, 0] < 0):4.0%} | {np.mean(v[:, 1] < 365):4.0%}"
            print(f"\n## first {x}{' (inside $154)' if x == FP else ''}\n   {'next':26s} first year | average day | own cash | below zero | paid within a year\n   {'as today':26s} {f(o)}")
            u = al(FP) if x in (G.BF, G.WS, G.BR, G.FT) else None
            for y in names:
                if y == x:
                    continue
                v = al(y)
                out = [k for k, b in (("money", v[:, 0].mean() < .98 * o[:, 0].mean()), ("days", v[:, 1].mean() > o[:, 1].mean() + 2), ("own cash", v[:, 2].mean() > 1.02 * o[:, 2].mean())) if b]
                if u is not None and y != FP and not out:
                    out = [k for k, b in (("not 5% above FundingPips", v[:, 0].mean() < 1.05 * u[:, 0].mean()), ("own cash above FundingPips", v[:, 2].mean() > u[:, 2].mean()), ("days above FundingPips", v[:, 1].mean() > u[:, 1].mean())) if b]
                ok += [] if out or u is not None and y == FP else [(v[:, 0].mean(), y)]
                print(f"   {y:26s} {f(v)} | {'out: ' + ', '.join(out) if out else 'already passed' if u is not None and y == FP else 'survives'}")
            go += [f"{x}>{max(ok)[1]}"] if ok else []
        print("\nGO|" + "|".join(go))
    if ARGS[0] == "s2":
        sd = range(2781, 2785)
        for x, y in (g.split(">") for g in " ".join(ARGS[1:]).split("|")):
            known = x in (G.BF, G.WS, G.BR, G.FT)
            r = pool([(x, w, q, z, s, e, 500) for w in [None, y] + [FP] * known for q in N.POOLS for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad")) for s in sd])
            al = lambda w, q, z, e="66": np.concatenate([r[x, w, q, z, s, e, 500] for s in sd])
            bad, gain = [], []
            print(f"\n## first {x}, next {y}")
            for q in N.POOLS:
                for z in (False, True):
                    o, v, k = al(None, q, z), al(y, q, z), f"{q} {'quick' if z else 'slow'}"
                    bad += [f"{k}: {w}" for w in A.worse(o, v)]
                    gain.append((v[:, 0].mean() / o[:, 0].mean() - 1, o[:, 1].mean() - v[:, 1].mean(), 1 - v[:, 2].mean() / o[:, 2].mean()))
                    print(f"   {k:11s} today {A.line(o)}\n   {'':11s} pair  {A.line(v)}")
                    if known:
                        u = al(FP, q, z)
                        bad += [f"{k}: {w} (against FundingPips next)" for w, b in (("first year", v[:, 0].mean() < 1.05 * u[:, 0].mean()), ("days", v[:, 1].mean() > u[:, 1].mean()), ("own cash", v[:, 2].mean() > u[:, 2].mean())) if b]
                for e in ("full", "bad"):
                    o, v = al(None, q, False, e), al(y, q, False, e)
                    bad += [f"{q} {e} edge: {w}" for w, b in (("first-year average", v[:, 0].mean() < o[:, 0].mean()), ("own cash average", v[:, 2].mean() > o[:, 2].mean())) if b]
                    print(f"   {q} {e:4s} edge: first year {o[:, 0].mean():,.0f} -> {v[:, 0].mean():,.0f}, own cash {o[:, 2].mean():.0f} -> {v[:, 2].mean():.0f}, average day {o[:, 1].mean():.0f} -> {v[:, 1].mean():.0f}")
            g = np.array(gain).min(axis=0)
            bad += [] if g[0] >= .05 or g[1] >= 5 or g[2] >= .05 else ["no real gain"]
            print(f"RESULT|{x}>{y}|{'FAIL' if bad else 'PASS'}|worst cell: first year {g[0]:+.0%}, {g[1]:+.0f} days sooner, own cash {-g[2]:+.0%}|{'; '.join(bad)}")
