"""#840: a reserve Trading Combine beside the friend's Topstep XFA (docs/PREREG_840_TOPSTEP_RESERVE_COMBINE_20261201.md).

Same pieces as #839b (scripts/reserve_839_20261201.py) with Topstep 50K Consistency rules (real-time loss limit) and the
friend's trades. Addendum A: subscription only while an evaluation runs; validation adds plain recycle()'s funded-time
subscription back and must match plain recycle() within 1%.

    uv run python -m scripts.reserve_840_20261201 | tee docs/jx_runs/reserve_840_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.reserve_839_20261201 as R9  # noqa: E402
from backtest.recycle import Policy, recycle  # noqa: E402

RULES, DLL = M.PRODUCTS["Topstep"]
R9.RULES = RULES
R9.FUNDED = M.R(RULES, instant_funded=True, reset=0.0, activation=0.0, monthly=0.0, api_monthly=0.0)
DAILY_SUB = RULES.monthly / 30.4


def slot(t, reserve, plain_sub=False):
    ev = []
    p, d = R9.eval_phase(t, None)
    ev += d
    a = p
    while a is not None:
        e, d = R9.funded_phase(t, a)
        ev += d
        if plain_sub:                           # validation only: plain recycle() keeps billing while funded
            end = e if e is not None else t["exit_ts"].max()
            ev.append((end, -DAILY_SUB * (end - a).total_seconds() / 86400))
        if not reserve:
            if e is None:
                break
            p, d = R9.eval_phase(t, e)
            ev += d
            a = p
            continue
        r, d = R9.eval_phase(t, a)              # reserve Combine bought when this XFA starts
        ev += d
        if r is not None and e is not None and r <= e:
            a = e                               # passed while the XFA was alive: waits (subscription cancelled), activates at e
        else:
            if e is None:
                break
            a = r
    return ev


def run(friend):
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        x = M.capped(M.window(friend, w), DLL)
        plain = recycle(x, RULES, policy=Policy.LOCK_FIRST)["net"]
        v = R9.series(slot(x, False, plain_sub=True), w)
        c0 = M.pstats(R9.series(slot(x, False), w), w)
        c1 = M.pstats(R9.series(slot(x, True), w), w)
        out[w] = (plain, float(v.iloc[-1]), c0, c1)
        print(f"  {w:<8} plain recycle net ${plain:>9,.0f} | pieces, plain billing ${v.iloc[-1]:>9,.0f} | "
              f"no reserve ${c0[1]:>7,.0f}/yr (cash ${c0[2]:>6,.0f}) | WITH reserve ${c1[1]:>7,.0f}/yr (cash ${c1[2]:>6,.0f})",
              flush=True)
    return out


def main() -> int:
    friend = M.all_trades()[M.FRIEND]
    print("#840 Topstep reserve Combine, friend's strategy, 1 account, Topstep 50K Consistency (real-time loss limit)\n")
    res = run(friend)
    j, h = res["JUDGED"], res["HOLDOUT"]
    checks = {"validation within 1%": abs(j[1] / j[0] - 1) <= 0.01 if j[0] else False,
              ">= 1.2 x no-reserve": j[3][1] >= 1.2 * j[2][1], "holdout > no-reserve": h[3][1] > h[2][1],
              "cash <= $10K": j[3][2] <= 10_000}
    print("\nPASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #840 {'PASS (needs Topstep OK on the friend strategy, Q1/Q2)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
