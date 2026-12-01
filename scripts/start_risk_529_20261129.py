"""#529 money needed to start: per start month, deepest loss, 12-month P&L, days to positive (docs/PREREG_529_START_RISK_20261129.md).

    uv run python -m scripts.start_risk_529_20261129 | tee docs/jx_runs/start_risk_529_20261129.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

T = WK.T


def book(d, costs, lo, hi):
    if "--rule522" in sys.argv:   # #522 alone (docs/PREREG_529_EXECUTOR_20261201.md v3b): no look-ahead merge
        f = R1._fills(d, "522", costs, 0.02, 3.0)
    else:
        f = D1.combined(R1._fills(d, "389", costs, 0.02, 3.0), R1._fills(d, "522", costs, 0.02, 3.0))
    f = D1.pot(f[(f["day"] >= lo) & (f["day"] <= hi)].copy())
    return f.groupby("day")["pnl"].sum().sort_index()


def starts(daily, lo, hi):
    rows = []
    s = lo
    while s + pd.DateOffset(months=12) <= hi:
        x = daily[daily.index >= s]
        cum = np.concatenate([[0.0], x.cumsum().to_numpy()])
        y1 = x[x.index < s + pd.DateOffset(months=12)].sum()
        pos = x.cumsum()
        first_pos = pos[pos > 0]
        rows.append(dict(start=s, deepest=cum.min(), y1=y1,
                         days_pos=(first_pos.index[0] - s).days if len(first_pos) else np.nan))
        s += pd.DateOffset(months=1)
    return pd.DataFrame(rows)


def report(name, r):
    w = r["deepest"]
    print(f"{name}: {len(r)} monthly starts {r['start'].min().date()}..{r['start'].max().date()}")
    print(f"   deepest loss below start: median ${w.median():,.0f} | 1 in 4 ${w.quantile(.25):,.0f} | 1 in 10 ${w.quantile(.10):,.0f} | worst ${w.min():,.0f}")
    print(f"   12-month P&L: median ${r['y1'].median():,.0f}; losing {np.mean(r['y1'] < 0):.0%}; worst ${r['y1'].min():,.0f} "
          f"(start {r.loc[r['y1'].idxmin(), 'start'].date()}); best ${r['y1'].max():,.0f}")
    print(f"   days until above the start: median {r['days_pos'].median():.0f}; never within data {r['days_pos'].isna().mean():.0%}")
    return w.quantile(.10), r["y1"].min()


def main():
    print("#529 harsh fills (2% through, costs x3), $15K pot\n")
    hl = WK.load_hl("uncharted_385_candles", "coin")
    lo, hi = T("2024-02-01"), T("2026-10-31")
    report("Hyperliquid", starts(book(hl, R9.HL_COST, lo, hi), lo, hi))
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    lo, hi = T("2020-01-01"), min(T("2026-10-31"), bn["day"].max())
    p10, worst12 = report("Binance USD-M (stress path)", starts(book(bn, D1.BN, lo, hi), lo, hi))
    print(f"\nRecommended reserve (1-in-10 deepest loss, Binance path): ${-p10:,.0f}")
    print(f"Pot-at-risk flag (any 12-month P&L < -$5,000): {'YES' if worst12 < -5000 else 'no'} (worst ${worst12:,.0f})")


if __name__ == "__main__":
    main()
