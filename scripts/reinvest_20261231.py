"""REINVEST (docs/PREREG_REINVEST_20261231.md): SOCKET=.. python3 -I scripts/simrun.py scripts.reinvest_20261231 check | run FP | run ten"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

DAY, RISKS = 1440, (.011, .02, .03)


def setup():
    global G, N, TAB
    G = Q.G = Q.A.G = init()
    N = Q.N = Q.A.N = G.N
    Q.A.T, Q.A.C = G.T, G.C
    Q.OWN_T, own = N._P["t"], N._P["eff"]
    base = Q.prepare()
    Q.EXTRA = list(own)[len(base):]
    Q.BUDGET = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in (G.FP, *G.W)}
    TAB = {"66": (Q.table(base, Q.W), base[:, 6]), "weak": (Q.table(base, [.9 * w for w in Q.W]), base[:, 6])}
    t = {k: np.array(v, float) for k, v in TAB["66"][0].items()}            # no edge: winners shrunk until a clean morning earns nothing after costs
    for m in Q.PER:
        k = m & (base[:, 6] > 0)
        w, c = k & (t["pts"] > 0), N._P["FRAC"] * t["px"] / t["S"]
        t["pts"][w] *= (c[k].sum() - (t["pts"] / t["S"])[k & ~w].sum()) / (t["pts"] / t["S"])[w].sum()
    TAB["none"] = ({k: v.tolist() for k, v in t.items()}, base[:, 6])


def own(ev, p, lo, budget, r, ibkr):
    """first-year gain of the own account, lowest gain on the way"""
    P, t = N._P, N._P["t"]["66"]
    d = [((m - lo) / DAY, float(x) * (1.025 if x < 0 else 1.)) for m, x in ev]
    s = np.cumsum([x for _, x in d])
    z = np.flatnonzero(s < -budget)
    d = d[:z[0]] if len(z) else d
    trades = [((P["ent"][i] - lo) / DAY + sh, i) for i, sh in p if P["eff"][i] >= .5]
    eq, put, cash, low, j = 0., 0., 0., 0., 0
    for when, i in trades:
        if when >= 365:
            break
        while j < len(d) and d[j][0] < when:                                # money that has arrived before this morning
            cash += d[j][1]
            if d[j][1] > 0 and cash - 154. - put > 0:
                eq, put = eq + .99 * (cash - 154. - put), cash - 154.
            j += 1
        if eq <= 0 or t["S"][i] <= 0:
            continue
        S, px, pts = t["S"][i], t["px"][i], t["pts"][i]
        u = min(r * eq / S, 20. * eq / px)
        if ibkr:
            u = np.floor(u) or (1. if S <= 1.25 * r * eq and px <= 20. * eq else 0.)
            gain = u * (pts - P["FRAC"] * px - 1.6 * px / Q.PX0) - 2. * max(1., .0001 * u * px) * (u > 0)
        else:
            gain = u * (pts - P["FRAC"] * px)
        eq += gain
        low = min(low, eq - put)
    return (.99 * eq - put if put else 0.), low, put


def job(j):
    n, q, z, e, s, k = j
    Q.use(*TAB[e])
    f = (lambda p: G.first(n, p, "66", z, Q.A.never)[::2]) if n == G.FP else (lambda p: Q.A.life(n, "B", p, "66", z))
    out = []
    for p in G.T.paths_y(q, s, k, Q.A.WEEKS):
        ev, lo = f(p)
        out.append((*Q.A.totals(ev, lo, Q.BUDGET[n])[:3], *(x for r in RISKS for b in (False, True) for x in own(ev, p, lo, Q.BUDGET[n], r, b))))
    return j, np.array(out, float)


show = lambda y: f"average {y.mean():6,.0f} typical {np.median(y):6,.0f} | below zero {np.mean(y < 0):5.1%} | 1 in 10 {np.percentile(y, 10):6,.0f}, 1 in 4 {np.percentile(y, 25):6,.0f}, good quarter {np.percentile(y, 75):6,.0f}"

if __name__ == "__main__":
    setup()
    if ARGS[0] == "check":                                                  # by hand: $654 on day 0 -> $500 in, one year of clean mornings, no compounding against ROISENSE's way
        Q.use(*TAB["66"])
        t, P = N._P["t"]["66"], N._P
        for q in N.POOLS:
            p = G.T.paths_y(q, 2970, 1, Q.A.WEEKS)[0]
            lo = int(np.datetime64(P["LO"], "m").astype("int64"))
            g = own([(lo - 1, 10154.)], p, lo, 1e9, .011, False)
            x, eq = [i for i, sh in p if P["eff"][i] >= .5 and (P["ent"][i] - lo) / DAY + sh < 365], 9900.
            for i in x:
                eq += min(.011 * eq / t["S"][i], 20 * eq / t["px"][i]) * (t["pts"][i] - P["FRAC"] * t["px"][i])
            print(q, "own account on $10,000, one history:", round(g[0], 2), "by hand", round(.99 * eq - 10000, 2), "|", len(x), "mornings")
            print("   no payout, nothing traded:", own([(lo, -77.)], p, lo, 154.5, .02, False), "| payout after the year:", own([(lo, -77.), (lo + 366 * DAY, 5000.)], p, lo, 154.5, .02, False))
        for e in TAB:
            Q.use(*TAB[e])
            t = Q.net(N._P["t"]["66"])
            print(e, "average clean morning, stops:", [round(float(t[m & (TAB[e][1] > 0)].mean()), 3) for m in Q.PER])
    else:
        names = [G.FP] if ARGS[1] == "FP" else [n for n in G.W if n != G.FP]
        sd = range(2971, 2979) if ARGS[1] == "FP" else range(2971, 2975)
        cells = [(q, z, "66") for q in N.POOLS for z in (False, True)] + [(q, False, e) for e in ("weak", "none") for q in N.POOLS]
        with mp.get_context("fork").Pool(4) as pool:
            res = dict(pool.imap_unordered(job, [(n, *c, s, 500) for n in names for c in cells for s in sd], chunksize=1))
        for n in names:
            print(f"\n## {n}")
            x = {c: np.concatenate([res[n, *c, s, 500] for s in sd]) for c in cells}
            for c in cells:
                print(f"{c[0]} {'quick' if c[1] else 'slow '} {c[2]:4s} today      {show(x[c][:, 0])}")
                for i, r in enumerate(RISKS):
                    a, b = x[c][:, 0] + x[c][:, 3 + 6 * i], x[c][:, 0] + x[c][:, 6 + 6 * i]
                    if ARGS[1] == "FP" or r == .02:
                        print(f"{'':16s} own {r:.1%} {show(a)} | {a.mean() / x[c][:, 0].mean() - 1:+.1%} | IBKR costs {b.mean() / x[c][:, 0].mean() - 1:+.1%} | most lost on the way, 1 in 20 {np.percentile(x[c][:, 4 + 6 * i], 5):,.0f}")
            for i, r in enumerate(RISKS):
                bad, G4 = [], []
                for c in cells:
                    o, a = x[c][:, 0], x[c][:, 0] + x[c][:, 3 + 6 * i]
                    lab = f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}"
                    if c[2] == "66":
                        G4.append(a.mean() / o.mean() - 1)
                        bad += [f"{lab} {w}" for w, k in (("average under +5%", G4[-1] < .05), ("typical", np.median(a) < np.median(o)), ("below zero", np.mean(a < 0) > np.mean(o < 0)), ("bad quarter", np.percentile(a, 25) < np.percentile(o, 25) - .02 * abs(np.percentile(o, 25)))) if k]
                    elif c[2] == "weak" and a.mean() < o.mean():
                        bad += [f"{lab} average"]
                print(f"RESULT|{n}|{r:.1%}|{'FAIL' if bad else 'PASS'}|{', '.join(f'{g:+.1%}' for g in G4)}|{'; '.join(bad)}", flush=True)
