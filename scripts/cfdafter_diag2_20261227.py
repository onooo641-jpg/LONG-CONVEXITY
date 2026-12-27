"""CFDAFTER self-check 2: swap parts of the rule; replay the calculation's own assumptions on random draws"""
import sys
sys.argv = ["x", "none"]
import multiprocessing as mp
import pickle
import numpy as np
import scripts.cfdafter_20261227 as A
C, N = A.C, A.N
C.R.load(); A.V = C.arms()[C.FP][1]
A.POL = pickle.load(open(A.PK, "rb"))
P = N.paths("16-23", 1501, 4)
p = N.load(); T = p["t"]["66"]; d = p["real"].day.astype(str).to_numpy(); m = np.flatnonzero((d >= "2016-01-01") & (d < "2024-01-01"))
ef = np.asarray(p["eff"])[:len(d)] >= .5


def go(j):
    lab, pol = j
    A.OPT[0] = (pol, -99)
    r = np.array([N.stats(N.run_a(x, A.V, "66")) for x in P])
    return lab, r[:, 0].mean(), r[:, 5].mean()


def iid(j):
    """the loop of the calculation, trade by trade, version 3 or 2, 300,000 days"""
    lab, ver, o = j
    rng = np.random.default_rng(5)
    K, t, bal, fund, cash, n, paid, fails, passes = 1e4, 0, 0., False, 0., 0, 0, 0, 0
    A.OPT[0] = ({ver: o}, -99)
    lim, days, stuck = {2: .02, 3: .03}[ver], 0., 0
    for i in m[rng.integers(0, len(m), 3000)]:
        days += 1.4
        left = min(t, 10)
        b = int(np.clip(np.floor((bal / K - A.LO) / A.H + 1e-6), 0, A.NG - 1))
        rk, tg = A.ACT[ver][(o["f"][left] if fund else o["c"])[int(ef[i])][b]]
        t += 1
        if rk:
            u = min(rk * K / T["S"][i], A.levs(ver, fund) * K / T["px"][i])
            cost = u * p["FRAC"] * T["px"][i]
            hit = T["mfe"][i] >= tg * T["S"][i]
            x = (tg * T["S"][i] if hit else T["pts"][i]) * u - cost
            mae = max(-x, 0 if hit else T["mae"][i] * u + cost)
            if bal - mae <= -.12 * K or mae >= lim * (K + bal):
                cash -= A.FEE[ver] * (.93 if fund else .9); fails += 1
                bal, fund, t = 0., False, 0
                continue
            bal += x
            if not fund and bal >= .1205 * K - 1:
                fund, bal, t, days, passes = True, 0., 0, days + 5.6, passes + 1
                continue
        if fund and t >= 10 and bal >= .01 * K:
            cash += .8 * bal; paid += 1; bal, t, days = 0., 0, days + 4.2
    return lab, cash / days, fails, passes, paid


if __name__ == "__main__":
    J, I = [], []
    for v in (3, 2):
        n, u = A.POL[("now", v)], A.POL[("U", v)]
        mix = {"now": n, "U": u, "U challenge": dict(c=u["c"], f=n["f"]), "U funded": dict(c=n["c"], f=u["f"]),
               "U funded, clean only": dict(c=n["c"], f=np.stack([np.stack([n["f"][t][0], u["f"][t][1]]) for t in range(11)]))}
        J += [((v, k), {v: x}) for k, x in mix.items()]
        I += [((v, k), v, x) for k, x in mix.items()]
    with mp.get_context("fork").Pool(4) as q:
        a, b = q.map(go, J), q.map(iid, I)
    for (l, pr, fe), (_, r, f, ps, pd_) in zip(a, b):
        print(f"{str(l):32s} engine {pr:6,.0f}/yr fees {fe:5,.0f} | random draws {r:5.2f} dollars a day, fails {f}, passes {ps}, payouts {pd_} | calculated {A.POL[(('U' if l[1] == 'U' else 'now'), l[0])]['rho']:.2f}")
    print()
    for v in (2, 3):
        o = A.POL[("U", v)]
        for ph, tab in (("challenge", o["c"][None]), ("funded, request day reached", o["f"][10:11]), ("funded, 1 left", o["f"][9:10])):
            sk = [f"{A.GRID[b]:+.3f}" for b in range(A.NG) if tab[0][0][b] == 0 and tab[0][1][b] == 0]
            print(v, ph, "skips both mornings at", sk[:6], "...", sk[-3:], len(sk))
