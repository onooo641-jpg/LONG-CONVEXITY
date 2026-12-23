"""CFDOTHER Addendum A (docs/PREREG_CFDOTHER_20261223.md): Vanta Classic -> Grow -> Pro, day by day.

Same env as cfdother_20261223; uv run python -u -m scripts.cfdvanta_20261223
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdother_20261223 as O

S = 100_000.0
SB, L = O.SB, O.L
NC, NP = "Vanta Classic 100K 60/40", "Vanta Classic 100K 100/0"      # reused as two frame slots: Classic cost, Grow/Pro cost
ER, RF, RG = (.005, .0075, .01, .015), (.005, .0075, .01), (.0035, .005, .0075)
COSTS = ((2.0, 4.0), (3.0, 5.0), (5.0, 8.0))
PLANS = {"60/40": (549.0, .6), "100/0": (1099.0, 1.0)}


def frame(n, rf, er, cost):
    import scripts.cfdboost_20261218 as BO
    L._G["best"][n] = (rf, er, "none")
    BO.COMM[n], BO.COMM_USD[n] = 1.0, cost
    L.FINAL.pop(n, None)
    L._G["dr"] = {"A1": L._G["dr4"][L.vname(("A1", None))]}
    SB.BK.O._G["firm"], SB.BK.O._G["add"] = n, ()
    tf, te, _ = L.frames_lever(n, None, "none", 1.0, True)
    return tf, te


def sim(ts, ex, E, C, G, lo, hi, fee, split, mult=3.0, grow=1.3):
    """E/C/G = (mae, net) in $ per 100K for challenge, Classic and Grow/Pro. Each trade is decided from the past only."""
    m = (ts >= np.datetime64(lo)) & (ts < np.datetime64(hi))
    ix = np.flatnonzero(m)
    ev, paid_by = [(np.datetime64(lo), -fee)], {"classic": 0.0, "grow": 0.0, "pro": 0.0}
    st, back = "eval", "classic"
    bal = paid = hwm = mdd = 0.0
    caps, t0, rev, buys, pros = [], None, None, 1, 0
    week = np.timedelta64(7, "D")

    def calmar(now):
        d = max((now - t0) / np.timedelta64(1, "D"), 1.0)
        return np.inf if mdd <= 0 else bal * 365.25 / d / mdd

    def pay(now):
        nonlocal paid
        k = {"classic": 1.0, "grow": grow, "pro": mult}[st]
        if bal > paid and (st != "pro" or calmar(now) >= 1.75):
            ev.append((now, k * split * (bal - paid)))
            paid_by[st] += k * split * (bal - paid)
            paid = bal

    def enter(stage, now):
        nonlocal st, bal, paid, hwm, mdd, caps, t0, rev
        st, bal, paid, hwm, mdd, caps, t0, rev = stage, 0.0, 0.0, 0.0, 0.0, [], now, now + week

    for i in ix:
        if st != "eval":
            while rev <= ts[i]:
                pay(rev)
                rev += week
        mae, net = (E if st == "eval" else C if st == "classic" else G)
        a, x = mae[i], net[i]
        if st in ("eval", "classic"):
            lost = bal - a <= -.05 * S or a >= .03 * S
        else:
            mdd = max(mdd, hwm - (bal - a))
            lost = bal - a <= hwm - .08 * S or a >= .05 * S
        if lost:
            ev.append((ex[i], -fee))
            buys += 1
            if st != "eval":
                back = st
            enter("eval", ex[i])
            continue
        bal += x
        if st == "eval":
            if bal >= .10 * S:
                enter(back, ex[i])
        elif st == "classic":
            if bal >= .03 * S:
                pay(ex[i])
                enter("grow", ex[i])
        else:
            hwm = max(hwm, bal)
            if st == "grow":
                caps.append(min(x, .015 * S))
                tot = sum(caps)
                if (ex[i] - t0 >= np.timedelta64(90, "D") and bal >= .06 * S and tot >= .06 * S and max(caps) <= .2 * tot
                        and calmar(ex[i]) >= 1.75):
                    pay(ex[i])
                    enter("pro", ex[i])
                    pros += 1
    if st != "eval":
        while rev <= np.datetime64(hi):
            pay(rev)
            rev += week
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    s = np.concatenate([[0.0], np.cumsum([a for _, a in sorted(ev, key=lambda z: z[0])])])
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    y = s[-1] / yrs
    import scripts.cfddeep_firm_20261217 as FM
    return (y * (1 - FM.FX) if y > 0 else y), dip, buys, pros, {k: v / yrs for k, v in paid_by.items()}


def arrays(er, rf, rg, cost):
    tf, te = frame(NC, rf, er, cost[0])
    tg, _ = frame(NP, rg, er, cost[1])
    f = lambda t: (t.mae_usd.to_numpy(), t.net_pnl.to_numpy())
    z = lambda c: tf[c].dt.tz_convert(None).to_numpy()
    assert len(tf) == len(te) == len(tg)
    return z("entry_ts"), z("exit_ts"), f(te), f(tf), f(tg)


def score(cell):
    import scripts.cfdimprove_20261217 as CI
    a = arrays(*cell, COSTS[0])
    v = [sim(*a, lo, hi, *PLANS["60/40"])[0] for lo, hi in CI.YRS.values()]
    return cell, float(np.mean(sorted(v)[:3]))


def full(job):
    cell, cost, plan = job
    a = arrays(*cell, cost)
    return job, {w: sim(*a, lo, hi, *PLANS[plan]) for w, (lo, hi) in SB.WINS.items()}


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    O.F3.P.update({n: (O.PROG[n][0], 8, .01, "slot") for n in (NC, NP)})
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: (("OD", 575), 0.125, 8) for n in (NC, NP)}}
    for n in (NC, NP):
        A.SET[n] = (False, .01, 0)
        CI.LEV[n] = 8
    O.K2.setup()
    with mp.get_context("fork").Pool(4) as p:
        sc = dict(p.imap_unordered(score, list(it.product(ER, RF, RG)), chunksize=2))
        best = max(sorted(sc), key=lambda c: round(sc[c], 6))
        top = sorted(sc, key=lambda c: -sc[c])[:5]
        print(f"CFDVANTA: {len(sc)} cells, choice (challenge/Classic/Grow+Pro risk) {best} score {sc[best]:,.0f}; next: "
              + "; ".join(f"{c} {sc[c]:,.0f}" for c in top[1:]))
        for (cell, cost, plan), o in p.map(full, [(best, c, q) for q in PLANS for c in COSTS], chunksize=1):
            r = o["2024-26"]
            print(f"  {plan:6s} +{cost[0]:.0f}/+{cost[1]:.0f} pt | " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS)
                  + f" | cash {r[1]:>7,.0f} ratio {r[0] / r[1]:>5.1f} | bought {r[2]:>3d}, reached Pro {r[3]} | $/yr from "
                  + ", ".join(f"{k} {v:,.0f}" for k, v in r[4].items()))


if __name__ == "__main__":
    main()
