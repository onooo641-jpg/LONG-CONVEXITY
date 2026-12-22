"""CFDBOOK (docs/PREREG_CFDBOOK_20261221.md): combined cash need and $/yr of the six CFD accounts run together.

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdbook_20261221
"""
from __future__ import annotations

import ast
import os
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdlever_20261219 as L
import scripts.cfdopen2_20261221 as O
import scripts.cfdquote_20261221 as Q

assert L.QUOTE == "prev"
END = "2026-10-29"
WINS = {"2021-26 (dashboard cash window)": ("2021-01-01", END), "2024-26": ("2024-01-01", END),
        "2016-20": ("2016-01-01", "2021-01-01")}
STARTS = [d.strftime("%Y-%m-%d") for d in pd.date_range("2021-01-01", "2025-12-01", freq="MS")]
FSQ_CASH = 8019


def dip(ev):
    s = np.concatenate([[0.0], np.cumsum([a for _, a in sorted(ev, key=lambda x: x[0])])])
    return max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)


AUD4 = os.environ.get("CFDAUDIT4", "")      # letters A/C of docs/PREREG_CFDAUDIT4_20261222.md (B = env CFDUS100=1)
NOW = {**Q.AFTER, "WSFunded Ultra 2-Phase 100K": ("A1", None), "Finotive 1-Phase Pro 100K": ("A1", None)}   # A
RULES4 = {                                   # C: per firm, {"evals": [dict updates per phase], "funded": dict updates}
    # Finotive terms 7.8.3 / 7.21 / 7.22 (render cfd54): 3 profitable days >= 0.5% in the 1-Step (Pro) challenge;
    # funded: open loss >= 2% of size -> strike, that cycle paid at 10%; 5 strikes close the account.
    "Finotive 1-Phase Pro 100K": {"evals": [dict(min_pd=3, pd_pct=.005)], "funded": dict(strike=(.02, 5, .10))},
    "Finotive 1-Phase 100K": {"evals": [dict(min_pd=3, pd_pct=.005)], "funded": dict(strike=(.02, 5, .10))},
    # FunderPro Classic card (render cfd68/74): 4 min trading days per phase; rewards bi-weekly, first after 14 days
    # (no-min-days and 7-day first reward are paid add-ons, render cfd72).
    "FunderPro Classic 100K": {"evals": [dict(min_days=4), dict(min_days=4)], "funded": dict(mode=("every", 14))},
}


def patch4(n, R):
    p = RULES4.get(n)
    if "C" not in AUD4 or not p:
        return R
    R = dict(R)
    R["evals"] = [{**ev, **(p.get("evals") or [{}] * len(R["evals"]))[k]} for k, ev in enumerate(R["evals"])]
    R["funded"] = {**R["funded"], **p.get("funded", {})}
    for k in ("fee", "refund_after"):
        if k in p:
            R[k] = p[k]
    return R


def acct(n):
    import scripts.cfdaudit_20261218 as A
    e, H = (NOW if "A" in AUD4 else Q.AFTER)[n]
    v = L.vname((e, H))
    L.FINAL.clear()
    if H is not None:
        L.FINAL[n] = f"C{H:g}"
    L._G["dr"] = {L.FINAL.get(n, "A1"): L._G["dr4"][v]}
    O._G["firm"], O._G["add"] = n, ()
    er, payx, sizer, orb = L._G["lever"].get(n, (None, None, "flat", "none"))
    tf, te, rules = L.frames_lever(n, er, orb, 1.0, True)
    rf = L._G["best"].get(n, (.01, A.SET[n][1], "none"))[0]
    R = patch4(n, L.rules_with(rules, payx, sizer, rf, L.RF_CAP.get(n)))
    out = {}
    for w, (lo, hi) in WINS.items():
        r = L._G["sim"](tf, R, lo, hi, events=True, te=te)
        out[w] = (r[0], r[1], r[4])
    out["starts"] = {s: L._G["sim"](tf, R, s, END, events=True, te=te)[4] for s in STARTS}
    return n, out


def main():
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(L.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    L._G["dr4"] = L.load_dr4(t)
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    import scripts.cfdregime_20261221 as RG
    RG._G["mult"], RG._G["cap"] = {}, 9.9           # regime multiplier off (x1)
    CI.frame = O.frame_cap                      # FunderPro funded margin cap
    with mp.get_context("fork").Pool(4) as p:
        res = dict(p.map(acct, list(Q.AFTER)))
    print("CFDBOOK: six CFD accounts (current settings, 2024-26 tick replay with the bot's quote rule, cost x1) run "
          "together; cash = deepest hole of the merged fee/payout stream\n")
    for w in WINS:
        print(w)
        tot_y, tot_d, allev = 0.0, 0.0, []
        for n, o in res.items():
            y, d, ev = o[w]
            tot_y += y
            tot_d += d
            allev += ev
            print(f"   {n:52s} $/yr {y:>8,.0f}   cash alone {d:>7,.0f}")
        print(f"   {'six accounts':52s} $/yr {tot_y:>8,.0f}   cash: sum of single {tot_d:>7,.0f}, together "
              f"{dip(allev):>7,.0f}   (+ Funded Squad {FSQ_CASH:,} if used)\n")
    comb = [dip(sum((o["starts"][s] for o in res.values()), [])) for s in STARTS]
    sing = [sum(dip(o["starts"][s]) for o in res.values()) for s in STARTS]
    print(f"All six started together on the 1st of each month 2021-01..2025-12 ({len(STARTS)} starts), run to {END}:")
    print(f"   cash together: median {np.median(comb):,.0f}, 90th pct {np.percentile(comb, 90):,.0f}, worst "
          f"{max(comb):,.0f} (start {STARTS[int(np.argmax(comb))]})")
    print(f"   sum of single-account cash: median {np.median(sing):,.0f}, worst {max(sing):,.0f}")


if __name__ == "__main__":
    main()
