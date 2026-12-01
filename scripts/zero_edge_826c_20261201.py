"""#826 addendum B: zero-edge payout vs commission per trade, at each product's best shape.

    uv run python -m scripts.zero_edge_826c_20261201 | tee docs/jx_runs/zero_edge_826c_20261201.txt
"""
from __future__ import annotations

import numpy as np

import scripts.own_portfolio_822_20261201 as M
import scripts.zero_edge_826_20261201 as Z
from backtest.recycle import Policy, recycle
from scripts.zero_edge_826b_20261201 import BEST

COMMS = (15.0, 30.0, 50.0, 80.0, 110.0)


def main() -> int:
    t = M.all_trades()[M.FRIEND]
    print("#826 addendum B: zero-edge payout vs commission per trade (friend's 2,185 trade dates)\n")
    for prod, k in BEST.items():
        rules, dll = Z.PRODUCTS[prod]
        pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
        print(f"{prod}, k = {k}")
        for c in COMMS:
            tt = t.assign(net_pnl=t["gross_pnl"] - c)          # synth() reads commission as gross - net
            rng = np.random.default_rng(1)
            nets = np.array([recycle(M.capped(Z.synth(tt, k, rng), dll), rules, policy=pol)["net"] for _ in range(Z.RUNS)])
            med = float(np.median(nets))
            print(f"   ${c:>5.0f}/trade: median ${med:>8,.0f} (${med / 10.83:>6,.0f}/yr) | positive {np.mean(nets > 0):>4.0%}", flush=True)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
