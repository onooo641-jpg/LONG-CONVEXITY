"""AUDITW addendum A: Topstep Live call-up sensitivity for W and his original at $1,300 (C1-C5, strict fills).

    uv run python -m scripts.audit_w_callup_20261207 | tee docs/jx_runs/audit_w_callup_20261207.txt
"""
import dataclasses as dc

import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

M = A.M
TS, TS_DLL = A.FIRMS_COST["Topstep"]
CASES = {"call-up off (as reported)": {}, "call-up at $40K paid": {"max_payout_usd_per_cycle": 40_000.0},
         "call-up at $20K paid": {"max_payout_usd_per_cycle": 20_000.0}, "call-up after 3 payouts": {"max_payouts_per_cycle": 3}}


def trades(name, bars):
    kw, risk = A.CONFIGS[name]
    o = A.snap_orders(generate_orders(bars, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    t = M._filled(simulate(o, bars, BacktestConfig(risk_per_trade_usd=risk, entry_fill_mode="through", exit_fill_mode="through")))
    return t.sort_values("exit_ts").reset_index(drop=True)


def main():
    bars = D.load("1m")
    print("AUDITW addendum A: Topstep 50K Consistency with the Live call-up (Live income $0, new Combine after a call-up)")
    print("C1-C5, strict fills; $/yr per account: 2016-26 time-weighted / HOLDOUT 2024-26\n")
    for name in ("His original at $1,300", "W"):
        t = trades(name, bars)
        for case, kw in CASES.items():
            ev = A.evaluate(t, {"Topstep": (M.R(TS, **kw), TS_DLL)}, True)["Topstep"]
            print(f"  {name:<24} {case:<26} {ev['2016-26']:>7,.0f} / {ev['HOLDOUT']:>7,.0f}")


if __name__ == "__main__":
    main()
