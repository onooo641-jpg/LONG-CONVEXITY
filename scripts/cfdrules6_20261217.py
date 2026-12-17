"""CFDRULES6 (docs/PREREG_CFDRULES6_20261217.md): FXIFY Pro 2-Step and FunderPro Classic on their own rule pages.

    VMODE=run   uv run python -u -m scripts.cfdrules6_20261217 | tee docs/jx_runs/cfdrules6_20261217.txt
    VMODE=rerun ...                                            # repeat
"""
from __future__ import annotations

import copy
import os

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdimprove_20261217 as CI
import scripts.cfdfirms3_20261217 as F3
import scripts.cfddeep_firm_20261217 as FM
from scripts.zideas_20261215 import fomc_days

# ------------------------------------------------------------------ firm_sim3 = firm_sim2 + profitable-day minimum
_s = CI._src.replace("def firm_sim2(", "def firm_sim3(")
for old, new in [
    ('best=0.0, start=None, rev=None, live=False)', 'best=0.0, start=None, rev=None, live=False, pd=0)'),
    ('        st["days"] = 0\n        if fu.get("after"', '        st["days"] = 0\n        st["pd"] = 0\n        if fu.get("after"'),
    ('and st["days"] >= fu.get("min_days", 0)', 'and st["days"] >= fu.get("min_days", 0) and st["pd"] >= fu.get("min_pdays", 0)'),
    ('        st["days"] += 1\n', '        st["days"] += 1\n        if nv >= .005 * size:\n            st["pd"] += 1\n'),
    ('and st["days"] >= P.get("min_days", 0)', 'and st["days"] >= P.get("min_days", 0) and st["pd"] >= P.get("min_pdays", 0)'),
    ('locked=False, days=0, best=0.0)\n', 'locked=False, days=0, best=0.0, pd=0)\n'),
    ("        mae, mfe, net, fl = A_f if funded else A_e\n",
     "        mae, mfe, net, fl = A_f if funded else A_e\n        if funded and SK is not None and SK[i]:\n            continue\n"),
    ("    A_e = A_f\n", "    A_e = A_f\n    SK = t.skip.to_numpy() if 'skip' in t else None\n"),
]:
    assert _s.count(old) == 1, old
    _s = _s.replace(old, new)
_ns = dict(FM.__dict__)
exec(compile(_s, "firm_sim3", "exec"), _ns)
firm_sim3 = _ns["firm_sim3"]

FX_N = "FXIFY Pro 2-Step 100K"
FP_N = "FunderPro Classic 100K"


def nth_weekdays(y0=2012, y1=2026):
    out = set()
    for y in range(y0, y1 + 1):
        for mo in range(1, 13):
            bd = [d for d in pd.date_range(f"{y}-{mo:02d}-01", periods=pd.Period(f"{y}-{mo:02d}").days_in_month) if d.weekday() < 5]
            out |= {bd[0].date(), bd[2].date()}          # ISM Manufacturing, ISM Services
    return out


SKIP = nth_weekdays() | fomc_days()


def rules_fxify():
    r = copy.deepcopy(F3.P[FX_N][0])
    for P in r["evals"] + [r["funded"]]:
        P["day_cap"] = .04
        P["min_pdays"] = 3
    r["funded"]["caps"] = [5000.0, 5000.0]
    r["funded"]["cap_keep"] = False
    return r


def score(n, rules, c, c13, choice, er, lev_e, lev_f, skip_funded=False, fee_mult=1.0):
    rules = copy.deepcopy(rules)
    rules["fee"] *= fee_mult
    out = {}
    for tag, cc in (("main", c), ("13", c13)):
        recs = CI.days(cc, choice, False, False)
        out[tag] = recs
    recs = out["main"]

    def fr(rr, lev, risk, cm=1.0, flag=False):
        df = CI.frame(rr, rules, lev, risk, cm)
        if flag and skip_funded:
            df["skip"] = [d in SKIP for d in df.entry_ts.dt.tz_convert("America/New_York").dt.date]
        return df
    tf, te = fr(recs, lev_f, .01, flag=True), fr(recs, lev_e, er)
    r = {w: firm_sim3(tf, rules, lo, hi, te=te) for w, (lo, hi) in CI.WINS.items()}
    r13 = out["13"]
    r["13"] = firm_sim3(fr(r13, lev_f, .01, flag=True), rules, "2013-01-01", "2016-01-01", te=fr(r13, lev_e, er))
    r["2x"] = firm_sim3(fr(recs, lev_f, .01, 2.0, flag=True), rules, *CI.WINS["24-26"], te=fr(recs, lev_e, er, 2.0))
    yv = [firm_sim3(tf, rules, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
    r["w3"] = (np.mean(sorted(yv)[:3]), np.mean(yv))
    r["viol"] = r["emerg"] = r["sar"] = 0.0
    lo24 = np.datetime64("2024-01-01")
    r["skipped"] = int(tf.skip[tf.entry_ts >= pd.Timestamp("2024-01-01", tz="UTC")].sum()) if "skip" in tf else 0
    return r


def variant(tag, n, rules, c, c13, choice, lev_e, lev_f, **kw):
    print(f"  {tag}")
    rp = {er: score(n, rules, c, c13, choice, er, lev_e, lev_f, **kw) for er in CI.EVAL_R}
    for er in CI.EVAL_R:
        print(CI.line(f"eval risk {er:.2%}", rp[er]) + (f"  funded days skipped 24-26: {rp[er]['skipped']}" if kw.get("skip_funded") else ""))
    pick = max(CI.EVAL_R, key=lambda e: rp[e]["w3"])
    base = rp[.01]
    pr = rp[pick]
    adopt = pick > .01 and pr["24-26"][0] >= base["24-26"][0] and pr["13"][0] >= 0 and pr["24-26"][1] <= 1.25 * base["24-26"][1]
    fin = pr if adopt else base
    good, ratio = CI.ok(fin)
    sim = good and fin["24-26"][0] >= 15_000 and ratio >= 4
    verdict = "SIMILAR" if sim else ("PASS" if good else "FAIL")
    print(f"    choice: eval risk {(pick if adopt else .01):.2%} -> {fin['24-26'][0]:,.0f}/yr on {fin['24-26'][1]:,.0f} cash: {verdict}")
    return fin, verdict, (pick if adopt else .01)


def run(rerun=False):
    F3.setup()
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    ch = CI.choices()
    print("CFDRULES6" + (" RE-RUN" if rerun else "") + ": $/yr 16-20 / 21-23 / 24-26 (after split and FX), cash 24-26, NQ 2013-15,"
          " 2x cost, worst-3-year mean 2016-23.\n")
    ctl = score(FX_N, F3.P[FX_N][0], c, c13, ch[FX_N], .0125, 10, 10)
    print(CI.line("control: CFDIMPROVE FXIFY 1.25% (expect 30,916)", ctl) + "\n")
    res = {}
    print(f"== {FX_N}  (CFDIMPROVE: 30,916/yr on 5,391 at 1.25% challenge risk)")
    res["FXIFY A"] = variant("A: + $4K day cap, first two payouts capped at 5%, 3 profitable days", FX_N, rules_fxify(), c, c13,
                             ch[FX_N], 10, 10)
    print(f"\n== {FP_N}  (CFDIMPROVE: 29,233/yr on 4,583 at 1.50% challenge risk)")
    r0 = F3.P[FP_N][0]
    res["FunderPro B1"] = variant("B1: no Swing (funded: skip ISM/FOMC days, leverage 6)", FP_N, r0, c, c13, ch[FP_N], 30, 6,
                                  skip_funded=True)
    res["FunderPro B2"] = variant("B2: Swing, fee +0% (challenge leverage 10, funded leverage 2)", FP_N, r0, c, c13, ch[FP_N], 10, 2)
    res["FunderPro B2+30"] = variant("B2: Swing, fee +30%", FP_N, r0, c, c13, ch[FP_N], 10, 2, fee_mult=1.3)
    print("\nSUMMARY (2024-26 $/yr, cash, verdict)")
    for k, (fin, v, er) in res.items():
        print(f"  {k:18s} {fin['24-26'][0]:>8,.0f} / {fin['24-26'][1]:>6,.0f}  challenge risk {er:.2%}  {v}")
    b1, b2 = res["FunderPro B1"], res["FunderPro B2+30"]
    cands = [x for x in (("B1", b1), ("B2 +30%", b2)) if x[1][1] != "FAIL"]
    best = max(cands, key=lambda x: x[1][0]["24-26"][0]) if cands else None
    print(f"  FunderPro figure: {best[0] + ' ' + format(best[1][0]['24-26'][0], ',.0f') + '/yr' if best else 'none passes'}")


if __name__ == "__main__":
    {"run": run, "rerun": lambda: run(True)}[os.environ.get("VMODE", "run")]()
