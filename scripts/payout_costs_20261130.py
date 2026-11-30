"""International payout costs on the prop plan (Topstep: wire only, $30 per payout, Nov 2026; FX/bank-receiving cost assumed 1.5%).

    uv run python -m scripts.payout_costs_20261130 | tee docs/jx_runs/payout_costs_20261130.txt
"""
import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.audit_pre_live_20261126 as A
from backtest.recycle import recycle  # noqa: E402

rules, risk, dll = A.PRODUCTS["Topstep 50K Consistency path"]
out = recycle(A.prep(A.T, dll), rules, policy=A.pol(rules))
cash = out["cash"]
n = out["payouts"]
wire = 30.0 * n
fx = 0.015 * cash if cash else float("nan")
print(f"Topstep 50K Consistency 2016-26 (real-time model): net ${out['net']:,.0f}, payouts {n}, cash withdrawn ${cash:,.0f}")
print(f"   wire fees $30 x {n} = ${wire:,.0f}; FX/bank receiving at 1.5% (assumed) = ${fx:,.0f}")
print(f"   net after international payout costs ${out['net'] - wire - fx:,.0f} ({(out['net'] - wire - fx) / out['net']:.0%} of model)")
