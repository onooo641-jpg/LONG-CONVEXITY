"""CFDADDON (docs/PREREG_CFDADDON_20261221.md): payout-cycle choices and checkout add-ons on the CFD accounts.

  uv run python -u -m scripts.cfdaddon_20261221
Engine and settings = CFDFINAL2 (scripts/cfdlever_20261219.py --final); only the funded payout rule changes.
"""
from __future__ import annotations

import ast
import multiprocessing as mp
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.cfdlever_20261219 as L  # noqa: E402

FP, FPRO, WSF, FSQ = ("FundingPips 1-Step Flex 100K", "FunderPro Classic 100K", "WSFunded Ultra 2-Phase 100K",
                      "Funded Squad 1-Step Lite 100K")
VARIANTS = {
    FP: {"ondemand100": dict(mode=("ondemand", 7, .005, .01), cons=.35, split=1.0),
         "weekly60": dict(mode=("every", 7), split=.6)},
    FPRO: {"split90": dict(split=.9)},
    WSF: {"split90": dict(split=.9)},
    FSQ: {"split100": dict(split=1.0), "weekly": dict(mode=("every", 7)), "ondemand": dict(mode=("ondemand", 0, 0, .01)),
          "nohold": "nohold", "all4": dict(split=1.0, mode=("ondemand", 0, 0, .01), nohold=True)},
}
FREE = {FP}
WINS = ("24-26", "16-20")


def run(n, var):
    """-> ({win: (yr, buys)}, dip, first-pay tuple) for account n under variant var (None = current)."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfddeep_firm_20261217 as FM
    ticks = n != BO.FSQ
    v = L.ENTRY.get(n, L.FINAL.get(n, "A1").replace("C", "A1_C") if n in L.FINAL else "A1")
    L._G["dr"] = {L.FINAL.get(n, "A1"): L._G["dr4"][v]}
    er, payx, sizer, orb = L._G["lever"].get(n, (None, None, "flat", "none"))
    mods = {} if var is None else (dict(nohold=True) if var == "nohold" else dict(var))
    nohold = mods.pop("nohold", False)
    set0, ch0 = A.SET[n], BO.choice
    if nohold:                       # the book's standard no-hold rule: OD 09:35, F 0.125, K 8
        A.SET[n] = (False,) + tuple(set0[1:])
        BO.choice = lambda m: ((("OD", 575), .125, 8) if m == n else ch0(m))
    try:
        tf, te, rules = L.frames_lever(n, er, orb, 1.0 if ticks else 2.0, ticks)
    finally:
        A.SET[n], BO.choice = set0, ch0
    R = L.rules_with(rules, payx, sizer, L._G["best"].get(n, (.01,))[0], L.RF_CAP.get(n))
    R["funded"] = {**R["funded"], **mods}
    out = {}
    for w in WINS:
        lo, hi = CI.WINS[w]
        yr, _dip, buys, _p = CI.firm_sim2(tf, R, lo, hi, te=te)
        yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
        out[w] = (yr, buys / yrs)
    dip = CI.firm_sim2(tf, R, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
    fp = BO.first_pay(tf, te, R)
    return out, dip, fp, FM.FX


def one(job):
    n, name = job
    var = None if name == "current" else VARIANTS[n][name]
    return n, name, run(n, var)


def main():
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(L.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    L._G["dr4"] = {L.vname(v): {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{L.vname(v).replace('.', '_')}") - r.m_pts) / r.S))
                                for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in L.VAR}
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    jobs = [(n, "current") for n in VARIANTS] + [(n, k) for n in VARIANTS for k in VARIANTS[n]]
    with mp.get_context("fork").Pool(min(len(jobs), 12)) as p:
        res = {(n, k): r for n, k, r in p.map(one, jobs)}
    print("CFDADDON: payout cycles (free) and checkout add-ons (break-even price per account bought), CFDFINAL2 engine.")
    print("Break-even = gain in $/yr before FX / accounts bought per year; add-on never refunded.\n")
    print(f"  {'account / variant':44s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s} {'ratio':>6s} {'d50':>4s} {'d90':>4s}"
          f" {'buys/yr':>7s} {'BE 24-26':>9s} {'BE 16-20':>9s}  verdict")
    for n in VARIANTS:
        b, bdip, bfp, FX = res[(n, "current")]
        for k in ["current"] + list(VARIANTS[n]):
            o, dip, fp, FX = res[(n, k)]
            row = (f"  {(n.replace(' 100K', '') + ' / ' + k):44s} {o['24-26'][0]:>8,.0f} {o['16-20'][0]:>8,.0f} {dip:>7,.0f}"
                   f" {o['24-26'][0] / dip:>6.1f} {fp[0]:>4.0f} {fp[1]:>4.0f} {o['24-26'][1]:>7.2f}")
            if k == "current":
                print(row)
                continue
            be = {w: (o[w][0] - b[w][0]) / (1 - FX) / max(o[w][1], 1e-9) for w in WINS}
            if n in FREE:
                ok = o["24-26"][0] >= 1.03 * b["24-26"][0] and o["16-20"][0] >= max(b["16-20"][0], 0)
                verdict = f"{o['24-26'][0] / b['24-26'][0]:.2f}x -> {'ADOPT (free)' if ok else 'keep current'}"
            else:
                lim = min(be.values())
                verdict = (f"{o['24-26'][0] / b['24-26'][0]:.2f}x -> buy only if add-on < ${lim:,.0f} per account"
                           if lim > 0 else f"{o['24-26'][0] / b['24-26'][0]:.2f}x -> do not buy (a window gains nothing)")
            print(row + f" {be['24-26']:>9,.0f} {be['16-20']:>9,.0f}  {verdict}")
        print()


if __name__ == "__main__":
    main()
