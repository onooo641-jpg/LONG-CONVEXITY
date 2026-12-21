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
    FSQ: {"split100": dict(split=1.0), "weekly": dict(mode=("every", 7)), "ondemand": dict(mode=("ondemand", 3, .005, .001)),
          "nohold": "nohold", "all4": dict(split=1.0, mode=("ondemand", 3, .005, .001), nohold=True)},
}
FREE = {FP}
FSQ_RISK = (.0025, .00375, .005, .0075, .01)      # Addendum A: funded risk re-chosen under the $3K day cap
_S = {}


def build_sim4():
    """firm_sim3 (per-trade funded multiplier) + Addendum A: qualifying days (>= qpct) for the challenge pass and for
    bi-weekly/weekly rewards (min_qd); reset at pass and at each payout."""
    import inspect
    import scripts.cfddeep_firm_20261217 as FM
    fsrc = inspect.getsource(FM.firm_sim)
    reps = [
        ('st["days"] >= fu.get("min_days", 0)', 'st["days"] >= fu.get("min_days", 0) and st["qd"] >= fu.get("min_qd", 0)'),
        ('        if not funded:\n            if (st["bal"] >= P["target"]',
         '        if P.get("qpct") and not (funded and fu["mode"][0] == "ondemand") and nv >= P["qpct"] * size:\n'
         '            st["qd"] += 1\n'
         '        if not funded:\n            if (st["bal"] >= P["target"]'),
        ('st["days"] >= P.get("min_days", 0)', 'st["days"] >= P.get("min_days", 0) and st["qd"] >= P.get("min_qd", 0)'),
        ('st.update(phase=st["phase"] + 1, bal=0.0, peak=0.0, locked=False, days=0, best=0.0)',
         'st.update(phase=st["phase"] + 1, bal=0.0, peak=0.0, locked=False, days=0, best=0.0, qd=0)'),
    ]
    for a, b in reps:
        assert fsrc.count(a) == 1, a
        fsrc = fsrc.replace(a, b)
    return L.build_sim(fsrc)


def fsq_fix(R):
    """Addendum A: Funded Squad One-Step Lite rules from the official page (render cfd80)."""
    R = dict(R)
    R["evals"] = [dict(e, min_qd=3, qpct=.005) for e in R["evals"]]
    R["funded"] = dict(R["funded"], split=.8, day_cap=.03, min_qd=3, qpct=.005, min_pay=.001)
    R["refund_after"] = 2
    return R


WINS = ("24-26", "16-20")


def run(n, var, rf=None):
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
    if n == FSQ:
        R = fsq_fix(R)
        if rf is not None:
            k = rf / .01
            R["sizer"] = lambda bal, D, size, k=k: k
    R["funded"] = {**R["funded"], **mods}
    if n == FSQ and "split" not in mods:
        R["funded"]["split"] = .8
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
    return n, name, run(n, var, _S.get("rf") if n == FSQ else None)


def worst3(rf):
    """Funded Squad, current payout rules (Addendum A), funded risk rf: mean of the 3 worst years 2016-23, bars cost x2."""
    import scripts.cfdimprove_20261217 as CI
    n = FSQ
    er, payx, sizer, orb = L._G["lever"].get(n, (None, None, "flat", "none"))
    tf, te, rules = L.frames_lever(n, er, orb, 2.0, False)
    R = fsq_fix(L.rules_with(rules, payx, sizer, L._G["best"].get(n, (.01,))[0], L.RF_CAP.get(n)))
    R["sizer"] = lambda bal, D, size, k=rf / .01: k
    yv = [CI.firm_sim2(tf, R, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
    return rf, float(sum(sorted(yv)[:3]) / 3)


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
    sim4 = build_sim4()
    L._G["sim"] = sim4
    CI.firm_sim2 = sim4                    # one simulator for every account (the six others must reproduce CFDFINAL2)
    with mp.get_context("fork").Pool(len(FSQ_RISK)) as p:
        w3 = p.map(worst3, FSQ_RISK)
    best = max(w3, key=lambda x: (round(x[1], 6), -x[0]))
    _S["rf"] = best[0]
    jobs = [(n, "current") for n in VARIANTS] + [(n, k) for n in VARIANTS for k in VARIANTS[n]]
    with mp.get_context("fork").Pool(min(len(jobs), 12)) as p:
        res = {(n, k): r for n, k, r in p.map(one, jobs)}
    print("CFDADDON: payout cycles (free) and checkout add-ons (break-even price per account bought), CFDFINAL2 engine.")
    print("Break-even = gain in $/yr before FX / accounts bought per year; add-on never refunded.")
    print("Funded Squad on its official rules (Addendum A: 80% split, $3K/day funded profit cap, 3 days >= 0.5%, refund after 2 payouts).")
    print("Funded Squad funded risk, mean of 3 worst years 2016-23 (bars, cost x2): "
          + ", ".join(f"{r:.3%} {v:,.0f}" for r, v in w3) + f"  -> chosen {best[0]:.3%}\n")
    print(f"  {'account / variant':44s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s} {'ratio':>6s} {'d50':>4s} {'d90':>4s}"
          f" {'fees':>6s} {'1stpay':>6s} {'unpd':>4s} {'buys/yr':>7s} {'BE 24-26':>9s} {'BE 16-20':>9s}  verdict")
    for n in VARIANTS:
        b, bdip, bfp, FX = res[(n, "current")]
        for k in ["current"] + list(VARIANTS[n]):
            o, dip, fp, FX = res[(n, k)]
            row = (f"  {(n.replace(' 100K', '') + ' / ' + k):44s} {o['24-26'][0]:>8,.0f} {o['16-20'][0]:>8,.0f} {dip:>7,.0f}"
                   f" {o['24-26'][0] / dip:>6.1f} {fp[0]:>4.0f} {fp[1]:>4.0f} {fp[2]:>6,.0f} {fp[3]:>6,.0f} {fp[4]:>4.0%} {o['24-26'][1]:>7.2f}")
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
