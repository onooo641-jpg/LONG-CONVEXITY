"""CFDOTHER (docs/PREREG_CFDOTHER_20261223.md): the CFD bot at Propr Max, Vanta Classic and Crypto Fund Trader.

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 CFDCOMM_EVAL=1 \
        uv run python -u -m scripts.cfdother_20261223
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp

import numpy as np

import scripts.cfdfirms4b_20261221 as SB
import scripts.cfdkeep2_20261223 as K2
from scripts.cfddeep_firms_20261217 import ev, fu

F3, L = SB.F3, SB.L
K = 100_000.0


def vanta(fee, split):
    g = fu(.05, .08, ("every", 7), split=split * 1.3, trail=True, lock=99.0, basis="balance", paid_hwm=True)
    return dict(size=K, fee=fee, evals=[ev(.10, .03, .05)], funded=fu(.03, .05, ("every", 7), split=split, paid_hwm=True),
                live=dict(after=10**9, bal=.03, cooldown=0, funded=g))


PROG = {   # name -> (rules, sizing leverage, base cost in points, payout thresholds)
    "Propr 1-Step Max 50K": (dict(size=50_000.0, fee=495.0, evals=[ev(.10, .03, .05)],
                                  funded=fu(.03, .05, ("ondemand", 0, 0.0, 0.0))), 8, .5, (.02, .04, .06)),
    "Vanta Classic 100K 100/0": (vanta(1099.0, 1.0), 8, 0.0, (None,)),
    "Vanta Classic 100K 60/40": (vanta(549.0, .6), 8, 0.0, (None,)),
    "CFT 1-Phase Pro 100K": (dict(size=K, fee=689.0, evals=[ev(.12, .03, .05)],
                                  funded=fu(.03, .05, ("every", 10), min_days=7)), 8, 2.5, (None,)),
    "CFT 2-Phase 100K": (dict(size=K, fee=660.0, evals=[ev(.08, .05, .10), ev(.05, .05, .10)],
                              funded=fu(.05, .10, ("every", 21), min_days=15)), 8, 2.5, (None,)),
}
ER, RF = (.005, .0075, .01, .015), (.005, .0075, .01)


def run(job):
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    n, er, rf, thr, extra, full = job
    c = PROG[n][2] + extra if n in PROG else 0.0
    L._G["best"][n] = (rf, er, "none")
    BO.COMM[n], BO.COMM_USD[n] = (1.0 if c else 0.0), float(c)
    L.FINAL.pop(n, None)
    L._G["dr"] = {"A1": L._G["dr4"][L.vname(("A1", None))]}
    SB.BK.O._G["firm"], SB.BK.O._G["add"] = n, ()
    tf, te, rules = L.frames_lever(n, None, "none", 1.0, True)
    R = L.rules_with(rules, thr, "flat", rf, None)
    if not full:
        v = [L._G["sim"](tf, R, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
        return job, float(np.mean(sorted(v)[:3]))
    o = {w: L._G["sim"](tf, R, lo, hi, events=True, te=te) for w, (lo, hi) in SB.WINS.items()}
    return job, ({w: x[:4] for w, x in o.items()}, BO.first_pay(tf, te, R))


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    F3.P.update({n: (r, lev, .01, "CFDOTHER") for n, (r, lev, _, _) in PROG.items()})
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: (("OD", 575), 0.125, 8) for n in PROG}}
    for n in PROG:
        A.SET[n] = (False, .01, 0)
        CI.LEV[n] = PROG[n][1]
    K2.setup()
    jobs = [(n, er, rf, t, 0.0, False) for n in PROG for er, rf, t in it.product(ER, RF, PROG[n][3])]
    with mp.get_context("fork").Pool(4) as p:
        sc = dict(p.imap_unordered(run, jobs, chunksize=2))
        best = {n: max((j for j in jobs if j[0] == n), key=lambda j: round(sc[j], 6)) for n in PROG}
        print(f"CFDOTHER: {len(jobs)} cells; choice = best mean of the 3 worst years 2016-23 at base cost; 2024-26 on ticks")
        full = [(K2.FX2, .0075, .005, None, 0.0, True)] + [(*best[n][:4], x, True) for n in PROG for x in (0.0, 2.0, 5.0)]
        for (n, er, rf, t, x, _), (o, fp) in p.map(run, full, chunksize=1):
            y, cash = o["2024-26"][:2]
            print(f"  {n:46s} {er:.2%}/{rf:.2%} pay {t or 0:.0%} +{x:.0f}pt | " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS)
                  + f" | cash {cash:>7,.0f} ratio {y / cash if cash else 0:>5.1f} bought {o['2024-26'][2]:>3d} payouts {o['2024-26'][3]:>3d}"
                  + f" | 1st pay {fp[0]:.0f}/{fp[1]:.0f} d, never {fp[4]:.0%}"
                  + ("" if n not in PROG else f" | score {sc[best[n]]:,.0f}" if not x else ""))


if __name__ == "__main__":
    main()
