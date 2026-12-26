"""CFDDROP (docs/PREREG_CFDDROP_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfddrop_20261226 check | a1 | a2 D,mode | b"""
import inspect
import itertools
import math
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, X, sub = C.N, C.X, C.sub
DAY = N.DAY
DROP = [None]                                                               # (D, mode)

s = sub(inspect.getsource(N.run), "def run(", "def run_d(")
if C.COSTLIM:
    s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
s = sub(s, "        if dead or (bal", "        drop = DROP[0] and not funded and not dead and bal + net <= -DROP[0][0] * K and (DROP[0][1] == 'always' or t1 < paid)\n        if drop or dead or (bal")
s = sub(s, "            if a.rs and three == three0", "            if drop:\n                isreset = False\n            elif a.rs and three == three0")
N.__dict__["DROP"] = DROP
exec(s, N.__dict__)


def job(j):
    g, z, e, q, sd = j
    DROP[0] = g
    a = C.ends(None, V, z)
    return j, np.array([N.stats(N.run_d(p, a, e)) for p in N.paths(q, sd)])


#        price, loss, trailing, notional, split, cycle days, winning days, concentration, smallest request $, news
INST = {"Finotive Instant 10K": (10000, 500, .07, 0, 30, .75, 7, 0, .6, 100, 0),
        "Finotive Instant 5K": (5000, 275, .07, 0, 40, .75, 7, 0, .6, 50, 0),
        "Finotive Instant 2.5K": (2500, 150, .07, 0, 50, .75, 7, 0, .6, 25, 0),
        "Blueberry Instant Elite 10K": (10000, 400, .10, 1, 10, .8, 14, 5, 0, 100, 1)}


def inst(path, prod, rk, tgt, ask, z=0, edge="66"):
    K, fee, loss, trail, lev, split, cyc, wdays, conc, least, news = INST[prod]
    p = N.load()
    T, ent, ex = p["t"][edge], p["ent"], p["ex"]
    Sx, PX, PTS, MAE, MFE = (T[c] for c in ("S", "px", "pts", "mae", "mfe"))
    lo, hi = (int(np.datetime64(x, "m").astype("int64")) for x in (p["LO"], p["HI"]))
    proc, arrive = (1, 2) if z else (3, 5)
    ev, req = [(lo, -fee)], []
    bal, floor, start, wins, best, nd, last = 0., -loss * K, N.wd_add(lo // DAY, 2) + 1, 0., 0., 0, None
    for i, sh in path:
        t0 = ent[i] + sh * DAY
        day = t0 // DAY
        if t0 < lo or t0 >= hi or day < start:
            continue
        if last is None:
            last = day - (cyc if not wdays else 0)                          # Finotive: first request on demand
        u = min(rk * K / Sx[i], lev * K / PX[i])
        cost = u * p["FRAC"] * PX[i]
        hit = MFE[i] >= tgt * Sx[i]
        net = u * (tgt * Sx[i] if hit else PTS[i]) - cost
        if news and net > 0 and p["cal"][i]:
            net = 0.
        t1 = ex[i] + sh * DAY
        if trail:
            top = bal + u * min(MFE[i], tgt * Sx[i]) - cost if net > 0 else bal
            floor = max(floor, min(0., top - loss * K))
        if bal - u * MAE[i] - cost <= floor or bal + net <= floor:
            ev.append((t1, -fee))
            bal, floor, start, wins, best, nd, last = 0., -loss * K, N.wd_add(day, 2) + 1, 0., 0., 0, None
            continue
        bal += net
        if net > 0:
            wins += net
            best = max(best, net)
            nd += net >= .005 * K
        if bal >= max(ask * K, least) and day - last >= cyc and nd >= wdays and (not conc or best < conc * wins):
            req.append(t1)
            done = N.wd_add(day, proc)
            w = N.wd_add(done, arrive) * DAY + 720
            if w < hi:
                ev.append((w, split * bal - 25 * (split * bal < 500)))
            bal, wins, best, nd, last, start = 0., 0., 0., 0, day, done + 1
            floor = 0. if trail and floor >= 0 else floor
            if trail and floor >= 0:                                        # nothing left above the locked limit: the account is used up
                ev.append((t1, -fee))
                floor, last, start = -loss * K, None, N.wd_add(day, 2) + 1
    ev.sort(key=lambda x: x[0])
    return ev, req, lo


def ijob(j):
    prod, rk, tgt, ask, q, sd = j
    return j, np.array([N.stats(inst(p, prod, rk, tgt, ask)) for p in N.paths(q, sd)])


def many(f, jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, jobs, chunksize=1))


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%}"

if __name__ == "__main__":
    C.R.load()
    V = C.arms()[C.FP][1]
    if ARGS[0] == "check":
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                DROP[0] = None
                assert np.allclose(N.stats(C.World(p, None, V, "66", None).run()), N.stats(N.run_d(p, V, "66")), equal_nan=True)
        print("no drop equals the plan on 80 histories")
    if ARGS[0] == "a1":
        G = [(d, m) for m in ("first", "always") for d in (.015, .03, .045, .06, .08, .10)]
        r = many(job, [(g, 0, "66", "16-23", x) for g in [None] + G for x in (1431, 1432)])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in (1431, 1432)])
        o, ok = al(None), []
        print("now".ljust(22), show(o))
        for g in G:
            w = al(g)
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(f"drop at -{g[0]:.1%} {g[1]}".ljust(22), show(w), "|", f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {day(w) - day(o):+.1f} days", bad or "not worse")
            if not bad and day(w) - day(o) <= -3:
                ok.append((day(w), g))
        print("PICK", min(ok)[1] if ok else "none")
    if ARGS[0] == "a2":
        d, m = ARGS[1].split(",")
        g, SS, fail = (float(d), m), range(1441, 1445), []
        r = many(job, [(k, z, e, q, x) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for x in SS])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, z, e, q, x)] for x in SS]) for k in (None, g))
            gain, dd = w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o)
            bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["days"] if dd > -3 else [])) if e == "66" else ["profit"] if gain < -.01 else []
            fail += bad
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} {dd:+.1f} days", bad or "ok")
        print(g, "FAIL" if fail else "PASS")
    if ARGS[0] == "b":
        G = [(n, rk, t, m) for n in INST for rk in (.007, .01, .0135) for t in (2, 3, 4, 6, 8) for m in (.01, .03, .05)]
        r = many(ijob, [(*g, q, 1451) for g in G for q in N.POOLS])
        f = many(job, [(None, 0, "66", q, 1451) for q in N.POOLS])
        for q in N.POOLS:
            o = f[(None, 0, "66", q, 1451)]
            print(f"\n{q} FundingPips 10K now".ljust(60), show(o))
            for n in INST:
                gs = [g for g in G if g[0] == n]
                fast, rich = min(gs, key=lambda g: day(r[(*g, q, 1451)])), max(gs, key=lambda g: r[(*g, q, 1451)][:, 0].mean())
                for lab, g in (("fastest", fast), ("most profit", rich)):
                    print(f"{n} {lab}: {g[1]:.2%} to {g[2]}x, from {g[3]:.0%}".ljust(59), show(r[(*g, q, 1451)]))
        ok = [g for g in G if all(day(w) < day(o) and w[:, 0].mean() >= o[:, 0].mean() and N.med(w[:, 3]) <= N.med(o[:, 3]) and N.med(w[:, 3], .95) <= N.med(o[:, 3], .95)
                                  for q in N.POOLS for w, o in [(r[(*g, q, 1451)], f[(None, 0, "66", q, 1451)])])]
        print("\nPASS", ok or "none")
