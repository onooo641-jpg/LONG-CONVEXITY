"""#826 addendum A: zero-edge payout vs trade frequency at each product's best shape.

    uv run python -m scripts.zero_edge_826b_20261201 | tee docs/jx_runs/zero_edge_826b_20261201.txt
"""
from __future__ import annotations

import numpy as np

import scripts.own_portfolio_822_20261201 as M
import scripts.zero_edge_826_20261201 as Z
from backtest.recycle import Policy, recycle

BEST = {"LucidFlex 50K, 40% rule": 1.25, "LucidDaily $85.40": 1.5, "Topstep 50K Consistency": 1.75}
PER_YEAR = (50, 100, 150, None)


def main() -> int:
    t = M.all_trades()[M.FRIEND]
    base = len(t) / 10.83
    print(f"#826 addendum A: zero-edge payout vs trades per year (friend's dates thinned at random, seed 1; full = {base:.0f}/yr)\n")
    for prod, k in BEST.items():
        rules, dll = Z.PRODUCTS[prod]
        pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
        print(f"{prod}, k = {k}")
        for py in PER_YEAR:
            keep = t if py is None else t[np.random.default_rng(1).random(len(t)) < py / base].reset_index(drop=True)
            rng = np.random.default_rng(1)
            nets = np.array([recycle(M.capped(Z.synth(keep, k, rng), dll), rules, policy=pol)["net"] for _ in range(Z.RUNS)])
            med = float(np.median(nets))
            print(f"   {len(keep) / 10.83:>4.0f} trades/yr: median ${med:>8,.0f} (${med / 10.83:>6,.0f}/yr) | positive {np.mean(nets > 0):>4.0%} | "
                  f"10th pct ${np.percentile(nets, 10):>8,.0f}", flush=True)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
