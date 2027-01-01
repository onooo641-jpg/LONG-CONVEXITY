"""AFTERPAY (docs/PREREG_AFTERPAY_20270101.md)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.afterpay_20270101 check | s1 | s2 ARM | t1 | t2 ARM | u2 | own | v1 | v2 ACCOUNT=ARM,.. | w1 | w2 FEES (t = AFTERPAY2: bigger size only from G dollars ahead; u = AFTERPAY3; own = the same on the trade table behind the dashboard; v = the ten other accounts; w = when to switch to the $111 account)"""
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
NONE = 9.
SIZE = {"now": None, "1.4": .014, "1.55": .0155, "1.65": .0165}
PAUSE = {"3": .03, "5": .05, "8": .08, "none": NONE}
PLAIN = [f"{s}/{p}" for s in SIZE for p in PAUSE if (s, p) != ("now", "3")]
ARMS = [*PLAIN, "D1", "D2", "R140"]
LATER = [f"G{g}/{r}/{p}" for g in (154, 231, 308) for r in ("1.4", "1.55", "1.65") for p in (3, 5) if (g, r, p) != (308, "1.4", 3)]


def spec(arm):
    """-> size(balance, today's size, dollars ahead), pause, table of the calculated rule"""
    if arm.startswith("G"):
        g, r, p = arm[1:].split("/")
        return (lambda b, _, a: float(r) / 100 if a >= float(g) else .011), float(p) / 100, None
    if arm == "D1":
        return (lambda b, r, a: .014 if b < .07 else .011 if b < .11 else .006), NONE, None
    if arm == "D2":
        return (lambda b, r, a: r if b < .03 else r / 2), NONE, None
    if arm == "R140":
        o = pickle.load(open("/tmp/claude-0/s/310140017339/scratchpad/cfdafter.pkl", "rb"))[("R140", 2)]["f"]
        act = [(0., 8)] + [(r, t) for r in (.005, .008, .011, .014, .0155, .0165, .017) for t in (2, 3, 4, 5, 6, 8)]

        def table(bal, clean, due, t0):
            b = int(np.clip(np.floor((bal + .12) / .001 + 1e-6), 1, 280))
            left = 10 if due is None else max(0, int(np.ceil((due - t0) / Q.N.DAY * 5 / 7)))
            return act[o[10 - min(left, 10)][clean][b]]
        return None, NONE, table
    s, p = arm.split("/")
    return (lambda b, r, a: SIZE[s] or r), PAUSE[p], None


def hook(arm):
    """the account simulator with the arm switched on after the first payout has been asked for"""
    E, N, x = Q.G.E, Q.N, Q.A.T.x
    x = E.sub(x, "            if hold and not (a.open and t0 >= due):\n", "            if (bal - base >= AP[1] * K if AP and not three and t0 > W.paid else hold) and not (a.open and t0 >= due):\n")
    x = E.sub(x, "        if (not ork if ork is not None else", "        on = AP and AP[2] and funded and not three and t0 > W.paid\n        if on:\n            ork2, okt = AP[2](bal / K, int(p[\"eff\"][i] >= .5), due, t0)\n        if (not ork2) if on else (not ork if ork is not None else")
    x = E.sub(x, "        did = True\n", "        if AP and funded and not three and t0 > W.paid:\n            rk = ork2 if on else AP[0](bal / K, rk, W.pt)\n            if tiny:\n                rk = .011\n        did = True\n")
    x = E.sub(x, "        nw = p[\"nw\"].get(i)", "        if on and not tiny and okt < 8 and MFE[i] >= okt * S[i]:\n            net, mfe, mae = okt * S[i] * u - cost, okt * S[i] * u, min(mae, S[i] * u + cost)\n        nw = p[\"nw\"].get(i)")
    N.__dict__["AP"] = None if arm == "today" else spec(arm)
    exec(x, N.__dict__)


def job(j):
    arm, q, z, e, s, k = j
    if e == "own":                                                         # own: the simulators' original trade table
        Q.N._P["t"], Q.N._P["eff"] = Q.OWN_T, OWN_EFF
    else:
        Q.use(*F.TAB["now", e])
    G = Q.G
    if arm.startswith("N"):                                                 # AFTERPAY-111: the $111 version from N.. fees ahead, new file 4
        exec(Q.A.T.x, Q.N.__dict__)
        V, FP = G.T.V, G.C.FP
        V[FP] = (V[FP][0], replace(V[FP][1], rf1=.0155, n3=float(arm[1:])))
    else:
        hook(arm) if arm != "plain" else exec(Q.A.T.x, Q.N.__dict__)
        V, FP = G.T.V, G.C.FP
        V[FP] = (V[FP][0], replace(V[FP][1], rf1=.014))
    return j, np.array([Q.A.totals(*G.first(G.FP, p, "66", z, Q.A.never)[::2], 154.5) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda y: (f"first year {y[:, 0].mean():6,.0f} (typical {np.median(y[:, 0]):6,.0f}) | two years {y[:, 3].mean():6,.0f} | paid {np.mean(y[:, 1] < 366):.1%} | day {np.median(y[:, 1]):3.0f} | "
                  f"own cash {y[:, 2].mean():5.1f} | below zero {np.mean(y[:, 0] < 0):.1%}")


def worse(o, v, lim=.005, cash=.01):
    med = np.median
    return [t for t, c in (("average", v[:, 0].mean() < o[:, 0].mean()), ("typical", med(v[:, 0]) < med(o[:, 0])), ("two years", v[:, 3].mean() < o[:, 3].mean()),
                           ("below zero", np.mean(v[:, 0] < 0) > np.mean(o[:, 0] < 0) + lim), ("own cash", v[:, 2].mean() > (1 + cash) * o[:, 2].mean()),
                           ("first payout", np.mean(v[:, 1] < 366) < np.mean(o[:, 1] < 366) - .003 or med(v[:, 1]) > med(o[:, 1]))) if c]


def stress():
    """3% of the stopped trades lose 1.3 stops (before costs)"""
    x = Q.build("now")
    st = np.flatnonzero(x[:, 2] <= -.98 * x[:, 0])
    k = np.random.default_rng(7).choice(st, round(.03 * len(st)), replace=False)
    x[k, 2], x[k, 3] = -1.3 * x[k, 0], np.maximum(x[k, 3], 1.3 * x[k, 0])
    F.TAB["now", "stops"] = (Q.table(x, Q.W), x[:, 6])


TEN = {"Finotive 1-Phase 10K": (.015, (.0165,)), "WSFunded Ultra 10K": (.01875, (.021, .024)), "BrightFunded 10K": (.01875, (.021, .024)),
       "FTMO Swing 10K": (.009, (.01125, .014, .018, .024)), "AIFO 2-Step 10K": (.015, (.018, .0225, .024))}      # size after the first payout today, arms
SHORT = {n.split()[0]: n for n in TEN}


def tenjob(j):
    """n = account, arm = None (as on the dashboard), "fp" (FundingPips as the second try with the new file 4) or (size, fees ahead)"""
    n, arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    G = Q.G
    G.R.run_q = OWNRUN
    if arm is not None:
        V, FP = G.T.V, G.C.FP
        V[FP] = (V0[0], replace(V0[1], rf1=.0155))
    else:
        G.T.V[G.C.FP] = V0
    w = W0[n]
    G.W[n] = w if arm in (None, "fp") else (w[0], replace(w[1], g2=(arm[1], arm[0] / TEN[n][0], 9.)), *w[2:])
    return j, np.array([Q.A.totals(*Q.A.life(n, "B", p, "66", z), Q.BUDGET[n]) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def tenmany(J):
    global V0, W0, OWNRUN
    G = Q.G
    V0, W0, OWNRUN = (G.T.V[G.C.FP][0], replace(G.T.V[G.C.FP][1], rf1=.014)), dict(G.W), G.R.run_q
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(tenjob, J, chunksize=1))


def final(a, sd, k, lim, cash, least=.03, base="today"):
    """the four cells and the stress cells of one arm against today's"""
    cells = [(q, z, "66") for q in F.N.POOLS for z in (False, True)] + [(q, False, e) for q in F.N.POOLS for e in ("full", "weak", "stops")]
    r = many([(x, *c, s, k) for x in (base, a) for c in cells for s in sd])
    gains, fail = [], []
    for c in cells:
        o, v = (np.concatenate([r[x, *c, s, k] for s in sd]) for x in (base, a))
        g, bad = v[:, 0].mean() / o[:, 0].mean() - 1, worse(o, v, lim, cash)
        if c[2] == "66":
            gains.append(g)
        else:
            bad = [b for b in bad if b == "average"]
        fail += bad
        print(f"{c[0]} {'quick' if c[1] else 'slow '} {c[2]:5s} today {show(o)}\n{'':17s} new   {show(v)} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
    print(f"{a}: average gain {np.mean(gains):+.1%} ->", "PASS" if not fail and np.mean(gains) >= least else "FAIL")


if __name__ == "__main__":
    F.setup()
    OWN_EFF = Q.N._P["eff"]
    if ARGS[0] == "check":
        J = [(a, q, False, "66", 3079, 60) for a in ("plain", "today", "now/none", "1.65/3", "D1", "R140") for q in F.N.POOLS]
        r = many(J)
        for a in ("today", "now/none", "1.65/3", "D1", "R140"):
            d = [(r[a, q, False, "66", 3079, 60], r["plain", q, False, "66", 3079, 60]) for q in F.N.POOLS]
            print(f"{a:9s} histories that differ from the plain simulator: {sum(int((x != y).any(1).sum()) for x, y in d)} of 120 | first payout day differs: {sum(int((x[:, 1] != y[:, 1]).sum()) for x, y in d)}")
    if ARGS[0] == "s1":
        sd, k = range(3079, 3083), 500
        r = many([(a, "16-23", False, "66", s, k) for a in ("today", *ARMS) for s in sd])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in sd]) for a in ("today", *ARMS)}
        o, ok = y["today"], {}
        print(f"{'today':10s} {show(o)}")
        for a in ARMS:
            g = y[a][:, 0].mean() / o[:, 0].mean() - 1
            bad = (["under +3%"] if g < .03 else []) + worse(o, y[a])
            ok |= {} if bad or a == "R140" else {a: g}
            print(f"{a:10s} {show(y[a])} | {g:+.1%} {', '.join(bad) or 'ok'}{' (information only)' if a == 'R140' else ''}", flush=True)
        best = max((a for a in ok if a in PLAIN), key=ok.get, default=None)
        for a in ("D1", "D2"):
            if a in ok and ok[a] > (ok[best] if best else 0) + .02:
                best = a
        print("GOES ON:", best)
    if ARGS[0] == "s2":
        a, sd, k = ARGS[1], range(3083, 3091), 500
        cells = [(q, z, "66") for q in F.N.POOLS for z in (False, True)] + [(q, False, e) for q in F.N.POOLS for e in ("full", "weak")]
        r = many([(x, *c, s, k) for x in ("today", a) for c in cells for s in sd])
        gains, fail = [], []
        for c in cells:
            o, v = (np.concatenate([r[x, *c, s, k] for s in sd]) for x in ("today", a))
            g, bad = v[:, 0].mean() / o[:, 0].mean() - 1, worse(o, v)
            if c[2] == "66":
                gains.append(g)
            else:
                bad = [b for b in bad if b in ("average", "first payout")]
            fail += bad
            print(f"{c[0]} {'quick' if c[1] else 'slow '} {c[2]:4s} today {show(o)}\n{'':16s} new   {show(v)} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
        print(f"{a}: average gain {np.mean(gains):+.1%} ->", "PASS" if not fail and np.mean(gains) >= .03 else "FAIL")
    if ARGS[0] == "t1":
        sd, k = range(3091, 3095), 1000
        r = many([(a, "16-23", False, "66", s, k) for a in ("today", *LATER) for s in sd])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in sd]) for a in ("today", *LATER)}
        o, ok = y["today"], {}
        print(f"{'today':12s} {show(o)}")
        for a in LATER:
            g = y[a][:, 0].mean() / o[:, 0].mean() - 1
            bad = (["under +2%"] if g < .02 else []) + worse(o, y[a], .003, .005)
            ok |= {} if bad else {a: g}
            print(f"{a:12s} {show(y[a])} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
        print("GOES ON:", max(ok, key=ok.get, default=None))
    if ARGS[0] == "t2":
        stress()
        final(ARGS[1], range(3095, 3103), 1000, .003, .005)
    if ARGS[0] == "u2":
        stress()
        final("G308/1.55/3", range(3103, 3119), 1000, .002, .005, .02)
    if ARGS[0] == "own":
        sd, k, cells = range(3119, 3127), 1000, [(q, z) for q in F.N.POOLS for z in (False, True)]
        r = many([(x, *c, "own", s, k) for x in ("today", "G308/1.55/3") for c in cells for s in sd])
        for c in cells:
            o, v = (np.concatenate([r[x, *c, "own", s, k] for s in sd]) for x in ("today", "G308/1.55/3"))
            print(f"{c[0]} {'quick' if c[1] else 'slow '} today {show(o)}\n{'':11s} new   {show(v)} | {v[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {', '.join(worse(o, v, .002, .005)) or 'ok'}", flush=True)
    if ARGS[0] == "v1":
        sd, k = range(3127, 3131), 500
        arms = {n: [(r, g) for r in v[1] for g in (1, 2, 4)] for n, v in TEN.items()}
        r = tenmany([(n, a, "16-23", False, "66", s, k) for n in TEN for a in (None, "fp", *arms[n]) for s in sd])
        go = []
        for n in TEN:
            y = {a: np.concatenate([r[n, a, "16-23", False, "66", s, k] for s in sd]) for a in (None, "fp", *arms[n])}
            o, ok = y["fp"], {}
            print(f"## {n}\n   dashboard      {show(y[None])}\n   new file 4     {show(o)} | {o[:, 0].mean() / y[None][:, 0].mean() - 1:+.1%}")
            for a in arms[n]:
                g = y[a][:, 0].mean() / o[:, 0].mean() - 1
                bad = (["under +2%"] if g < .02 else []) + worse(o, y[a], .003, .005)
                ok |= {} if bad else {a: g}
                print(f"   {a[0]:.2%} from {a[1]}x  {show(y[a])} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
            b = max(ok, key=ok.get, default=None)
            go += [f"{n.split()[0]}={b[0]}x{b[1]}"] if b else []
        print("GOES ON:", ",".join(go) or "none")
    if ARGS[0] == "v2":
        stress()
        sd, k = range(3131, 3137), 1000
        cells = [(q, z, "66") for q in F.N.POOLS for z in (False, True)] + [(q, False, e) for q in F.N.POOLS for e in ("full", "weak", "stops")]
        pick = {SHORT[x.split("=")[0]]: tuple(float(v) for v in x.split("=")[1].split("x")) for x in ARGS[1].split(",")}
        r = tenmany([(n, a, *c, s, k) for n, b in pick.items() for a in ("fp", b) for c in cells for s in sd])
        for n, b in pick.items():
            print(f"## {n}: {b[0]:.2%} from {b[1]:.0f} fees ahead")
            gains, fail = [], []
            for c in cells:
                o, v = (np.concatenate([r[n, x, *c, s, k] for s in sd]) for x in ("fp", b))
                g, bad = v[:, 0].mean() / o[:, 0].mean() - 1, worse(o, v, .002, .005)
                if c[2] == "66":
                    gains.append(g)
                else:
                    bad = [x for x in bad if x == "average"]
                fail += bad
                print(f"{c[0]} {'quick' if c[1] else 'slow '} {c[2]:5s} today {show(o)}\n{'':17s} new   {show(v)} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
            print(f"{n}: average gain {np.mean(gains):+.1%} ->", "PASS" if not fail and np.mean(gains) >= .02 else "FAIL")
    if ARGS[0] == "w1":
        sd, k, arms = range(3137, 3141), 1000, ["N2", "N3", "N4", "N5", "N6"]
        r = many([(a, "16-23", False, "66", s, k) for a in ("G308/1.55/3", "N8", *arms) for s in sd])
        y = {a: np.concatenate([r[a, "16-23", False, "66", s, k] for s in sd]) for a in ("G308/1.55/3", "N8", *arms)}
        o, ok = y["N8"], {}
        print("same plan written both ways, histories that differ:", int((np.abs(o - y["G308/1.55/3"]) > .01).any(1).sum()), "of", len(o))
        print(f"{'8 fees (today)':16s} {show(o)}")
        for a in arms:
            g = y[a][:, 0].mean() / o[:, 0].mean() - 1
            bad = (["under +2%"] if g < .02 else []) + worse(o, y[a], .003, .005)
            ok |= {} if bad else {a: g}
            print(f"{a[1:] + ' fees':16s} {show(y[a])} | {g:+.1%} {', '.join(bad) or 'ok'}", flush=True)
        print("GOES ON:", max(ok, key=ok.get, default=None))
    if ARGS[0] == "w2":
        stress()
        final("N" + ARGS[1], range(3141, 3157), 1000, .002, .005, .02, "N8")
