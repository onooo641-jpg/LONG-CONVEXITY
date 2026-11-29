"""Batch R14 #780: #529 on unseen November 2026 vs its monthly history (docs/PREREG_BATCH_R14_20261129.md).

    uv run python -m scripts.batch_r14_20261129 | tee docs/jx_runs/batch_r14_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

T = WK.T


def book(d, thr, cm, lo, hi):
    f = D1.combined(R1._fills(d, "389", R9.HL_COST, thr, cm), R1._fills(d, "522", R9.HL_COST, thr, cm))
    return D1.pot(f[(f["day"] >= lo) & (f["day"] <= hi)].copy())


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    hist = book(hl, 0.02, 3.0, R9.LO, R9.HI)
    m = hist.groupby(pd.to_datetime(hist["day"]).dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()
    nov_h = book(hl, 0.02, 3.0, T("2026-11-01"), T("2026-11-24"))
    nov_b = book(hl, 0.005, 1.0, T("2026-11-01"), T("2026-11-24"))
    x = nov_h["pnl"].sum()
    pct = (m < x).mean()
    print(f"#529 HL, $15K pot. History {m.index.min()}..{m.index.max()} ({len(m)} months, harsh): median ${m.median():,.0f}, "
          f"10th pct ${m.quantile(.10):,.0f}, worst ${m.min():,.0f} ({m.idxmin()})")
    print(f"November 2026 (1-24, unseen): harsh fills {len(nov_h)}, mean {nov_h['ret'].mean():+.2%}, P&L ${x:,.0f} "
          f"(percentile {pct:.0%} of months); base fills {len(nov_b)}, mean {nov_b['ret'].mean():+.2%}, P&L ${nov_b['pnl'].sum():,.0f}")
    by = nov_h.groupby(pd.to_datetime(nov_h["day"]).dt.date)["pnl"].sum()
    print("   harsh P&L by fill day: " + "; ".join(f"{d} ${v:,.0f}" for d, v in by.items()))
    flag = "OUTSIDE RANGE" if x < m.min() else ("LOW" if x < m.quantile(.10) else "IN RANGE")
    print(f"FLAG {flag}")


if __name__ == "__main__":
    main()
