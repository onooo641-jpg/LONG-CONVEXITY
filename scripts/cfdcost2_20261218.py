"""CFDCOST2 (docs/PREREG_CFDCOST2_20261218.md): re-pick f/k per CFD account at ~2x model cost (real-tick cost).

    uv run python -u -m scripts.cfdcost2_20261218 | tee docs/jx_runs/cfdcost2_20261218.txt
"""
from __future__ import annotations

import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

FS = (.10, .125, .15, .175, .20)
KS = (6, 8, 10)
CM = 2.0
_G = {}


def yrs_w3(n, choice, h2, er, cm):
    """Mean of the 3 worst calendar years 2016-23 at cost cm (selection uses nothing after 2023)."""
    c = _G["c"]
    rules, _, _, _ = F3.P[n]
    lev = CI.LEV[n]
    recs = CI.days(c, choice, h2, False)
    tf = CI.frame(recs, rules, lev, .01, cm)
    te = CI.frame(recs, rules, lev, er, cm) if er != .01 else None
    yv = [CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
    win = {w: CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
    return float(np.mean(sorted(yv)[:3])), win


def one(n):
    h2, er, _ = A.SET[n]
    fam, f0, k0 = CI.choices()[n]
    res = {}
    for f, k in itertools.product(FS, KS):
        res[(f, k)] = yrs_w3(n, (fam, f, k), h2, er, CM)
    best = max(res, key=lambda x: (round(res[x][0], 6), x == (f0, k0)))
    _, w_new1 = yrs_w3(n, (fam, best[0], best[1]), h2, er, 1.0)
    _, w_old1 = yrs_w3(n, (fam, f0, k0), h2, er, 1.0)
    old, new = res[(f0, k0)], res[best]
    y_old, y_new = old[1]["24-26"], new[1]["24-26"]
    passed = (best != (f0, k0) and y_new >= 1.10 * y_old and new[1]["16-20"] >= 0 and w_new1["24-26"] >= w_old1["24-26"])
    out = [f"== {n}  {fam[0]}{fam[1]}  adopted f{f0} k{k0}  ->  chosen f{best[0]} k{best[1]}"]
    for (f, k), (w3, win) in sorted(res.items()):
        mark = " <adopted" if (f, k) == (f0, k0) else (" <chosen" if (f, k) == best else "")
        out.append(f"    f{f:<5} k{k:<3} worst3(16-23) {w3:>9,.0f}  $/yr 16-20/21-23/24-26 "
                   + " / ".join(f"{win[w]:>8,.0f}" for w in CI.WINS) + mark)
    out.append(f"    at 2x cost 24-26: adopted {y_old:,.0f}  chosen {y_new:,.0f} ({y_new / y_old if y_old else np.nan:.2f}x);"
               f"  at 1x cost 24-26: adopted {w_old1['24-26']:,.0f}  chosen {w_new1['24-26']:,.0f}"
               f"  -> {'ADOPT new setting' if passed else 'KEEP adopted'}")
    return "\n".join(out)


def main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = A.leg_audit
    A.AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    A.OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
    _G["c"] = c
    print(f"CFDCOST2: f x k grid at cost x{CM} (real-tick estimate), choice on worst-3 years 2016-23, judged 2024-26.\n")
    with mp.get_context("fork").Pool(min(len(A.SET), os.cpu_count() or 4)) as p:
        for o in p.map(one, list(A.SET)):
            print(o + "\n")


if __name__ == "__main__":
    main()
