"""CFDAFTER (docs/PREREG_CFDAFTER_20261227.md): COSTLIM=1 uv run python -u -m scripts.cfdafter_20261227 check | fit | s1 | s2 ARM"""
import inspect
import itertools
import multiprocessing as mp
import pickle
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, X, sub = C.N, C.X, C.sub
DAY, H, K = N.DAY, .001, 10000.
TG = (2, 3, 4, 5, 6, 8)
LO, HI = -.12, .16
GRID = np.round(np.arange(LO, HI + H / 2, H), 4)
NG, CYC = len(GRID), 10
SIZES = {2: (.005, .008, .011, .014, .0155, .0165, .017), 3: (.008, .012, .016, .02, .024)}
ACT = {v: [(0., 8)] + [(r, t) for r in SIZES[v] for t in TG] for v in (2, 3)}
LOWCAP = {("R110", 2): .011, ("R140", 2): .014, ("R110", 3): .02, ("R140", 3): .024}
FEE = {2: 77., 3: 111.}
PK = "/tmp/claude-0/s/310140017339/scratchpad/cfdafter.pkl"
OPT = [None]                                                                # (policies {version: policy}, fees ahead needed)


def levs(ver, funded):
    return N._P["cap"] if funded else 40 / 3 if ver == 3 else V.levc


def tables(ver):
    p = N.load()
    T, r = p["t"]["66"], p["real"]
    d = r.day.astype(str).to_numpy()
    m = (d >= "2016-01-01") & (d < "2024-01-01")
    ef = np.asarray(p["eff"])[:len(d)] >= .5
    lim, R = {2: .02, 3: .03}[ver], {}
    for ph in ("c", "f"):
        A = ACT[ver]
        P, fl, tp = np.zeros((2, len(A), NG, NG), np.float32), np.zeros((2, len(A), NG)), np.zeros((2, len(A), NG))
        for c in (0, 1):
            k = np.flatnonzero(m & (ef == bool(c)))
            Sx, PX, PT, MF, MA = (np.asarray(T[n])[k] for n in ("S", "px", "pts", "mfe", "mae"))
            for a, (rk, t) in enumerate(A):
                u = np.minimum(rk / Sx, levs(ver, ph == "f") / PX)
                cost = u * p["FRAC"] * PX
                hit = MF >= t * Sx
                x = np.where(hit, t * Sx, PT) * u - cost
                worst = np.maximum(-x, np.where(hit, 0., MA * u + cost))
                nb = GRID[:, None] + x[None, :]
                dead = (GRID[:, None] - worst[None, :] <= LO + 1e-9) | (worst[None, :] >= lim * (1 + GRID)[:, None])
                win = ((nb >= .1205 - 1e-9) | (GRID[:, None] + (np.minimum(MF, t * Sx) * u - cost)[None, :] >= .1205 - 1e-9)) & ~dead if ph == "c" else np.zeros_like(dead)
                fl[c, a], tp[c, a] = dead.mean(1), win.mean(1)
                g = np.clip((nb - LO) / H, 0, NG - 1 - 1e-9)
                j, live = g.astype(int), ~(dead | win) / x.size
                row = np.repeat(np.arange(NG), x.size) * NG
                P[c, a] = (np.bincount(row + j.ravel(), ((1 - g + j) * live).ravel(), NG * NG) + np.bincount(row + j.ravel() + 1, ((g - j) * live).ravel(), NG * NG)).reshape(NG, NG)
        R[ph] = (P, fl, tp)
    s = np.mean(ef[m])
    return R, (1 - s, s)


def allowed(arm, ver, funded):
    """(clean, action, balance) that the arm may use"""
    A = ACT[ver]
    ok = np.ones((2, len(A), NG), bool)
    rk, tg = np.array([a[0] for a in A]), np.array([a[1] for a in A])
    if arm == "now":                                                        # today's plan after 4 fees ahead, for the comparison inside the calculation
        ok[:] = False
        r = .014 if ver == 2 else .024
        e = .017 if ver == 2 else .024
        for c in (0, 1):
            if funded:
                go = GRID < (.03 if ver == 2 else .12)
                ok[c][0] = ~go if c else True
                if c:
                    ok[c][(rk == r) & (tg == 8)] = go
            else:
                ok[c][(rk == e) & (tg == 8)] = True
        return ok
    if funded and ver == 2:
        ok[:, rk > .0165] = False
    if arm != "U":
        ok[np.ix_((0, 1), rk > LOWCAP[(arm, ver)], GRID < -1e-9)] = False
    return ok


def solve(arm, ver):
    (R, w), day = TAB[ver], 1.4
    ma = {ph: np.where(allowed(arm, ver, ph == "f"), 0., -1e9) for ph in "cf"}
    can = GRID >= .0102

    def best(ph, V_, fail, rho, top=0.):
        P, fl, tp = R[ph]
        q = P @ V_.astype(np.float32) + fl * fail + tp * top + ma[ph]
        return -rho * day + w[0] * q[0].max(0) + w[1] * q[1].max(0), q.argmax(1)

    Vc, F = np.zeros(NG), [np.zeros(NG) for _ in range(CYC + 1)]

    def value(rho):
        nonlocal Vc, F
        last = 0.
        for it in range(1500):
            pf = []
            back = float(np.interp(0., GRID, F[0]))
            pay = .8 * GRID * K + back - rho * 3 * day
            for t in range(CYC, -1, -1):
                v, k = best("f", F[min(t + 1, CYC)], -FEE[ver] * .93, rho)
                F[t] = np.where(can, pay, v) if t == CYC else v
                pf.append(k)
            for _ in range(3):
                Vc, pc = best("c", Vc, -FEE[ver] * .9, rho, -rho * 4 * day + float(np.interp(0., GRID, F[0])))
            n = float(np.interp(0., GRID, Vc)) + float(np.interp(0., GRID, F[0]))
            if it > 20 and abs(n - last) < 1e-3:
                break
            last = n
        return float(np.interp(0., GRID, Vc)), dict(c=pc, f=np.array(pf[::-1]))

    lo, hi = 0., 60.
    for _ in range(11):                                                     # dollars a day at which a fresh start is worth nothing
        mid = (lo + hi) / 2
        v, pol = value(mid)
        lo, hi = (mid, hi) if v > 0 else (lo, mid)
    return (arm, ver), dict(rho=(lo + hi) / 2, **pol)


TAB = {}


def act(ver, funded, bal, clean, due, t0):
    o = OPT[0][0][ver]
    b = int(np.clip(np.floor((bal / K - LO) / H + 1e-6), 1, NG - 1))
    if not funded:
        return ACT[ver][o["c"][clean][b]]
    left = CYC if due is None else max(0, int(np.ceil((due - t0) / DAY * 5 / 7)))
    return ACT[ver][o["f"][CYC - min(left, CYC)][clean][b]]


def isnew(three, pot, t0, paid):
    return OPT[0] is not None and t0 > paid and (3 if three else 2) in OPT[0][0] and pot >= OPT[0][1] * N.FEE2


s = sub(inspect.getsource(N.run), "def run(", "def run_a(")
if C.COSTLIM:
    s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
s = sub(s, "            if bal - base >= (a.g2[2]", "            if not isnew(three, pot, t0, paid) and bal - base >= (a.g2[2]")
s = sub(s, '        if (a.cf if funded else a.cc) and p["eff"][i] < (a.cf if funded else a.cc):\n',
        '        on = isnew(three, pot, t0, paid)\n        if on:\n            ork, okt = act(3 if three else 2, funded, bal, int(p["eff"][i] >= .5), due, t0)\n'
        '        if (not ork) if on else (a.cf if funded else a.cc) and p["eff"][i] < (a.cf if funded else a.cc):\n')
s = sub(s, "        u = math.floor(min(rk * K", "        if on:\n            rk, lev = ork, cap if funded else (40 / 3 if three else a.levc)\n        u = math.floor(min(rk * K")
s = sub(s, "net = u * PTS[i] * (1 + nw) - cost", "net = (net + cost) * (1 + nw) - cost")
s = sub(s, "        nw = p[", "        if on and MFE[i] >= okt * S[i]:\n            net, mfe, mae = okt * S[i] * u - cost, okt * S[i] * u, min(mae, S[i] * u + cost)\n        nw = p[")
N.__dict__.update(isnew=isnew, act=act)
exec(s, N.__dict__)


def job(j):
    g, z, e, q, sd = j
    OPT[0] = None if g is None else ({v: POL[(g[0], v)] for v in ((2, 3) if g[2] == "both" else (2,))}, g[1])
    return j, np.array([N.stats(N.run_a(p, C.ends(None, V, z), e)) for p in N.paths(q, sd)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} mean {o[:, 3].mean():4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | fees/yr {o[:, 5].mean():5,.0f}"


def policy(o, ver):
    f = lambda a: "skip" if not ACT[ver][a][0] else f"{ACT[ver][a][0]:.2%}x{ACT[ver][a][1]}"
    at = lambda b: int(round((b - LO) / H))
    r = ["challenge clean/messy " + ", ".join(f"{b:+.0%} {f(o['c'][1][at(b)])}/{f(o['c'][0][at(b)])}" for b in (-.09, -.06, -.03, 0, .03, .06, .09))]
    for t in (0, 5, 9):
        r.append(f"funded, {CYC - t} days left " + ", ".join(f"{b:+.0%} {f(o['f'][t][1][at(b)])}/{f(o['f'][t][0][at(b)])}" for b in (-.09, -.06, -.03, 0, .01, .02, .03, .05, .08, .12)))
    return "\n     ".join(r)


def fit1(j):
    return solve(*j)


ARMS = [(a, g, v) for a in ("U", "R110", "R140") for g in (-99, 4) for v in ("both", "77")]
if __name__ == "__main__":
    C.R.load()
    V, POL = C.arms()[C.FP][1], {}
    if ARGS[0] == "check":
        for q in N.POOLS:
            for p in N.paths(q, 1, 40):
                assert np.allclose(N.stats(C.World(p, None, V, "66", None).run()), N.stats(N.run_a(p, V, "66")), equal_nan=True)
        print("rule off equals the plan on 80 histories")
    if ARGS[0] == "fit":
        for v in (2, 3):
            TAB[v] = tables(v)
        with mp.get_context("fork").Pool(4) as p:
            POL = dict(p.imap_unordered(fit1, [(a, v) for v in (2, 3) for a in ("now", "U", "R110", "R140")], chunksize=1))
        pickle.dump(POL, open(PK, "wb"))
        for v in (2, 3):
            z = POL[("now", v)]["rho"]
            for a in ("now", "U", "R110", "R140"):
                o = POL[(a, v)]
                print(f"${FEE[v]:.0f} version {a:5s} {o['rho']:.2f} dollars a day ({o['rho'] / z - 1:+.1%})")
                if a != "now":
                    print("    ", policy(o, v))
    if ARGS[0] in ("s1", "s2"):
        POL = pickle.load(open(PK, "rb"))
    if ARGS[0] == "s1":
        r = many([(g, 0, "66", "16-23", x) for g in [None, *ARMS] for x in (1501, 1502)])
        al = lambda g: np.concatenate([r[(g, 0, "66", "16-23", x)] for x in (1501, 1502)])
        o, ok = al(None), []
        print("plan".ljust(18), show(o))
        for g in ARMS:
            w = al(g)
            gain = w[:, 0].mean() / o[:, 0].mean() - 1
            bad = X.worse(o, w) + (["profit"] if gain < .05 else [])
            print(f"{g[0]} {'first payout' if g[1] < 0 else '4 fees'} {g[2]}".ljust(24), show(w), "|", f"{gain:+.1%}", bad or "ok", "(bound only)" if g[0] == "U" else "")
            if not bad and g[0] != "U":
                ok.append((gain, g))
        print("PICK", ",".join(map(str, max(ok)[1])) if ok else "none")
    if ARGS[0] == "s2":
        a, g, v = ARGS[1].split(",")
        g, SS, fail = (a, int(g), v), range(1511, 1515), []
        r = many([(k, z, e, q, x) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for x in SS])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, z, e, q, x)] for x in SS]) for k in (None, g))
            gain = w[:, 0].mean() / o[:, 0].mean() - 1
            bad = X.worse(o, w) + (["profit"] if gain < .03 else []) if e == "66" else ["profit"] if gain < -.01 else []
            fail += bad
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {gain:+.1%}", bad or "ok")
        print(g, "FAIL" if fail else "PASS")
