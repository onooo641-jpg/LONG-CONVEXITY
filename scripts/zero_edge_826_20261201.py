"""#826: zero-edge trade-shape map per firm (docs/PREREG_826_ZERO_EDGE_GEOMETRY_20261201.md).

    uv run python -m scripts.zero_edge_826_20261201 | tee docs/jx_runs/zero_edge_826_20261201.txt
"""
from __future__ import annotations

import contextlib
import io

import numpy as np

import scripts.own_portfolio_822_20261201 as M
from backtest.recycle import Policy, recycle

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.marketmix_corrected_20261126 import LD, LF, TS_CONS, R

KS = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0)
PRODUCTS = {"LucidFlex 50K, 40% rule": (R(LF, api_monthly=0.0, combine_consistency=0.40), 1200.0),
            "LucidFlex 50K, 50% add-on": (R(LF, api_monthly=0.0, combine_consistency=0.50), 1200.0),
            "Topstep 50K Consistency": (R(TS_CONS, api_monthly=0.0), None),
            "LucidDaily $85.40": (R(LD, api_monthly=0.0), None)}
RISK, RUNS = 900.0, 200


def synth(t, k, rng):
    n = len(t)
    win = rng.random(n) < 1.0 / (1.0 + k)
    gross = np.where(win, k * RISK, -RISK)
    comm = (t["gross_pnl"] - t["net_pnl"]).to_numpy()
    s = t.copy()
    s["gross_pnl"], s["net_pnl"] = gross, gross - comm
    s["mae_usd"] = np.where(win, -RISK * rng.random(n), -RISK)
    s["mfe_usd"] = np.where(win, gross, RISK * rng.random(n) * k)
    return s


def main() -> int:
    t = M.all_trades()[M.FRIEND]
    print(f"#826 zero-edge trade shapes on the friend's {len(t)} trade dates, 2016-01..2026-10 ({RUNS} runs, seed 1)\n")
    for prod, (rules, dll) in PRODUCTS.items():
        pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
        print(prod)
        best = None
        for k in KS:
            rng = np.random.default_rng(1)
            nets = np.array([recycle(M.capped(synth(t, k, rng), dll), rules, policy=pol)["net"] for _ in range(RUNS)])
            med = float(np.median(nets))
            print(f"   k {k:>4}: median ${med:>8,.0f} (${med / 10.83:>6,.0f}/yr) | positive {np.mean(nets > 0):>4.0%} | "
                  f"10th pct ${np.percentile(nets, 10):>8,.0f}", flush=True)
            if best is None or med > best[1]:
                best = (k, med)
        print(f"   best shape: k = {best[0]} (median ${best[1]:,.0f})\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
