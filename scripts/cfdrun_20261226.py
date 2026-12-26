"""CFDRUN (docs/PREREG_CFDRUN_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdrun_20261226 s0 | check | s1 | s2 c,y,er"""
import inspect
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, X, sub = C.N, C.X, C.sub
YS, SLIP = (1, 2, 3), .09
P, RULE = {}, [None]                                                        # y -> {row: (best level, exit level if the pass is not reached)}, in points


def walks():
    from ict import data as D
    b = D.load("1m", False)[["ts", "open", "high", "low", "close"]]
    tz = b.ts.dt.tz_convert("America/New_York")
    ts = b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    nm, ny = (tz.dt.hour * 60 + tz.dt.minute).to_numpy(), tz.dt.date.to_numpy()
    op, hi, lo, cl = (b[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    r = N._P["real"]
    ent, ex = (r[c].to_numpy().astype("datetime64[m]").astype("int64") for c in ("ent", "ex"))
    S, pts, fv, ad = (r[c].to_numpy(float) for c in ("S", "pts", "mfe", "mae"))
    P.update({y: {} for y in YS})
    for i in np.flatnonzero(pts > 7.9 * S):
        a, z = np.searchsorted(ts, (ent[i] + 1, ex[i] + 1))
        z = max(z, a + 1)
        o = op[a]
        up, dn = hi[a:z] - o, o - lo[a:z]
        d = 1 if abs(up.max() - fv[i]) + abs(dn.max() - ad[i]) <= abs(dn.max() - fv[i]) + abs(up.max() - ad[i]) else -1
        e = z
        while e < len(ts) and ny[e] == ny[a] and nm[e] <= 955:               # to the 15:55 bar, as the bot
            e += 1
        fav, adv = ((hi[a:e] - o), (lo[a:e] - o)) if d > 0 else ((o - lo[a:e]), (o - hi[a:e]))
        opn, cls = (op[a:e] - o) * d, (cl[a:e] - o) * d
        t = np.flatnonzero(fav >= 8 * S[i] - 1e-6)
        if not len(t):
            continue
        t = t[0]
        for y in YS:
            lev = (8 - y) * S[i]
            hit = np.flatnonzero(adv[t + 1:] <= lev)
            if cls[t] <= lev:                                               # came back inside the bar that touched 8 stops
                P[y][i] = (8 * S[i], lev - SLIP * S[i])
                continue
            j = t + 1 + hit[0] if len(hit) else None
            top = fav[t:j].max()
            P[y][i] = (top, (cls[-1] if j is None else min(lev, opn[j]) - SLIP * S[i]))


def runon(i, edge, u, need, cost, net, S):
    """the challenge trade when 8 stops do not pass"""
    c, y = RULE[0]
    w = P[y].get(i)
    if w is None:
        return net
    f = min(1., N._P["t"][edge]["pts"][i] / N._P["real"].pts.iat[i])
    level = (need + cost) / u / f
    if level > c * S:
        return net
    return need if w[0] >= level else u * w[1] * f - cost


N.__dict__["runon"] = runon
N.__dict__["RULE"] = RULE
s = sub(inspect.getsource(N.run), "def run(", "def run_x(")
if C.COSTLIM:
    s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
s = sub(s, "            if need > 0 and mfe >= need + cost:\n                net = need\n",
        "            if need > 0 and mfe >= need + cost:\n                net = need\n            elif need > 0 and net > 0 and RULE[0]:\n                net = runon(i, edge, u, need, cost, net, S[i])\n")
exec(s, N.__dict__)


def job(j):
    rule, er, z, e, q, s = j
    a = C.ends(None, V, z)
    a = replace(a, er=er or a.er)
    RULE[0] = rule
    return j, np.array([N.stats(N.run_x(p, a, e)) for p in N.paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%}"
name = lambda r, e: f"risk {100 * (e or V.er):.2f}% " + ("no run" if not r else f"run to {r[0]:g}, back {r[1]}")

if __name__ == "__main__":
    C.R.load()
    V = C.arms()[C.FP][1]
    walks()
    if ARGS[0] == "s0":
        r = N._P["real"]
        yr = np.array([int(str(d)[:4]) for d in r.day])
        sz = r.S.to_numpy(float)
        for lab, m in (("2015-23", yr < 2024), ("2024-26", yr >= 2024)):
            for y in YS:
                k = [i for i in P[y] if m[i]]
                g = np.array([P[y][i][0] / sz[i] - 8 for i in k])
                print(f"{lab} back {y}: {len(k)} trades reached 8 | add .25 {np.mean(g >= .25):.0%} .5 {np.mean(g >= .5):.0%} 1 {np.mean(g >= 1):.0%} 2 {np.mean(g >= 2):.0%} 4 {np.mean(g >= 4):.0%} | fair odds for .5: {y / (y + .5):.0%}, 1: {y / (y + 1):.0%}, 2: {y / (y + 2):.0%}, 4: {y / (y + 4):.0%}")
    if ARGS[0] == "check":                                                  # rule off = today's plan to the cent
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                w = C.World(p, None, V, "66", None).run()
                RULE[0] = None
                assert np.allclose(N.stats(w), N.stats(N.run_x(p, V, "66")), equal_nan=True)
        print("rule off equals the plan on 80 histories; challenge risk now", V.er, "size cap", V.levc)
    if ARGS[0] == "s1":
        G = [(r, e) for e in (0, .0175, .018) for r in [None] + [(c, y) for c in (10, 12, 99) for y in YS]]
        r = many([(g, e, 0, "66", "16-23", s) for g, e in G for s in (1411, 1412)])
        al = lambda g, e: np.concatenate([r[(g, e, 0, "66", "16-23", s)] for s in (1411, 1412)])
        o, ok = al(None, 0), []
        print("now".ljust(34), show(o))
        for g, e in G[1:]:
            w = al(g, e)
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(name(g, e).ljust(34), show(w), "|", f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {day(w) - day(o):+.1f} days", bad or "not worse", flush=True)
            if not bad and day(w) - day(o) <= -2:
                ok.append((day(w), -w[:, 0].mean(), g, e))
        print("PICK", min(ok)[2:] if ok else "none")
    if ARGS[0] == "s2":
        c, y, e = (float(v) for v in ARGS[1].split(","))
        g, SS, fail = (c, int(y)) if c else None, range(1421, 1425), []
        r = many([(k, h, z, ed, q, s) for k, h in ((None, 0), (g, e)) for z in (0, 1) for ed in ("66", "full", "bad") for q in N.POOLS for s in SS])
        for z in (0, 1):
            for q in N.POOLS:
                for ed in ("66", "full", "bad"):
                    o, w = (np.concatenate([r[(k, h, z, ed, q, s)] for s in SS]) for k, h in ((None, 0), (g, e)))
                    gain, dd = w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o)
                    bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["days"] if dd > -2 else [])) if ed == "66" else ["profit"] if gain < -.01 else []
                    fail += bad
                    print(q, ("slow", "quick")[z], ed.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} {dd:+.1f} days", bad or "ok", flush=True)
        print(name(g, e), "FAIL" if fail else "PASS")
