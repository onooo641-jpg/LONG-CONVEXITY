"""#862 addendum B: Jx's own five streams (#829) on standard CFD prop rule templates (docs/PREREG_862_CFD_PROP_OWN_STREAMS_20261202.md).

If no template meets the #841 bar (>= $5,000/yr, holdout >= $3,000/yr, cash <= $5,000), the CFD family is killed without page reads.

    uv run python -m scripts.own_streams_862_20261202 | tee docs/jx_runs/own_streams_862_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from backtest.recycle import XFARules  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402

COST_PER_MICRO = {"NQ": 3.0, "ES": 2.5}  # addendum A: US100 1.5 pts, US500 0.5 pts round trip per micro-equivalent


def cfd(size, target, target2, daily, maxloss, price, split=0.8, trailing=False, instant=False, consistency=None, refund=True):
    return XFARules(
        profit_target=0.0 if instant else target * size, phase2_target=(target2 * size) if target2 else None,
        loss_limit=maxloss * size, funded_loss_limit=maxloss * size, static_dd=not trailing,
        mll_locks_at=(maxloss * size) if trailing else None, lock_level=0.0, daily_loss_limit=daily * size,
        combine_max_contracts=10_000, winning_day_min=0.0, winning_days_required=0, payout_share=1.0,
        payout_cap=float("inf"), payout_buffer=0.0, payout_min=0.0, profit_split=split, combine_consistency=None,
        consistency_target=consistency, consistency_days=1, combine_mll_locks=trailing, payout_locks_mll=trailing,
        profit_since_payout_required=True, one_time_price=price, reset=price, monthly=0.0, activation=0.0,
        api_monthly=0.0, refund_fee_on_first_payout=refund, instant_funded=instant, funded_scaling=False)


TEMPLATES = {
    "T1 2-step 8%/5%, 5% daily, 10% static, $350": (cfd(50_000, .08, .05, .05, .10, 350.0), .10, .05),
    "T2 2-step 8%/4%, 5% daily, 10% static, $250, 90%": (cfd(50_000, .08, .04, .05, .10, 250.0, split=0.9), .10, .05),
    "T3 1-step 10%, 4% daily, 6% trailing, $300": (cfd(50_000, .10, None, .04, .06, 300.0, trailing=True, refund=False), .06, .04),
    "T4 instant, 5% trailing, 3% daily, 15% consistency, $500": (
        cfd(50_000, 0.0, None, .03, .05, 500.0, trailing=True, instant=True, consistency=0.15, refund=False), .05, .03),
}


def cfd_costs(t, key, mult=1.0):
    mk = key.split(":")[0]
    return t.assign(net_pnl=t["gross_pnl"] - t["contracts"] * COST_PER_MICRO[mk] * mult)


def port(book, rules, risk, w, mult=1.0):
    return sum(M.series(cfd_costs(scaled(t, risk / 900), k, mult), rules, None, w) for k, t in book.items())


def main() -> int:
    book = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    print("#862 addendum B: #829's five own streams on standard CFD prop templates (50K, 5 accounts, one stream each)")
    print("Bar (#841): 2021-26 >= $5,000/yr, holdout >= $3,000/yr, cash <= $5,000. Risk = min(0.45 x max loss, 0.875 x daily).\n")
    passed = []
    for name, (rules, ml, dl) in TEMPLATES.items():
        risk = min(0.45 * ml * 50_000, 0.875 * dl * 50_000)
        j = M.pstats(port(book, rules, risk, "JUDGED"), "JUDGED")
        h = M.pstats(port(book, rules, risk, "HOLDOUT"), "HOLDOUT")
        ok = j[1] >= 5000 and h[1] >= 3000 and j[2] <= 5000
        passed += [name] if ok else []
        s2 = M.pstats(port(book, rules, risk, "JUDGED", mult=2.0), "JUDGED")
        s3 = M.pstats(port(book, rules, 0.8 * risk, "JUDGED"), "JUDGED")
        print(f"  {name:<58} risk ${risk:>5,.0f} | ${j[1]:>8,.0f}/yr, holdout ${h[1]:>8,.0f}/yr, cash ${j[2]:>7,.0f} "
              f"{'PASS' if ok else 'fail'} | [info] 2x cost ${s2[1]:>8,.0f}/yr; risk -20% ${s3[1]:>8,.0f}/yr", flush=True)
    print(f"\nVERDICT #862 addendum B: {'templates passing: ' + '; '.join(passed) + ' -> read and price matching firms' if passed else 'no template passes -> CFD family KILLED'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
