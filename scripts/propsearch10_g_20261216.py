"""PROPSEARCH10 Addendum G: Rev One, Swiss Firmup, TradeShield 50K on Z, kill-only upper bounds (docs/PREREG_PROPSEARCH10_20261215.md).

    uv run python -m scripts.propsearch10_g_20261216 | tee docs/jx_runs/propsearch10_g_20261216.txt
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
N = 5                               # Topstep baseline accounts
FEES_YR = 12 * 49.0                 # CrossTrade per user

# Addendum G (docs/PREREG_PROPSEARCH10_20261215.md). A = favourable assumption for an unread rule.
INF = float("inf")
BASE = dict(combine_mll_locks=True, lock_level=0.0, payout_locks_mll=True, profit_since_payout_required=True,
            funded_scaling=False, monthly=0.0, api_monthly=0.0, free_reset_per_rebill=False,
            realtime_mll=False, realtime_eval=False, intraday_trail_eval=False, intraday_trail_funded=False)   # A: close-only
REV = XFARules(  # Rev One Flex 50K: official home + PropTraderz profile
    profit_target=2500.0, loss_limit=2000.0, combine_max_contracts=40, ladder=((INF, 40),), combine_consistency=0.50,
    combine_min_days=2, funded_loss_limit=4000.0, mll_locks_at=4000.0,                                   # A: funded locks at start
    winning_day_min=150.0, winning_days_required=5, consistency_target=None, payout_needs_both=False,
    payout_buffer=None, payout_share=0.50, payout_min=500.0, payout_cap=2000.0, payout_every_days=None,
    max_payouts_per_xfa=5, profit_split=0.90,                                                            # A: top behaviour score
    one_time_price=125.0, reset=112.50, activation=0.0, **BASE)
SWI = XFARules(  # Swiss Firmup Classic 50K: PropTraderz profile (site 403)
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=100, combine_consistency=0.50, combine_min_days=2,
    funded_ladder=((INF, 20),), funded_loss_limit=2000.0, mll_locks_at=2000.0,
    winning_day_min=150.0, winning_days_required=5, consistency_target=0.40, consistency_days=1, payout_needs_both=True,
    payout_buffer=None, payout_share=0.50, payout_min=200.0, payout_cap=2000.0, payout_every_days=None,
    profit_split=0.90, one_time_price=49.0, reset=39.0, activation=99.0, **BASE)
TSH = XFARules(  # TradeShield EOD 50K: 1PAlgos only
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=50, ladder=((INF, 50),), combine_consistency=None,
    funded_loss_limit=2000.0, mll_locks_at=2000.0,
    winning_day_min=0.0, winning_days_required=0, consistency_target=0.25, consistency_days=1, payout_needs_both=False,
    payout_buffer=2100.0, payout_min=0.0, payout_cap=2250.0, payout_every_days=10.0,                    # A: top cap
    profit_split=0.90, one_time_price=164.0, reset=85.0, activation=25.0, **BASE)                        # A: one-time
PLANS = {"Rev One Flex 50K (verdict)": (REV, True, 5),
         "Rev One, open-P&L breach (info)": (dc.replace(REV, realtime_mll=True, realtime_eval=True), False, 5),
         "Swiss Firmup Classic 50K (verdict)": (SWI, True, 5),
         "Swiss Firmup, open-P&L breach (info)": (dc.replace(SWI, realtime_mll=True, realtime_eval=True), False, 5),
         "TradeShield EOD 50K (verdict)": (TSH, True, 3),
         "TradeShield, 1st payout cap $1,250 (info)": (dc.replace(TSH, early_payouts=(1, 1250.0, 0.90)), False, 3),
         "TradeShield, $164 monthly (info)": (dc.replace(TSH, one_time_price=None, monthly=164.0, reset=164.0), False, 3),
         "TradeShield, open-P&L breach (info)": (dc.replace(TSH, realtime_mll=True, realtime_eval=True), False, 3)}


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
    return args, price(a, w, PLANS[plan][2], PLANS[plan][0])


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

    print("PROPSEARCH10 Addendum G: Rev One / Swiss Firmup (5 accts) / TradeShield (3 accts), kill-only upper bounds, Z; worse of on-time and 1 min late;\n"
          "net $/yr after firm costs, FX and CrossTrade; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash\n")
    print(f"{'plan':<44}{'risk':>6}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for p in plans:
        for r in RISKS:
            v, cash, roi = cell(p, r)
            print(f"{p:<44}{r:>6,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    print("\nVerdict (risk chosen by 2021-23; KILL unless 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's at the same risk)")
    for p, (_, verdict, _n) in PLANS.items():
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
