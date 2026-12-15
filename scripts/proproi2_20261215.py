# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""PROPROI2: the 7 approved prop products on today's corrected Z book, $1,300, 1 min late (docs/PREREG_PROPROI2_20261215.md).

    uv run python -m scripts.proproi2_20261215 | tee docs/jx_runs/proproi2_20261215.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI
from backtest.recycle import Policy, recycle
from scripts.radar_price import MODELS

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.portfolio_my_20261123 import P

PC = ZI.PC
ts_std = MODELS["topstep50"][0]
td = [x for x in MODELS["tradeday"] if "85" in x[0]][0]
ROWS = [  # name, rules, dll, closed-balance breach (BREACHAUDIT)
    ("LucidDaily 50K EOD ($85.40 promo)", P["LucidDaily 50K EOD (promo $85.40)"][0], None, True),
    ("TTP Futures Prime 50K ($99)", P["TTP Futures Prime 50K"][0], None, True),
    ("DayTraders EOD 50K ($105)", P["DayTraders EOD 50K ($105)"][0], 1250.0, False),
    ("Topstep 50K Consistency", P["Topstep 50K Consistency path"][0], None, False),
    ("Topstep 50K Standard", ts_std[1], None, False),
    ("LucidFlex 50K DLL ($80.50)", P["LucidFlex 50K DLL ON ($80.50)"][0], 1200.0, True),
    ("TradeDay 50K ($85 code)", td[1], None, False),
]
WINS = {"2024-26": ("2024-01-01", "2026-10-30"), "2016-26": ("2016-01-01", "2026-10-30")}


def one(t, rules, dll, closed, lo, hi):
    t = t[(t["entry_ts"] >= pd.Timestamp(lo, tz="UTC")) & (t["entry_ts"] < pd.Timestamp(hi, tz="UTC"))]
    if dll:
        t = PC.capped_mae(t, dll)
    t = t.sort_values("exit_ts").reset_index(drop=True)
    rules = dc.replace(rules, realtime_mll=not closed)
    out = recycle(t, rules, policy=Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST)
    tl = pd.DataFrame(out["timeline"])
    months = pd.period_range(lo, pd.Timestamp(hi) - pd.Timedelta(days=1), freq="M")
    tl["m"] = pd.to_datetime(tl.ts).dt.tz_localize(None).dt.to_period("M")
    cum = tl.groupby("m")["net"].last().reindex(months).ffill().fillna(0)
    dip = float((cum - np.maximum.accumulate(np.maximum(cum, 0))).min())
    return out, dip, (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25


def main() -> int:
    t = ZI.C875._book(ZI.C875._bars(), {}, 1300.0, True)
    print("PROPROI2: the 7 approved prop products, Z at $1,300, certain-only, 1 min late, ONE account each, "
          "breach basis per BREACHAUDIT; before platform fees and FX\n")
    for w, (lo, hi) in WINS.items():
        print(f"--- {w} ---")
        print(f"{'product':<36}{'net/yr':>9}{'fees/yr':>9}{'ROI on fees':>12}{'worst dip':>11}{'return on cash':>16}"
              f"{'bought':>8}{'payouts':>9}")
        for name, rules, dll, closed in ROWS:
            out, dip, yrs = one(t, rules, dll, closed, lo, hi)
            py = out["net"] / yrs
            print(f"{name:<36}{py:>+9,.0f}{out['cost'] / yrs:>9,.0f}{out['roi']:>12.0%}{dip:>11,.0f}"
                  f"{(py / abs(dip) if dip else float('nan')):>16.0%}{out['accounts_bought']:>8}{out['payouts']:>9}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
