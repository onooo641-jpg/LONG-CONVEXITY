"""#826 addendum C: zero-edge payout vs risk per trade (commission scales with contracts).

    uv run python -m scripts.zero_edge_826d_20261201 | tee docs/jx_runs/zero_edge_826d_20261201.txt
"""
from __future__ import annotations

import numpy as np

import scripts.own_portfolio_822_20261201 as M
import scripts.zero_edge_826_20261201 as Z
from backtest.recycle import Policy, recycle

RISKS = (500.0, 700.0, 900.0, 1100.0)
CASES = {"LucidFlex 50K, 40% rule": 1.25, "Topstep 50K Consistency": 1.75}


def synth(t, k, risk, rng):
    n = len(t)
    win = rng.random(n) < 1.0 / (1.0 + k)
    gross = np.where(win, k * risk, -risk)
    s = t.copy()
    s["gross_pnl"], s["net_pnl"] = gross, gross - 30.0 * risk / 900.0
    s["mae_usd"] = np.where(win, -risk * rng.random(n), -risk)
    s["mfe_usd"] = np.where(win, gross, risk * rng.random(n) * k)
    return s


def main() -> int:
    t = M.all_trades()[M.FRIEND]
    print("#826 addendum C: zero-edge payout vs risk per trade (friend's 2,185 dates; commission $30 x risk/900)\n")
    for prod, k in CASES.items():
        rules, dll = Z.PRODUCTS[prod]
        pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
        print(f"{prod}, k = {k}")
        for risk in RISKS:
            rng = np.random.default_rng(1)
            nets = np.array([recycle(M.capped(synth(t, k, risk, rng), dll), rules, policy=pol)["net"] for _ in range(Z.RUNS)])
            med = float(np.median(nets))
            print(f"   risk ${risk:>5,.0f}: median ${med:>8,.0f} (${med / 10.83:>6,.0f}/yr) | positive {np.mean(nets > 0):>4.0%} | "
                  f"10th pct ${np.percentile(nets, 10):>8,.0f}", flush=True)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
