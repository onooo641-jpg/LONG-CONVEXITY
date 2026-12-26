"""CFDADD (docs/PREREG_CFDADD_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdadd_20261226 s0 | check | s1 [firms] | s2 "firm:phase:arm,..." """
import inspect
import math
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N, X, FP, sub = C.R, C.N, C.X, C.FP, C.sub
ARMS = [(x, s, k) for x in (1, 2, 3) for s in (.5, 1.) for k in ({0, x - 1})]          # add at x stops, size s, common stop at k stops
NOW = {}                                                                                # phase (0 challenge, 1 funded) -> arm
PATH = {}


def walks():
    """per trade: for every arm the raw points (triggered, stopped after it, worst before the add, best until the common stop, worst after the add)"""
    from ict import data as D
    b = D.load("1m", False)[["ts", "open", "high", "low"]]
    ts = b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    op, hi, lo = (b[c].to_numpy(float) for c in ("open", "high", "low"))
    r = N._P["real"]
    ent, ex = (r[c].to_numpy().astype("datetime64[m]").astype("int64") for c in ("ent", "ex"))
    fv, ad, S = (r[c].to_numpy(float) for c in ("mfe", "mae", "S"))
    out = {k: [None] * len(r) for k in ARMS}
    for i in range(len(r)):
        a, z = np.searchsorted(ts, (ent[i] + 1, ex[i] + 1))
        z = max(z, a + 1)
        o = op[a]
        up, dn = hi[a:z] - o, o - lo[a:z]
        d = 1 if abs(up.max() - fv[i]) + abs(dn.max() - ad[i]) <= abs(dn.max() - fv[i]) + abs(up.max() - ad[i]) else -1
        fav, adv = (up, -dn) if d > 0 else (dn, -up)                                    # best and worst price of each bar, in points of profit
        gap = (op[a:z] - o) * d
        for x, s, k in ARMS:
            t = np.flatnonzero(fav >= x * S[i])
            if not len(t):
                continue
            t = t[0]
            px = max(x * S[i], gap[t])
            back = np.flatnonzero(adv[t:] <= k * S[i])
            j = t + back[0] if len(back) else None
            best = max(px, fav[t:(j if j is not None else None)].max() if j is None or j > t else px)
            leave = None if j is None else min(k * S[i], gap[j]) if j > t else k * S[i]
            out[x, s, k][i] = (px, leave, max(0., -adv[:t].min()) if t else 0., best, adv[t:].min() if j is None else leave)
    return out


def setup():
    p = R.load()
    PATH.update(walks())
    S, raw = p["real"].S.to_numpy(float), p["real"]
    p["add"] = {}
    for e, T in p["t"].items():
        pts, mfe = np.array(T["pts"]), np.array(T["mfe"])
        lose = pts < 0
        slip = float(np.mean(-pts[lose & (pts < -.9 * S)] / S[lose & (pts < -.9 * S)] - 1))      # share of the stop
        win = np.where(raw.pts.to_numpy(float) > 0, pts / np.where(raw.pts > 0, raw.pts, 1.), 1.)
        p["add"][e] = (np.clip(win, 0, 1), mfe / np.maximum(raw.mfe.to_numpy(float), 1e-9), slip)


def grow(i, edge, q, room, ph, net, mae, mfe, cost, step=0.):
    """today's result, worst and best open result in dollars with the add of this phase; net already has the first trade's cost, mae and mfe not"""
    p = N._P
    arm = NOW.get(ph)
    w = PATH[arm][i] if arm else None
    if not w:
        return net, mae, mfe
    x, s, k = arm
    m = min(s * q, room - q)
    if step:
        m = math.floor(m / step + 1e-9) * step
    if m <= 0:
        return net, mae, mfe
    win, top, slip = p["add"][edge]
    px, leave, before, best, worst = w
    T = p["t"][edge]
    extra = m * (p["FRAC"] * T["px"][i] + slip * T["S"][i])                               # the add's spread and its own slip
    if leave is not None:
        end = leave - slip * T["S"][i]
        net = q * end + m * (end - px) - cost - extra
    else:
        end = T["pts"][i]                                                               # target or 15:55, haircut included
        net = q * end + m * (end - px) - cost - extra
        end = worst
    mae = max(q * before, -(q * end + m * (end - px)) + extra, 0.)
    b = best * min(top[i], 1.)
    mfe = max(q * px, q * b + m * (b - px) - extra)
    return net, mae, mfe


R.__dict__["grow"] = N.__dict__["grow"] = grow
COST = " + cost" if C.COSTLIM else ""
s = sub(inspect.getsource(R.run), "def run(", "def run_add(")
s = sub(s, "net, mae, mfe = q * PTS[i] - cost, q * MAE[i], q * MFE[i]\n",
        "net, mae, mfe = grow(i, edge, q, (a.lv or F.lev)[funded] * K / PX[i], int(funded), q * PTS[i] - cost, q * MAE[i], q * MFE[i], cost)\n" + ("        mae += cost\n" if COST else ""))
s = sub(s, "net = q * PTS[i] * (1 + nw[i]) - cost", "net = (net + cost) * (1 + nw[i]) - cost")
exec(s, R.__dict__)
s = sub(inspect.getsource(N.run), "def run(", "def run_add(")
s = sub(s, "net, mae, mfe = u * PTS[i] - cost, u * MAE[i], u * MFE[i]\n",
        "net, mae, mfe = grow(i, edge, u, lev * K / PX[i], int(funded), u * PTS[i] - cost, u * MAE[i], u * MFE[i], cost, UNIT) if not tiny else (u * PTS[i] - cost, u * MAE[i], u * MFE[i])\n" + ("        mae += cost\n" if COST else ""))
s = sub(s, "net = u * PTS[i] * (1 + nw) - cost", "net = (net + cost) * (1 + nw) - cost")
exec(s, N.__dict__)


def job(j):
    n, end, c, f, e, q, s = j
    F, a = V[n]
    a = C.ends(F, a, end)
    NOW.clear()
    NOW.update({k: v for k, v in ((0, c), (1, f)) if v})
    return j, np.array([N.stats(R.run_add(p, F, a, e) if F else N.run_add(p, a, e)) for p in N.paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=2))


show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%}"
C_ARMS, F_ARMS = [(2, .5, 0), (2, 1., 0), (3, .5, 0), (3, 1., 0)], []                             # what stage 0 left (cfdadd_s0b)
name = lambda k: "-" if k is None else f"add {k[1]:g} at +{k[0]}, stop {k[2]}"

if __name__ == "__main__":
    setup()
    V = C.arms()
    yr = np.array([int(str(d)[:4]) for d in N._P["real"].day])
    if ARGS[0] == "s0":
        for e in ("66", "full"):
            T = N._P["t"][e]
            S = np.array(T["S"])
            base = np.array(T["pts"]) - N._P["FRAC"] * np.array(T["px"])
            print(f"edge {e}: average per trade in stops {np.mean((base / S)[(yr >= 2016) & (yr <= 2023)]):+.3f}, slip of the common stop {N._P['add'][e][2]:.1%} of the stop")
            for k in ARMS:
                NOW.clear()
                NOW[0] = k
                y = np.array([grow(i, e, 1., 9., 0, base[i], T["mae"][i], T["mfe"][i], N._P["FRAC"] * T["px"][i])[0] for i in range(len(S))])
                g = lambda a, b: np.mean(((y - base) / S)[(yr >= a) & (yr <= b)])
                t = np.array([w is not None for w in PATH[k]])
                back = np.mean([w[1] is not None for w in PATH[k] if w])
                h = (g(2016, 2019), g(2020, 2023))
                print(f"  {name(k):26s} added on {t.mean():.0%} of days, {back:.0%} of those stopped | difference 2015 {g(2011, 2015):+.3f} | 2016-19 {h[0]:+.3f}  2020-23 {h[1]:+.3f} | F {'stays' if min(h) > 0 else 'out'}  C {'stays' if min(h) > 0 or np.mean(h) >= -.03 else 'out'}", flush=True)
    if ARGS[0] == "check":
        NOW.clear()
        for n, (F, a) in V.items():
            bad = sum(not np.allclose(N.stats(C.World(p, F, a, "66", None).run()), N.stats(R.run_add(p, F, a) if F else N.run_add(p, a)), equal_nan=True) for q in N.POOLS for p in N.paths(q, 431, 30))
            print(n, "different", bad, "of 60", flush=True)
    G = [(None, None)] + [(k, None) for k in ARMS if k in C_ARMS] + [(None, k) for k in ARMS if k in F_ARMS] if ARGS[0] in ("s1", "s2") else []
    if ARGS[0] == "s1":
        sel = [n for n in V if len(ARGS) < 2 or any(n.startswith(x) for x in ARGS[1].split(","))]
        r = many([(n, 0, c, f, "66", "16-23", s) for n in sel for c, f in G for s in (431, 432)])
        for n in sel:
            al = lambda g: np.concatenate([r[n, 0, *g, "66", "16-23", s] for s in (431, 432)])
            o, ok = al((None, None)), {}
            print(f"{n:24s} now                          {show(o)}")
            for g in G[1:]:
                w = al(g)
                bad, up, d = X.worse(o, w), w[:, 0].mean() / o[:, 0].mean() - 1, N.med(o[:, 2]) - N.med(w[:, 2])
                print(f"{n:24s} {'C' if g[0] else 'F'} {name(g[0] or g[1]):26s} {show(w)} | {up:+.1%}, {d:+.0f} days sooner {bad or 'not worse'}")
                if not bad and (up >= .03 or d >= 3):
                    ok.setdefault("C" if g[0] else "F", {})[g] = up
            print(f"PICK {n}: {({k: name((max(v, key=v.get))[0] or (max(v, key=v.get))[1]) for k, v in ok.items()}) or 'none'}", flush=True)
