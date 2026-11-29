"""Topstep Live call-up risk: XFA ends after N payouts (docs/PREREG_TOPSTEP_CALLUP_20261129.md).

    uv run python -m scripts.topstep_callup_20261129 | tee docs/jx_runs/topstep_callup_20261129.txt
"""
import contextlib
import dataclasses as dc
import io

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.audit_pre_live_20261126 as A
from backtest.recycle import recycle  # noqa: E402
from scripts.firms2_20261120 import worst_dip  # noqa: E402
from scripts.radar_price import flip  # noqa: E402

rules0, risk, dll = A.PRODUCTS["Topstep 50K Consistency path"]
t = A.prep(A.T, dll)
g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
yrs = 10 + 10 / 12
print("Topstep 50K Consistency path, real-time model, friend's NQ trades at $900, 2016-01..2026-10; Live income counted as $0")
base = None
for n in (None, 5, 3, 2, 1):
    r = dc.replace(rules0, max_payouts_per_xfa=n)
    out = recycle(t, r, policy=A.pol(r))
    rng = np.random.default_rng(1)
    fl = np.array([recycle(flip(t, g, comm, rng.choice([-1, 1], len(t))), r, policy=A.pol(r))["net"] for _ in range(200)])
    base = out["net"] if n is None else base
    lab = "no call-up (baseline)" if n is None else f"call-up after {n} payout(s)"
    print(f"   {lab:<28} net ${out['net']:>8,.0f} (${out['net'] / yrs:,.0f}/yr, {out['net'] / base:.0%} of baseline), "
          f"payouts {out['payouts']}, worst dip ${worst_dip(out):,.0f}; coin-flip median ${np.median(fl):,.0f}, positive {np.mean(fl > 0):.0%}")

print("\nAddendum 1: trader-level count (payouts since the last call-up, across XFAs; all XFAs close at a call-up)")
for n in (5, 4, 3):
    r = dc.replace(rules0, max_payouts_per_cycle=n)
    out = recycle(t, r, policy=A.pol(r))
    rng = np.random.default_rng(1)
    fl = np.array([recycle(flip(t, g, comm, rng.choice([-1, 1], len(t))), r, policy=A.pol(r))["net"] for _ in range(200)])
    print(f"   call-up after {n} payouts (trader){'':<8} net ${out['net']:>8,.0f} (${out['net'] / yrs:,.0f}/yr, {out['net'] / base:.0%} of baseline), "
          f"payouts {out['payouts']}, worst dip ${worst_dip(out):,.0f}; coin-flip median ${np.median(fl):,.0f}, positive {np.mean(fl > 0):.0%}")

print("\nAddendum 2: call-up when the trader's cash payouts since the last call-up reach $X (official page: average over $40k lifetime)")
for x in (40_000, 20_000, 10_000):
    r = dc.replace(rules0, max_payout_usd_per_cycle=x)
    out = recycle(t, r, policy=A.pol(r))
    rng = np.random.default_rng(1)
    fl = np.array([recycle(flip(t, g, comm, rng.choice([-1, 1], len(t))), r, policy=A.pol(r))["net"] for _ in range(200)])
    print(f"   call-up at ${x:,} paid out{'':<12} net ${out['net']:>8,.0f} (${out['net'] / yrs:,.0f}/yr, {out['net'] / base:.0%} of baseline), "
          f"payouts {out['payouts']}, worst dip ${worst_dip(out):,.0f}; coin-flip median ${np.median(fl):,.0f}, positive {np.mean(fl > 0):.0%}")
