"""PROPSEARCH10 Addendum C: PropEd Capital Standard Eval 50K on Z (docs/PREREG_PROPSEARCH10_20261215.md, Addendum C).

    uv run python -m scripts.propsearch10_proped_20261215 | tee docs/jx_runs/propsearch10_proped_20261215.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io
import multiprocessing as mp
import sys

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules

sys.argv = sys.argv[:1]
P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = ("VALIDATE", "HOLDOUT")
RISKS = (900, 1300)
N = 5                               # PropEd: max 5 funded accounts
FEES_YR = 12 * 49.0                 # CrossTrade per user

# propedcapital.com (official, render pass 6b). Assumptions marked in the prereg: lock at +$2,000, 5 winning days.
PROPED = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=50, combine_mll_locks=True,
    combine_consistency=0.40,
    funded_loss_limit=2000.0, mll_locks_at=2000.0, lock_level=0.0, payout_locks_mll=True,
    winning_day_min=150.0, winning_days_required=5, consistency_target=0.40, consistency_days=1,
    payout_needs_both=True, payout_buffer=0.0, payout_min=500.0, payout_cap=2000.0, payout_every_days=14.0,
    profit_split=0.80, profit_since_payout_required=True, max_payouts_per_xfa=4,
    one_time_price=175.0, reset=175.0, monthly=0.0, activation=0.0, api_monthly=0.0, free_reset_per_rebill=False,
    realtime_mll=False, realtime_eval=True, intraday_trail_eval=False, intraday_trail_funded=False,
)
PLANS = {"PropEd 50K close-only (verdict)": (PROPED, True),
         "PropEd 50K open-P&L breach (info)": (dc.replace(PROPED, realtime_mll=True), False)}


def price(accts, w, n, rules):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts[:n]:
        if len(M.window(t, w)) < 2:
            continue
        x = M.series(t, rules, None, w)
        s = x if s is None else s.add(x, fill_value=0.0)
    if s is None:
        return 0.0, 0.0
    s = s.ffill().fillna(0.0)
    _, yr, _ = M.pstats(s, w)
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    _, _, cash = M.pstats(s - FEES_YR / 365.25 * days, w)
    return P877.fx(yr) - FEES_YR, cash


def job(args):
    plan, risk, late, w = args
    a = FF.accounts("Z", risk, late)
    if plan == "Topstep 50K (baseline)":
        return args, FF.price("Topstep", a[:N], w)
    return args, price(a, w, N, PLANS[plan][0])


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in RISKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    plans = ["Topstep 50K (baseline)", *PLANS]
    jobs = [(p, r, lt, w) for p in plans for r in RISKS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))

    def cell(p, r):
        v = {w: min(R[(p, r, lt, w)][0] for lt in (False, True)) for w in WINS}
        cash = max(R[(p, r, lt, w)][1] for lt in (False, True) for w in WINS)
        return v, cash, (v["HOLDOUT"] / cash if cash > 0 else float("nan"))

    print("PROPSEARCH10 Addendum C: PropEd Capital Standard Eval 50K, Z, 5 accounts; worse of on-time and 1 min late;\n"
          "net $/yr after firm costs, FX and CrossTrade; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash\n")
    print(f"{'plan':<36}{'risk':>6}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for p in plans:
        for r in RISKS:
            v, cash, roi = cell(p, r)
            print(f"{p:<36}{r:>6,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    print("\nVerdict (risk chosen by 2021-23; PASS: 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's at the same risk)")
    for p, (_, verdict) in PLANS.items():
        r = max(RISKS, key=lambda x: cell(p, x)[0]["VALIDATE"])
        v, cash, roi = cell(p, r)
        ts_roi = cell("Topstep 50K (baseline)", r)[2]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and roi >= ts_roi
        tag = ("PASS" if ok else "FAIL") if verdict else "info"
        print(f"  {p:<36} ${r:,}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash {cash:>7,.0f}, "
              f"ROI {roi:>5.0%} vs Topstep {ts_roi:.0%} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
