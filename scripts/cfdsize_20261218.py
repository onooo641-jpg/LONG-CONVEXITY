"""CFDSIZE (docs/PREREG_CFDSIZE_20261218.md): the CFD shortlist at smaller account sizes.

Fees per size: docs/jx_runs/cfdsize_fees.json {program: {size: list price}} from propfirmmatch (render cfd73), scaled
to the program's priced 100K fee. FundingPips at the official leverage (challenge 1:20, funded 1:5) and a $500 minimum
payout (bank/Rise). Everything else as CFDIMPROVE.

    uv run python -u -m scripts.cfdsize_20261218 | tee docs/jx_runs/cfdsize_20261218.txt
"""
from __future__ import annotations

import json
import multiprocessing as mp
import os

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

SIZES = (5_000, 10_000, 25_000, 50_000, 100_000)
DISC = os.environ.get("VMODE") == "disc"
FEES = json.load(open("docs/jx_runs/cfdsize_fees_disc.json" if DISC else "docs/jx_runs/cfdsize_fees.json"))
_G = {}


def one(n):
    c, c13 = _G["c"], _G["c13"]
    h2, er, _ = A.SET[n]
    choice = CI.choices()[n]
    base, lev, _, _ = F3.P[n]
    fp = n.startswith("FundingPips")
    lev_f, lev_e = (5, 20) if fp else (CI.LEV[n], CI.LEV[n])
    raw = dict(FEES.get(n, {}))
    l100 = raw.pop("list100", None)
    lst = {int(k): v for k, v in raw.items()}
    out = [f"== {n}" + ("  (challenge 1:20, funded 1:5, $500 min payout)" if fp else "")]
    rows = []
    recs = CI.days(c, choice, h2, False)
    recs13 = CI.days(c13, choice, h2, False)
    for size in SIZES:
        if size not in lst or 100_000 not in lst:
            out.append(f"    {size // 1000:>4}K  no list price")
            continue
        fee = base["fee"] * lst[size] / (l100 or lst[100_000])
        rules = dict(base, size=size, fee=fee, evals=[dict(e) for e in base["evals"]], funded=dict(base["funded"]))
        if fp:
            rules["funded"]["min_pay"] = max(rules["funded"].get("min_pay", 0.0), 500.0 / size, .01)
        tf, te = CI.frame(recs, rules, lev_f, .01), CI.frame(recs, rules, lev_e, er)
        te = te if (er != .01 or fp) else None
        y24 = CI.firm_sim2(tf, rules, *CI.WINS["24-26"], te=te)[0]
        y16 = CI.firm_sim2(tf, rules, *CI.WINS["16-20"], te=te)[0]
        y21, dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[:2]
        t13, e13 = CI.frame(recs13, rules, lev_f, .01), CI.frame(recs13, rules, lev_e, er)
        y13 = CI.firm_sim2(t13, rules, "2013-01-01", "2016-01-01", te=e13 if te is not None else None)[0]
        rows.append((size, fee, y24, dip, y16, y13))
    r100 = next((r for r in rows if r[0] == 100_000), None)
    roi100 = r100[2] / r100[3] if r100 and r100[3] > 0 else float("nan")
    for size, fee, y24, dip, y16, y13 in rows:
        roi = y24 / dip if dip > 0 else float("nan")
        ok = roi >= .8 * roi100 and y16 >= 0 and y13 >= 0
        out.append(f"    {size // 1000:>4}K  fee {fee:>6,.0f}  24-26 {y24:>8,.0f}/yr  cash {dip:>6,.0f}  ROI {roi:>5.1f}x"
                   f"  ({roi / roi100:>4.0%} of 100K)  16-20 {y16:>8,.0f}  13-15 {y13:>8,.0f}  {'SIMILAR' if ok else '-'}")
    return "\n".join(out)


def main():
    F3.setup()
    CI.EMERG = float("inf")
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    _G.update(c=c, c13=c13)
    if DISC:
        print("DISCOUNTED fees (promo prices listed on propfirmmatch 2026-12-18; temporary).")
    print("CFDSIZE: per account, 2024-26 $/yr after split, cash = max hole 2021-26, ROI = $/yr / cash.\n")
    with mp.get_context("fork").Pool(min(len(A.SET), os.cpu_count() or 4)) as p:
        for o in p.map(one, list(A.SET)):
            print(o + "\n")


if __name__ == "__main__":
    main()
