"""CFDDEEP Stage 1 + Stage 2 for the firms that passed the Stage 0 screen (docs/PREREG_CFDDEEP_20261217.md).
Rule shapes from docs/jx_runs/cfddeep_stage0_group{A..D}.md (official page or official search extract unless marked
3P). EUR fees converted at 1.10 (assumed). Programs with no known price are not priced.

    uv run python -m scripts.cfddeep_firms_20261217 | tee docs/jx_runs/cfddeep_firms_20261217.txt
    CFDDEEP_SAFE=1 uv run python -m scripts.cfddeep_firms_20261217 | tee docs/jx_runs/cfddeep_firms_safe_20261217.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import os
import sys

import numpy as np

import scripts.cfddeep_20261217 as X
from scripts.cfddeep_firm_20261217 import firm_sim

C = X.C
K = 100_000


def ev(target, daily, dd, trail=False, lock=0.0, min_days=0, basis="equity"):
    return dict(target=target, daily=daily, dd=dd, trail=trail, lock=lock, min_days=min_days, basis=basis)


def fu(daily, dd, mode, split=.8, trail=False, lock=0.0, basis="equity", **kw):
    return dict(daily=daily, dd=dd, trail=trail, lock=lock, basis=basis, mode=mode, split=split, **kw)


# name -> (rules, leverage, risk cap per trade or None, note)
FIRMS = {
    "FTMO 2-Step 100K": (dict(size=K, fee=594.0, refund_after=1, evals=[ev(.10, .05, .10, min_days=4), ev(.05, .05, .10, min_days=4)],
                              funded=fu(.05, .10, ("every", 14))), 30, None, "EUR 540; refund with 1st reward; 2-min news window"),
    "FTMO 1-Step 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .03, .10, trail=True, basis="balance")],
                              funded=fu(.03, .10, ("every", 14), split=.9, trail=True, basis="balance", cons=.5)), 30, None,
                         "EUR 499; EOD trailing (lock assumed at start); best day 50%"),
    "FundingPips 2-Step Std 100K": (dict(size=K, fee=529.0, evals=[ev(.08, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                         funded=fu(.05, .10, ("every", 14))), 20, None, "fee 3P; refund at 4th reward not modelled"),
    "E8 One 100K": (dict(size=K, fee=443.0, evals=[ev(.06, .03, .04, trail=True, basis="balance")],
                         funded=fu(.03, .04, ("ondemand", 0, 0, .015), trail=True, basis="balance", cons=.4)), 15, None,
                    "fee 3P mid ($398-488); split 80% assumed (up to 100%)"),
    "E8 Pro 100K": (dict(size=K, fee=568.0, evals=[dict(ev(.08, .025, .08), day_cap=.02)],
                         funded=fu(.025, .08, ("ondemand", 0, 0, .01), pay_frac=.5, day_cap=.02, floor_after_pay=0.0)), 15, None,
                    "official: 2% daily profit cap; each payout 50% out, 50% kept; floor moves to start after 1st payout"),
    "BrightFunded 1-Step Daily 100K": (dict(size=K, fee=547.0, evals=[ev(.10, .03, .06, trail=True)],
                                            funded=fu(.03, .06, ("ondemand", 0, 0, .011), trail=True, buffer=.01, after="reset")), 20, None,
                                       "EUR 497 list; new account (trail restarts) after each payout"),
    "FunderPro Classic 100K": (dict(size=K, fee=539.0, refund_after=1, evals=[ev(.10, .05, .10), ev(.05, .05, .10)],
                                    funded=fu(.05, .10, ("ondemand", 0, 0, .01))), 20, None, "fee 3P; refund on 1st reward"),
    "FT+ 1-Step Express 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .04, .06, trail=True)],
                                     funded=fu(.04, .06, ("every", 7), trail=True, min_pay=.0005)), 20, None, "fee 3P"),
    "Ment 1-Step Static 100K": (dict(size=K, fee=975.0, evals=[ev(.15, .04, .06)],
                                     funded=fu(.04, .06, ("every", 30), split=.75, cons=.33)), 20, None, "fee 3P (750-1,105); target 15% (or 10%)"),
    "WSFunded Rapid 100K": (dict(size=K, fee=559.0, evals=[ev(.10, .04, .06)], funded=fu(.04, .06, ("every", 10))), 20, None,
                            "fee 3P; payout timing conflicts (10 d official)"),
    "Funded Squad 1-Step Lite 100K": (dict(size=K, fee=729.0, evals=[ev(.10, .03, .07)], funded=fu(.03, .07, ("every", 14), split=.9)),
                                      20, None, "fee 3P; target 10% assumed"),
    "ThinkCapital Bolt 100K": (dict(size=K, fee=899.0, evals=[], funded=fu(.03, .06, ("every", 14), trail=True, cons=.2, min_pay=.06)),
                               20, None, "EA on Bolt platform unconfirmed; first payout needs +6% (applied to every payout)"),
    "CTI 1-Step 100K": (dict(size=K, fee=449.0, evals=[ev(.08, 1.0, .05, trail=True, lock=1e9, basis="balance", min_days=3)],
                             funded=fu(1.0, .05, ("every", 30), trail=True, lock=1e9, basis="balance", min_pay=.02, min_days=7)), 20, None,
                        "no lock found (never locks); monthly; 'one-sided bets' clause"),
    "CTI 2-Step 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .05, .10), ev(.05, .05, .10)], funded=fu(.05, .10, ("every", 30))), 20, None,
                        "monthly; 'one-sided bets' clause"),
    "The5ers High Stakes 100K": (dict(size=K, fee=545.0, evals=[ev(.08, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                      funded=fu(.05, .10, ("every", 14), caps=[4000.0] * 1000, min_pay=.005)), 20, None,
                                 "EA needs written pre-approval; $4K cap per payout (excess removed: conservative)"),
    "FXIFY 2-Phase Classic 100K": (dict(size=K, fee=599.0, evals=[ev(.10, .04, .10, min_days=4), ev(.05, .04, .10, min_days=4)],
                                        funded=fu(.04, .10, ("every", 14), cons=.25)), 20, None, "EA pre-approval; fee 3P"),
    "Goat 1-Step 100K": (dict(size=K, fee=678.0, evals=[ev(.10, .03, .06)], funded=fu(.03, .06, ("every", 14))), 10, None,
                         "VPS/VPN banned (run on own PC); $3K daily profit cap"),
    "Goat 2-Step GOAT 100K": (dict(size=K, fee=480.0, evals=[ev(.08, .04, .10), ev(.06, .04, .10)], funded=fu(.04, .10, ("every", 14))),
                              10, None, "VPS/VPN banned; fee 3P"),
    "Lark 1-Step Max 100K": (dict(size=K, fee=599.0, evals=[ev(.12, .05, .12)], funded=fu(.05, .12, ("every", 14), float_cap=.01)), 20, .01,
                             "trade losing >1% = hard breach on funded; no MT4/MT5"),
    "Monevis 1-Step 100K": (dict(size=K, fee=385.0, evals=[ev(.10, .03, .06)], funded=fu(.03, .06, ("every", 7), split=.85)), 20, None,
                            "fee 3P; 45-day eval limit not modelled; 11 PFM warnings"),
    "PipFarm Classic 100K": (dict(size=K, fee=490.0, evals=[ev(.12, .03, .06)], funded=fu(.03, .06, ("every", 30), split=.7)), 20, None,
                             "delisted by PFM; Pip Protector size unknown"),
    "Atlas Instant 100K": (dict(size=K, fee=635.0, evals=[], funded=fu(.03, .05, ("every", 14), trail=True, lock=1e9, basis="balance",
                                                                       cons=.2, float_cap=.02)), 20, None, "EOD trailing never locks; 2% floating close"),
    "AquaFunded Instant Pro 50K": (dict(size=50_000, fee=305.0, evals=[], funded=fu(.03, .06, ("every", 14), trail=True, lock=1e9, cons=.2)),
                                   20, None, "Malaysia: instant only, $50K cap; no lock found"),
    "TFW Rapid PRO 100K": (dict(size=K, fee=1133.0, evals=[], funded=fu(.03, .06, ("ondemand", 5, .005, .05), trail=True, lock=-.03,
                                                                        min_pay=.01, caps=[5000.0, 5000.0], float_cap=.01)), 10, .01,
                           "reference (Stage 2 done in cfddeep_20261217)"),
}
S1 = ("OD1000", 60, 4, 955)
R_CAP = (.0025, .005, .0075, .009)
R_FREE = (.005, .0075, .01, .015, .02, .03)
SAFE = os.environ.get("CFDDEEP_SAFE") == "1"   # Addendum C: risk <= 1% per trade (sys.argv is reset by an import)


def risks(name):
    rules, lev, cap, _ = FIRMS[name]
    if cap is not None:
        return R_CAP
    lim = min([rules["funded"]["daily"]] + [e["daily"] for e in rules["evals"]])
    return tuple(r for r in R_FREE if r < lim and (not SAFE or r <= .01))


def job(cell):
    rule, S, k, flat = cell
    b = C.base(X.rows(rule, S, k, flat))
    out = {}
    for n, (rules, lev, cap, _) in FIRMS.items():
        for rk in risks(n):
            t = X.trades(b, rules["size"], lev, rk, S)
            out[(n, rk)] = {w: firm_sim(t, rules, lo, hi)[:2] for w, (lo, hi) in X.WIN.items()}
    return cell, out


def init_worker():
    C.init()


def main() -> int:
    cells = list(it.product(X.RULES, X.SS, X.KS, X.FLATS))
    with mp.Pool(initializer=init_worker) as pool:
        res = dict(pool.map(job, cells, chunksize=2))
    C.init()
    if SAFE:
        print("Addendum C discretion-safe variant: risk <= 1% per trade.")
    print("CFDDEEP firms: Stage 1 (fixed config OD 10:00, S 60, k 4, flat 15:55, risk min(0.9%, cap)) and Stage 2 (grid,"
          " chosen on mean(2016-20, 2021-23) with both >= 0, ODF excluded; 2024-26 read once). $/yr per account, list fee.\n")
    print(f"{'program':<32}{'S1 16-20':>9}{'21-23':>8}{'24-26':>8}  S1 | S2 chosen cell -> 16-20 / 21-23 / 24-26, cash, ROI,"
          " 2x, nbrs -> verdict")
    rows_out = []
    for n, (rules, lev, cap, note) in FIRMS.items():
        rs = risks(n)
        r1 = min(.009, cap) if cap else .009
        r1 = min(rs, key=lambda r: abs(r - r1))
        s1 = res[S1][(n, r1)]
        kill = (s1["16-20"][0] + s1["21-23"][0]) <= 0 and s1["24-26"][0] <= 0
        line = f"{n:<32}" + "".join(f"{s1[w][0]:>8,.0f} " for w in X.WIN) + (" KILL" if kill else " ok  ")
        if kill:
            print(line + f" | -  ({note})")
            continue
        allc = [(c, r) for c in cells for r in rs]
        val = {(c, r): res[c][(n, r)] for c, r in allc}
        sel = [x for x in allc if x[0][0] != "ODF1000" and val[x]["16-20"][0] >= 0 and val[x]["21-23"][0] >= 0]
        if not sel:
            print(line + f" | no eligible cell -> FAIL  ({note})")
            continue
        sc = lambda x: (val[x]["16-20"][0] + val[x]["21-23"][0]) / 2
        (rule, S, k, flat), rk = best = max(sel, key=sc)
        t = X.trades(C.base(X.rows(rule, S, k, flat)), rules["size"], lev, rk, S)
        j = {w: firm_sim(t, rules, lo, hi) for w, (lo, hi) in X.WIN.items()}
        j2 = firm_sim(t, rules, *X.WIN["24-26"], cm=2.0)
        si, ki, ri = X.SS.index(S), X.KS.index(k), rs.index(rk)
        nb = [val[((rule, X.SS[a], X.KS[b], flat), rs[c])]["24-26"][0]
              for a, b, c in it.product(range(si - 1, si + 2), range(ki - 1, ki + 2), range(ri - 1, ri + 2))
              if 0 <= a < len(X.SS) and 0 <= b < len(X.KS) and 0 <= c < len(rs) and (a, b, c) != (si, ki, ri)]
        nbm = float(np.median(nb))
        y, dip = j["24-26"][0], j["24-26"][1]
        ok = j["21-23"][0] >= 0 and y >= 3000 and dip > 0 and y / dip >= .49 and j2[0] > 0 and nbm > 0
        import scripts.cfddeep_robust_20261217 as RB
        b0 = C.base(X.rows(rule, S, k, flat))
        sl = firm_sim(RB.slip(X.trades(b0, rules["size"], lev, rk, S), b0, 2, S), rules, *X.WIN["24-26"])[0]
        bu, pa = j["24-26"][2] / X.YRS["24-26"], j["24-26"][3] / X.YRS["24-26"]
        print(line + f" | {rule} S{S} k{k} f{flat // 60}:{flat % 60:02d} r{rk:.2%} -> " + " / ".join(f"{j[w][0]:,.0f}" for w in X.WIN)
              + f", cash {dip:,.0f}, ROI {y / dip if dip else 0:.0%}, 2x {j2[0]:,.0f}, slip2 {sl:,.0f}, nbrs {nbm:,.0f}, buys {bu:.1f}/yr, pays {pa:.1f}/yr"
              + f" -> {'PASS' if ok else 'fail'}  ({note})")
        rows_out.append((n, y, dip, ok))
    print("\nPASS list by 2024-26 $/yr: " + "; ".join(f"{n} ${y:,.0f} (cash ${d:,.0f})"
                                                     for n, y, d, ok in sorted(rows_out, key=lambda r: -r[1]) if ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
