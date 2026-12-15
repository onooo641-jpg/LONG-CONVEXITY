"""PROPSEARCH10 Addendum E: FundedHero Hero X 50K with Jx's own session streams, one per account (docs/PREREG_PROPSEARCH10_20261215.md, Addendum E).

    uv run python -m scripts.propsearch10_fhero_20261215 | tee docs/jx_runs/propsearch10_fhero_20261215.txt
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
N = 5                               # FundedHero: max 5 sim-funded accounts
FEES_YR = 12 * 49.0                 # CrossTrade per user

# fundedherofutures.com (official, render pass 7). As-if-allowed: floor locks at the start balance after the first payout.
HEROX = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=40, combine_mll_locks=False, lock_level=0.0,
    combine_consistency=0.50,
    funded_loss_limit=2000.0, mll_locks_at=None, payout_locks_mll=True,
    winning_day_min=150.0, winning_days_required=5, consistency_target=None,
    payout_share=0.60, payout_share_since=True, payout_min=0.0, payout_cap=2000.0,
    profit_split=0.90, profit_since_payout_required=True,
    one_time_price=135.80, reset=83.0, monthly=0.0, activation=0.0, api_monthly=0.0, free_reset_per_rebill=False,
    realtime_mll=False, realtime_eval=False, intraday_trail_eval=False, intraday_trail_funded=False,
)
PLANS = {"Hero X 50K promo, lock after payout (verdict)": (HEROX, True),
         "Hero X 50K list $388 (info)": (dc.replace(HEROX, one_time_price=388.0), False),
         "Hero X 50K floor never locks (info)": (dc.replace(HEROX, payout_locks_mll=False), False)}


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
    a = FF.accounts("Session", risk, late)
    if plan == "Topstep 50K (baseline)":
        return args, FF.price("Topstep", a[:N], w)
    return args, price(a, w, N, PLANS[plan][0])


def main() -> int:
    specs = [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(2) as pool:
        for (_, a, _b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[("Session", a)] = list(v.values())
    quick = []
    for t in FF.accounts("Session", 1300, False):
        held = (t["exit_ts"] - t["entry_ts"]).dt.total_seconds()
        quick.append(f"{int(((held < 30) & (t['net_pnl'] > 0)).sum())}/{len(t)}")
    print("30-second rule (info): profitable trades closed in < 30 s per stream: " + ", ".join(quick) + "\n")
    plans = ["Topstep 50K (baseline)", *PLANS]
    jobs = [(p, r, lt, w) for p in plans for r in RISKS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))

    def cell(p, r):
        v = {w: min(R[(p, r, lt, w)][0] for lt in (False, True)) for w in WINS}
        cash = max(R[(p, r, lt, w)][1] for lt in (False, True) for w in WINS)
        return v, cash, (v["HOLDOUT"] / cash if cash > 0 else float("nan"))

    print("PROPSEARCH10 Addendum E: FundedHero Hero X 50K, Jx's 5 session streams (one per account); worse of on-time and 1 min late;\n"
          "net $/yr after firm costs, FX and CrossTrade; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash\n")
    print(f"{'plan':<48}{'risk':>6}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for p in plans:
        for r in RISKS:
            v, cash, roi = cell(p, r)
            print(f"{p:<48}{r:>6,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    print("\nVerdict (risk chosen by 2021-23; PASS: 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's at the same risk)")
    for p, (_, verdict) in PLANS.items():
        r = max(RISKS, key=lambda x: cell(p, x)[0]["VALIDATE"])
        v, cash, roi = cell(p, r)
        ts_roi = cell("Topstep 50K (baseline)", r)[2]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and roi >= ts_roi
        tag = ("PASS" if ok else "FAIL") if verdict else "info"
        print(f"  {p:<48} ${r:,}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash {cash:>7,.0f}, "
              f"ROI {roi:>5.0%} vs Topstep {ts_roi:.0%} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
