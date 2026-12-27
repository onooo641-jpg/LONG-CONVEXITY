"""CFDBEST (docs/PREREG_CFDBEST_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdbest_20261226 check | s1 | s2 L,M"""
import inspect
import itertools
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, X, sub = C.N, C.X, C.sub
DAY, H = N.DAY, .001                                                        # balance step 0.1%
RK, TG = (0., .005, .008, .01, .012, .014, .0155, .017, .018), (2, 3, 4, 5, 6, 8)
ACT = [(0., 8)] + [(r, t) for r in RK[1:] for t in TG]
LO, HI = -.12, .16
GRID = np.round(np.arange(LO, HI + H / 2, H), 4)
OPT = [None]
LIM, CAPX = [.02], [None]                                                # daily limit, size cap (None = the plan's)


def outcomes():
    """[clean][action] -> (probabilities, net as a share of the account)"""
    p = N.load()
    T, r = p["t"]["66"], p["real"]
    d = r.day.astype(str).to_numpy()
    m = (d >= "2016-01-01") & (d < "2024-01-01")
    out, tops = [], []                                                       # tops: best open result, for the close at the pass level
    for clean in (0, 1):
        k = np.flatnonzero(m & ((np.asarray(p["eff"])[:len(d)] >= .5) == bool(clean)))
        Sx, PX, PT, MF = (np.asarray(T[c])[k] for c in ("S", "px", "pts", "mfe"))
        row, top = [], []
        for rk, t in ACT:
            u = np.minimum(rk / Sx, (CAPX[0] or V.levc) / PX)
            row.append(np.where(MF >= t * Sx, t * Sx, PT) * u - u * p["FRAC"] * PX)
            top.append(np.minimum(MF, t * Sx) * u - u * p["FRAC"] * PX)
        out.append(np.array(row))
        tops.append(np.array(top))
    share = np.mean(np.asarray(p["eff"])[:len(d)][m] >= .5)
    return out, (1 - share, share), tops


def tables():
    """transition tables, built once: (2, actions, balances, balances) plus the chance to fail and to pass"""
    O, w, top = outcomes()
    ng = len(GRID)
    R = {}
    for ph in ("c", "f"):
        P, fl, tp = np.zeros((2, len(ACT), ng, ng), np.float32), np.zeros((2, len(ACT), ng)), np.zeros((2, len(ACT), ng))
        for c, a in itertools.product((0, 1), range(len(ACT))):
            x = O[c][a]
            nb = GRID[:, None] + x[None, :]
            dead = (nb <= LO + 1e-9) | (x[None, :] <= -LIM[0] * (1 + np.minimum(GRID, 0))[:, None])
            win = ((nb >= .1205 - 1e-9) | (GRID[:, None] + top[c][a][None, :] >= .1205 - 1e-9)) & ~dead if ph == "c" else np.zeros_like(dead)
            fl[c, a], tp[c, a] = dead.mean(1), win.mean(1)
            g = np.clip((nb - LO) / H, 0, ng - 1 - 1e-9)
            k, live = g.astype(int), ~(dead | win) / x.size
            row = np.repeat(np.arange(ng), x.size) * ng
            P[c, a] = (np.bincount(row + k.ravel(), ((1 - g + k) * live).ravel(), ng * ng) + np.bincount(row + k.ravel() + 1, ((g - k) * live).ravel(), ng * ng)).reshape(ng, ng)
        R[ph] = (P, fl, tp)
    return R, w


def solve(L, M, wait=4, cyc=10):
    """-> policy arrays; time in calendar days"""
    (R, w), day, ng = TAB[0], 1.4, len(GRID)

    def best(ph, V_, fail, top=0.):
        P, fl, tp = R[ph]
        q = P @ V_.astype(np.float32) + fl * fail + tp * top
        return day + w[0] * q[0].min(0) + w[1] * q[1].min(0), q.argmin(1)

    pay = np.where(GRID >= .0102, -M * GRID * 100, 1e9)
    v0, Vc = 40., np.full(ng, 40.)
    F = [np.full(ng, 20.) for _ in range(cyc + 1)]
    for it in range(600):
        fail, pf = v0 + L * .9, []
        for t in range(cyc, -1, -1):
            v, k = best("f", F[min(t + 1, cyc)], fail)
            F[t] = np.minimum(pay, v) if t == cyc else v
            pf.append(k)
        Vc, pc = best("c", Vc, fail, wait * day + np.interp(0., GRID, F[0]))
        n = float(np.interp(0., GRID, Vc))
        if it > 60 and abs(n - v0) < 1e-4:
            break
        v0 = n
    return dict(c=pc, f=np.array(pf[::-1]), v=v0, it=it)


TAB = [None]


def act(funded, bal, K, clean, due, t0):
    o = OPT[0]
    b = int(np.clip(np.floor((bal / K - LO) / H + 1e-6), 1, len(GRID) - 1))
    if not funded:
        return ACT[o["c"][clean][b]]
    left = 10 if due is None else max(0, int(np.ceil((due - t0) / DAY * 5 / 7)))
    return ACT[o["f"][10 - min(left, 10)][clean][b]]


s = sub(inspect.getsource(N.run), "def run(", "def run_o(")
s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
s = sub(s, "            if bal - base >= (a.g2[2]", "            if not (OPT[0] and first_chain and t0 <= paid) and bal - base >= (a.g2[2]")
s = sub(s, '        if (a.cf if funded else a.cc) and p["eff"][i] < (a.cf if funded else a.cc):\n',
        '        on = OPT[0] and first_chain and t0 <= paid\n        if on:\n            ork, okt = act(funded, bal, K, int(p["eff"][i] >= .5), due, t0)\n'
        '        if (not ork) if on else (a.cf if funded else a.cc) and p["eff"][i] < (a.cf if funded else a.cc):\n')
s = sub(s, "        u = math.floor(min(rk * K", "        if on:\n            rk, lev = ork, CAPX[0] or a.levc\n        u = math.floor(min(rk * K")
s = sub(s, "        nw = p[", "        if on and mfe >= okt * S[i] * u:\n            net, mfe = okt * S[i] * u - cost, okt * S[i] * u\n        nw = p[")
N.__dict__.update(OPT=OPT, act=act, CAPX=CAPX)
SRC = s
exec(s, N.__dict__)


def job(j):
    g, z, e, q, sd = j
    OPT[0] = POL.get(g)
    return j, np.array([N.stats(N.run_o(p, C.ends(None, V, z), e)) for p in N.paths(q, sd)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


def one(g):
    return g, solve(*g)


def solves(gs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap(one, gs, chunksize=1))


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | first {np.nanmedian(o[:, 6]):4.0f} | request day mean {np.minimum(o[:, 7], 365).mean():4.0f}"


def policy(o):
    f = lambda a: "skip" if not ACT[a][0] else f"{ACT[a][0]:.2%}x{ACT[a][1]}"
    at = lambda b: int(round((b - LO) / H))
    return "challenge clean/messy " + ", ".join(f"{b:+.0%} {f(o['c'][1][at(b)])}/{f(o['c'][0][at(b)])}" for b in (-.08, -.05, -.02, 0, .03, .06, .09)) + " | funded day 1, day 9 at 0%, +2%: " + ", ".join(f(o["f"][t][1][at(b)]) + "/" + f(o["f"][t][0][at(b)]) for t in (0, 8) for b in (0, .02))


if __name__ == "__main__":
    C.R.load()
    V, POL = C.arms()[C.FP][1], {}
    if ARGS[0] == "check":
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                assert np.allclose(N.stats(C.World(p, None, V, "66", None).run()), N.stats(N.run_o(p, V, "66")), equal_nan=True)
        import time
        t = time.time()
        TAB[0] = tables()
        o = solve(0, 0)
        print("rule off equals the plan on 80 histories; one solution takes", round(time.time() - t), "s; expected days to the first request", round(o["v"], 1), "rounds", o["it"])
    if ARGS[0] == "fit":
        import pickle
        TAB[0] = tables()
        G = list(itertools.product((0, 3, 6, 10, 15), (0, 3, 6)))
        pickle.dump(solves(G), open(ARGS[1], "wb"))
    if ARGS[0] in ("s1", "s2"):
        import pickle
        POL = pickle.load(open(ARGS[1], "rb"))
    if ARGS[0] == "s1":
        r = many([(g, 0, "66", "16-23", x) for g in [None, *POL] for x in (1471, 1472)])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in (1471, 1472)])
        o, ok = al(None), []
        print("plan".ljust(12), show(o))
        for g in POL:
            w = al(g)
            bad = X.worse(o, w) + (["profit"] if w[:, 0].mean() < o[:, 0].mean() else [])
            print(f"L {g[0]} M {g[1]}".ljust(12), show(w), "|", f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {day(w) - day(o):+.1f} days", bad or "not worse")
            print("            ", "calculated value", round(POL[g]["v"], 1), policy(POL[g]))
            if not bad and day(w) - day(o) <= -3:
                ok.append((day(w), g))
        print("PICK", min(ok)[1] if ok else "none")
    if ARGS[0] == "s2":
        g, SS, fail = tuple(int(v) for v in ARGS[2].split(",")), range(1481, 1485), []
        r = many([(k, z, e, q, x) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for x in SS])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, z, e, q, x)] for x in SS]) for k in (None, g))
            gain, dd = w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o)
            bad = (X.worse(o, w) + (["profit"] if gain < 0 else []) + (["days"] if dd > -3 else [])) if e == "66" else ["profit"] if gain < -.01 else []
            fail += bad
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%} {dd:+.1f} days", bad or "ok")
        print(g, "FAIL" if fail else "PASS")
