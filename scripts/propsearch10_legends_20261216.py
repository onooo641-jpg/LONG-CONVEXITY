"""PROPSEARCH10 Addendum F: Legends Trading 50K Apprentice on Z, kill-only upper bound (docs/PREREG_PROPSEARCH10_20261215.md).

    uv run python -m scripts.propsearch10_legends_20261216 | tee docs/jx_runs/propsearch10_legends_20261216.txt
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
N = 5                               # A: account cap unread, 5 as other firms
FEES_YR = 12 * 49.0                 # CrossTrade per user

# thelegendstrading.com home/plans (official, render pass 15). A = favourable assumption for unread rules (prereg Addendum F).
INF = float("inf")
LEG = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=20, combine_mll_locks=True, combine_consistency=None,
    ladder=((INF, 20),),
    funded_loss_limit=2000.0, mll_locks_at=2000.0, lock_level=0.0, payout_locks_mll=True,          # A: lock as Topstep
    winning_day_min=0.0, winning_days_required=0, consistency_target=0.30, consistency_days=1,     # A: no day count
    payout_needs_both=False, payout_buffer=0.0, payout_min=0.0, payout_cap=INF, payout_every_days=14.0,  # A: no cap/buffer
    profit_split=0.90, profit_since_payout_required=True, max_payouts_per_xfa=None, funded_scaling=False,
    one_time_price=None, monthly=41.30, reset=41.30, activation=74.0, api_monthly=0.0, free_reset_per_rebill=False,
    realtime_mll=False, realtime_eval=False, intraday_trail_eval=False, intraday_trail_funded=False,
)
PLANS = {"Legends 50K promo, close-only (verdict)": (LEG, True),
         "Legends 50K list $59, close-only (info)": (dc.replace(LEG, monthly=59.0, reset=59.0), False),
         "Legends 50K promo, open-P&L breach (info)": (dc.replace(LEG, realtime_mll=True, realtime_eval=True), False),
         # post-hoc sensitivity (added after the first run, info only): Topstep/PropEd-like payout terms
         "info: cap $2,000/payout, 50% of balance": (dc.replace(LEG, payout_buffer=None, payout_share=0.5, payout_cap=2000.0), False),
         "info: + 5 winning days of $150": (dc.replace(LEG, payout_buffer=None, payout_share=0.5, payout_cap=2000.0,
                                                       winning_days_required=5, winning_day_min=150.0,
                                                       payout_needs_both=True), False),
         "info: + open-P&L breach": (dc.replace(LEG, payout_buffer=None, payout_share=0.5, payout_cap=2000.0,
                                                winning_days_required=5, winning_day_min=150.0, payout_needs_both=True,
                                                realtime_mll=True, realtime_eval=True), False)}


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

    print("PROPSEARCH10 Addendum F: Legends 50K Apprentice (kill-only upper bound), Z, 5 accounts; worse of on-time and 1 min late;\n"
          "net $/yr after firm costs, FX and CrossTrade; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash\n")
    print(f"{'plan':<44}{'risk':>6}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for p in plans:
        for r in RISKS:
            v, cash, roi = cell(p, r)
            print(f"{p:<44}{r:>6,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    print("\nVerdict (risk chosen by 2021-23; KILL unless 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's at the same risk)")
    for p, (_, verdict) in PLANS.items():
        r = max(RISKS, key=lambda x: cell(p, x)[0]["VALIDATE"])
        v, cash, roi = cell(p, r)
        ts_roi = cell("Topstep 50K (baseline)", r)[2]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and roi >= ts_roi
        tag = ("SURVIVES (batch question, not a pass)" if ok else "KILL") if verdict else "info"
        print(f"  {p:<44} ${r:,}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash {cash:>7,.0f}, "
              f"ROI {roi:>5.0%} vs Topstep {ts_roi:.0%} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
