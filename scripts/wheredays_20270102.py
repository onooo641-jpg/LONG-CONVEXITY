"""WHEREDAYS (description, no market rule tested): which part of plan C's wait for the first payout is what, and how many days a lever could save at best
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.wheredays_20270102 parts | levers"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
DAY = 1440


def logged():
    E, N, x = Q.G.E, Q.N, Q.A.T.x
    x = E.sub(x, "                funded, bal, due, req_n = True, 0., None, 0\n", "                funded, bal, due, req_n = True, 0., None, 0\n                LOG.append(('pass', t1))\n")
    x = E.sub(x, "            W.failed(t1, fee)\n", "            W.failed(t1, fee)\n            LOG.append(('dead funded' if funded else 'dead challenge', t1))\n")
    N.__dict__["LOG"] = []
    exec(x, N.__dict__)


def one(p, z):
    """parts of the wait in calendar days for a history paid within a year, else None"""
    N, G = Q.N, Q.G
    N.LOG.clear()
    ev, _, lo = G.first(G.FP, p, "66", z, Q.A.never)
    log = sorted(N.LOG, key=lambda y: y[1])
    d, v = np.array([(t - lo) / DAY for t, _ in ev]), np.array([float(x) * (1.025 if x < 0 else 1.) for _, x in ev])
    if len(k := np.flatnonzero(np.cumsum(v) < -154.5)):
        d, v = d[:k[0]], v[:k[0]]
    i = next((i for i, x in enumerate(v) if x > 0), None)
    if i is None or d[i] > 365:
        return None
    w = d[i]
    ps = [(t - lo) / DAY for s, t in log if s == "pass" and (t - lo) / DAY < w]
    dead = [(s, (t - lo) / DAY) for s, t in log if s != "pass" and (t - lo) / DAY < w and (t - lo) / DAY < ps[-1]]
    start = dead[-1][1] if dead else 0.
    return start, ps[-1] - start, w - ps[-1], w, len(dead), sum(s == "dead funded" for s, _ in dead)


def job(j):
    q, z, s, k = j
    Q.use(*F.TAB["now", "66"])
    logged()
    return j, [one(p, z) for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS)]


def lever(j):
    """j = (name, changes of the plan, trade table change, market, quick, seed, histories)"""
    name, ch, tab, q, z, s, k = j
    t, f = F.TAB["now", "66"]
    if tab:
        kind, x = tab
        t = {c: list(v) for c, v in t.items()}
        if kind == "cost":                                                 # every trade x points better
            px = np.array(t["px"])
            for c, sg in (("pts", 1), ("mfe", 1), ("mae", -1)):
                t[c] = (np.array(t[c]) + sg * x * px / Q.PX0).tolist()
            t["mae"] = np.maximum(t["mae"], 0.).tolist()
        if kind == "edge":                                                 # winners x times as big
            p = np.array(t["pts"])
            t["pts"] = np.where(p > 0, p * x, p).tolist()
            t["mfe"] = np.maximum(t["mfe"], t["pts"]).tolist()
        if kind == "clean":                                                # a share x of the messy mornings trades like a clean one (drawn from the clean mornings of the same years)
            g, yr = np.random.default_rng(11), Q.OLD
            f = np.array(f, float).copy()
            for m in (yr, ~yr):
                messy, good = np.flatnonzero(m & (f <= 0)), np.flatnonzero(m & (f > 0))
                b = g.choice(messy, round(x * len(messy)), replace=False)
                a = g.choice(good, len(b))
                for c in t:
                    y = np.array(t[c])
                    y[b] = y[a] if c not in ("px",) else y[b]
                    t[c] = y.tolist()
                f[b] = 1.
    Q.use(t, np.asarray(f, float))
    G, N = Q.G, Q.N
    exec(Q.A.T.x if "src" not in ch else ch["src"](Q.A.T.x), N.__dict__)
    V, FP = G.T.V, G.C.FP
    a0 = V[FP]
    V[FP] = (a0[0], replace(a0[1], **{k_: v_ for k_, v_ in ch.items() if k_ != "src"}))
    r = np.array([Q.A.totals(*G.first(G.FP, p, "66", z, Q.A.never)[::2], 154.5) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)
    V[FP] = a0
    return (name, q, z, s), r


def target(x, t):
    """the challenge passes at t of the account instead of 12%"""
    E = Q.G.E
    x = E.sub(x, "            need = .1205 * K - bal\n", f"            need = {t + .0005} * K - bal\n")
    return E.sub(x, "            if bal >= .12 * K:\n", f"            if bal >= {t} * K:\n")


def clock(x, d):
    """d days instead of 14 in every payout cycle"""
    for a in ("due = None if a.cyc else (done + 14) * DAY + t0 % DAY", "due = (start_day - 1 + 14) * DAY"):
        assert a in x
        x = x.replace(a, a.replace("14", str(d)))
    return x


if __name__ == "__main__":
    if ARGS[0] == "parts":
        F.setup()
        J = [(q, z, s, 500) for q in Q.N.POOLS for z in (False, True) for s in (3161, 3162)]
        with mp.get_context("fork").Pool(4) as P:
            r = dict(P.imap_unordered(job, J, chunksize=1))
        for q in Q.N.POOLS:
            for z in (False, True):
                a = r[q, z, 3161, 500] + r[q, z, 3162, 500]
                x = np.array([y for y in a if y is not None])
                print(f"{q} {'quick' if z else 'slow'}: paid within a year {len(x) / len(a):.0%}, day of the money {np.median(x[:, 3]):.0f} (average {x[:, 3].mean():.0f})")
                for nm, m in (("first account pays", x[:, 4] == 0), ("second account pays", x[:, 4] > 0)):
                    y = x[m]
                    print(f"   {nm}: {m.mean():.0%} of them | day {np.median(y[:, 3]):.0f} = lost in the failed account {np.median(y[:, 0]):.0f} + challenge {np.median(y[:, 1]):.0f} + after the pass {np.median(y[:, 2]):.0f} "
                          f"(averages {y[:, 3].mean():.0f} = {y[:, 0].mean():.0f} + {y[:, 1].mean():.0f} + {y[:, 2].mean():.0f}; after the pass 10/25/50/75/90%: {'/'.join(f'{v:.0f}' for v in np.percentile(y[:, 2], [10, 25, 50, 75, 90]))})")
    if ARGS[0] == "levers":
        F.setup()
        L = [("today", {}, None), ("account opens next day", dict(wait=1), None), ("firm pays next day", dict(proc=1), None), ("money there next day", dict(arrive=1), None),
             ("7 days instead of 14", dict(src=lambda x: clock(x, 7)), None), ("no payout clock", dict(src=lambda x: clock(x, 1)), None),
             ("pass at 11%", dict(src=lambda x: target(x, .11)), None), ("pass at 10%", dict(src=lambda x: target(x, .10)), None), ("pass at 8%", dict(src=lambda x: target(x, .08)), None),
             ("1 point less cost", {}, ("cost", 1.)), ("2 points less cost", {}, ("cost", 2.)), ("wins 10% bigger", {}, ("edge", 1.1)),
             ("a tenth of the messy mornings usable", {}, ("clean", .1)), ("a quarter usable", {}, ("clean", .25)), ("half usable", {}, ("clean", .5))]
        k = int(ARGS[1]) if len(ARGS) > 1 else 250
        J = [(n, c, t, q, False, s, k) for n, c, t in L for q in Q.N.POOLS for s in (3163, 3164)]
        JOBS = J

        def go(i):
            return lever(JOBS[i])
        with mp.get_context("fork").Pool(4) as P:
            r = dict(P.imap_unordered(go, range(len(J)), chunksize=1))
        f = lambda y: (y[:, 0].mean(), np.mean(y[:, 1] < 366), np.median(y[y[:, 1] < 366, 1]), np.median(y[:, 1]), y[:, 2].mean())
        for n, _, _ in L:
            v = [f(np.concatenate([r[n, q, False, s] for s in (3163, 3164)])) for q in Q.N.POOLS]
            print(f"{n:38s} | first year {v[0][0]:5,.0f} / {v[1][0]:5,.0f} | paid {v[0][1]:.1%} / {v[1][1]:.1%} | typical day if paid {v[0][2]:3.0f} / {v[1][2]:3.0f} | middle of all {v[0][3]:3.0f} / {v[1][3]:3.0f} | own cash {v[0][4]:5.1f} / {v[1][4]:5.1f}")
