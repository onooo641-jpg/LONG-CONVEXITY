"""CFDPAP Addendum A (docs/PREREG_CFDPAP_20261223.md): stress of the pay-after-pass results on 2024-26 ticks.

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 CFDCOMM_EVAL=1 uv run python -u -m scripts.cfdpap_20261223
"""
from __future__ import annotations

import copy
import multiprocessing as mp
import os

import scripts.cfdfirms4_20261221 as F4
import scripts.cfdfirms4b_20261221 as SB

F3, L = SB.F3, SB.L
RISK = {"ForReal PAP 1-Step 200K lev4": (.0075, .005), "ForReal PAP 1-Step 200K lev12": (.02, .0075),
        "ForReal PAP 1-Step 100K lev4": (.0075, .005), "FundingRock PAYP 200K lev4 [needs port]": (.0075, .005)}
B = os.environ.get("CFDPAP_BATCH", "30")
if B != "30":        # e.g. CFDPAP_BATCH=32 CFDPAP_ONLY="lev4,lev12": risks from the grid's own choice file
    RISK = {a: (float(b), float(c)) for a, b, c in (x.rstrip().split("|") for x in open(f"docs/jx_runs/cfdrescue_b{B}_choice.txt"))}
    RISK = {n: v for n, v in RISK.items() if any(k in n for k in os.environ.get("CFDPAP_ONLY", "").split(","))}
if os.environ.get("CFDPAP_HEX"):        # CFDSCAN Addendum C: real leverage 8/4, funded risk from the variable, list price rows added
    for t in ("", " 8+4"):
        a = f"Hex 2-Step Classic 200K lev4{t}"
        F4.BATCH[B][a + " $921"] = ({**F4.BATCH[B][a][0], "fee": 921.0}, *F4.BATCH[B][a][1:])
    RISK = {n: (.015, float(os.environ["CFDPAP_HEX"])) for n in F4.BATCH[B] if n.startswith("Hex 2-Step Classic 200K lev4")}
SPLIT = float(os.environ.get("CFDPAP_SPLIT", .8))
S = ["S0 none", "S1 +1 pt", "S2 +2 pt", "S3 $6/lot", "S4 payout <= 10%", "S5 payout <= 5%", "S6 payout <= $10K", "S7 80% split", "S8 funded 3% trailing",
     "S9 one payout only", "S10 +2 pt and <= 5%"]
COST = {"S1": 1, "S2": 2, "S3": 6, "S10": 2}


def stressed(F, s):
    F, k = copy.deepcopy(F), s.split()[0]
    fu = F["funded"]
    cap = {"S4": .10 * F["size"], "S5": .05 * F["size"], "S10": .05 * F["size"], "S6": 1e4}.get(k)
    if cap:
        fu["caps"] = [cap] * 500
    if k == "S7":
        fu["split"] = SPLIT
    if k == "S8":
        fu.update(dd=.03, trail=True, lock=0.0)
    if k == "S9":
        fu["floor_after_pay"] = 1e-9          # floor at the start with the balance at zero: the next trade ends the account
    return F


def one(job):
    n, s = job
    import scripts.cfdboost_20261218 as BO
    if os.environ.get("CFDPAP_HEX"):
        BO.LEV_EF[n] = (8, 4)
    F3.P[n] = (stressed(F3.P[n][0], s), *F3.P[n][1:])
    c = COST.get(s.split()[0], 0)
    BO.COMM[n], BO.COMM_USD[n] = (1.0 if c else 0.0), float(c)
    v = L.vname(("A1", None))
    L.FINAL.pop(n, None)
    L._G["dr"] = {"A1": L._G["dr4"][v]}
    SB.BK.O._G["firm"], SB.BK.O._G["add"] = n, ()
    tf, te, rules = L.frames_lever(n, None, "none", 1.0, True)
    R = L.rules_with(rules, None, "flat", .01, None)
    o = {w: L._G["sim"](tf, R, lo, hi, events=True, te=te) for w, (lo, hi) in SB.WINS.items()}
    p = [a for _, a in o["2024-26"][4] if a > 0]
    return job, {w: (r[0], r[1]) for w, r in o.items()}, len(p), max(p, default=0), sum(p), o["2024-26"][2]


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    F3.P.update({n: F4.BATCH[B][n] for n in RISK})
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: (("OD", 575), 0.125, 8) for n in RISK}}
    for n in RISK:
        A.SET[n] = (False, RISK[n][0], 0)
        CI.LEV[n] = F3.P[n][1]
    SB.BK_main_setup()
    for n in RISK:
        L._G["best"][n] = (RISK[n][1], RISK[n][0], "none")
    with mp.get_context("fork").Pool(4, maxtasksperchild=1) as p:
        for (n, s), o, k, mx, tot, buys in p.imap(one, [(n, s) for n in RISK for s in S], chunksize=1):
            y, cash = o["2024-26"]
            ok = y >= 1e4 and y / max(cash, 1) >= 2 and min(o["2021-23"][0], o["2016-20"][0]) >= 0
            print(f"  {n:40s} {s:22s} " + " ".join(f"{o[w][0]:>8,.0f}" for w in SB.WINS)
                  + f"  cash {cash:>6,.0f}  bought {buys:>2d} payouts {k:>2d} biggest {mx:>7,.0f} ({mx / max(tot, 1):.0%})  {'pass' if ok else 'fail'}", flush=True)


if __name__ == "__main__":
    main()
