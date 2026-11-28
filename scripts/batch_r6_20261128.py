"""Batch R6 #758: #529 on Binance 2023-06..2026-10 incl. the 2025-26 crash era (docs/PREREG_BATCH_R6_20261128.md).

    uv run python -m scripts.batch_r6_20261128 | tee docs/jx_runs/batch_r6_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_wk_20261128 as WK

T = WK.T
LO, HI = T("2023-06-01"), T("2026-10-30")


def profile(label, f):
    f = D1.pot(f[(f["day"] >= LO) & (f["day"] <= HI)].copy())
    r = f["ret"]
    t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r)))
    yrs = ((HI - LO).days + 1) / 365.25
    m = f.groupby(f["day"].dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()
    cum = m.cumsum()
    dd = float((cum - cum.cummax()).min())
    sub = f[(f["day"] >= T("2025-09-01")) & (f["day"] <= T("2026-07-31"))]
    print(f"{label}: fills {len(f)}, mean {r.mean():+.2%} (t {t:.2f}), ${f['pnl'].sum() / yrs:,.0f}/yr")
    print(f"   monthly: mean ${m.mean():,.0f}, worst ${m.min():,.0f} ({m.idxmin()}), losing {(m < 0).mean():.0%}, max drawdown ${dd:,.0f}")
    print(f"   2025-09..2026-07: fills {len(sub)}, mean {sub['ret'].mean():+.2%}, P&L ${sub['pnl'].sum():,.0f}")
    for (y, h), g in f.groupby([f["day"].dt.year, (f["day"].dt.month > 6).astype(int)]):
        print(f"   {y}-H{h + 1}: fills {len(g)}, mean {g['ret'].mean():+.2%}, P&L ${g['pnl'].sum():,.0f}")
    return r.mean(), t, m, dd


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    print(f"Binance USD-M daily: {bn['coin'].nunique()} symbols, {bn['day'].min().date()}..{bn['day'].max().date()}\n")
    a389 = D1.fills389(bn, D1.BN)
    a522 = D1.fills_k(bn, 4, D1.BN, 1)
    mean, t, m, dd = profile("#758 #529 on Binance 2023-06..2026-10", D1.combined(a389, a522))
    print()
    profile("(comparison) #389 alone, same window", a389)
    ok = mean > 0 and t >= 2 and m.min() >= -3000 and dd >= -6000 and (m < 0).mean() <= 0.35
    print(f"\nVERDICT {'HOLDS incl. the crash era' if ok else 'DOES NOT HOLD'} (mean > 0, t >= 2, worst month >= -$3K, max DD >= -$6K, losing months <= 35%)")


if __name__ == "__main__":
    main()
