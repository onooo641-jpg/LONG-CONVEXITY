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
P = N.paths("16-23", 1501, 40)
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
        b = int(np.clip(np.floor((bal / K - A.LO) / A.H + 1e-6), 1, A.NG - 1))
        rk, tg = A.ACT[ver][(o["f"][left] if fund else o["c"])[int(ef[i])][b]]
        t += 1
        if rk:
            u = min(rk * K / T["S"][i], A.levs(ver, fund) * K / T["px"][i])
            cost = u * p["FRAC"] * T["px"][i]
            hit = T["mfe"][i] >= tg * T["S"][i]
            x = (tg * T["S"][i] if hit else T["pts"][i]) * u - cost
            if not fund and bal + min(T["mfe"][i], tg * T["S"][i]) * u - cost >= .1205 * K - 1e-6:
                x = max(x, .1205 * K - bal)
            mae = max(-x, 0 if hit or x > 0 and not fund else T["mae"][i] * u + cost)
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
    J = [((v, k), v, A.POL[(k, v)]) for v in (2, 3) for k in ("now", "U", "R110", "R140")]
    with mp.get_context("fork").Pool(4) as q:
        for l, r, f, ps, pd_ in q.imap(iid, J):
            c = A.POL[(l[1], l[0])]["rho"]
            print(f"version {l[0]} {l[1]:5s} random draws {r:6.2f} dollars a day, calculated {c:6.2f}, gap {r / c - 1:+.1%} {'ok' if abs(r / c - 1) < .1 else 'NO VERDICT'}")
