"""S2d addendum: do Hyperliquid resting orders reserve margin? (docs/PREREG_UNCHARTED_20261125.md, S2d addendum).

    uv run python -m scripts.s2d_margin_20261128 | tee docs/jx_runs/s2d_margin_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB


def main():
    a = pd.read_parquet(PUB / "s2d_margin_accounts.parquet")
    a["excess"] = a["total_margin_used"] - a["pos_margin_used"]
    a["wd_gap"] = a["withdrawable"] - (a["account_value"] - a["total_margin_used"])
    print(f"accounts read {len(a)}; with resting orders {int((a['resting_notional'] > 0).sum())}")
    r = a[(a["resting_notional"] > 0)].copy()
    big = r[r["resting_over_maxlev"] > 1000]  # orders that would need > $1,000 margin at max leverage if reserved
    print(f"accounts whose resting orders would need > $1,000 margin at max leverage: {len(big)}")
    if len(big):
        ratio = big["excess"] / big["resting_over_maxlev"]
        print(f"   excess margin (total - positions) / (resting notional / max leverage): median {ratio.median():.3f}, "
              f"p10 {ratio.quantile(0.1):.3f}, p90 {ratio.quantile(0.9):.3f}")
        print(f"   accounts with |excess| < 1% of resting/maxlev: {(ratio.abs() < 0.01).mean():.0%}")
        print(f"   withdrawable - (accountValue - totalMarginUsed): median ${big['wd_gap'].median():,.2f}")
        no_pos = big[big["n_pos"] == 0]
        print(f"   of which with NO open positions: {len(no_pos)}; their total margin used median ${no_pos['total_margin_used'].median() if len(no_pos) else float('nan'):,.2f} "
              f"vs resting/maxlev median ${no_pos['resting_over_maxlev'].median() if len(no_pos) else float('nan'):,.2f}")
        cols = ["n_orders", "resting_notional", "resting_over_maxlev", "account_value", "total_margin_used", "pos_margin_used", "withdrawable", "n_pos"]
        print("\n   examples (largest resting orders):")
        print(big.sort_values("resting_notional", ascending=False)[cols].head(10).round(0).to_string(index=False))
        med = ratio.median()
        v = "NO RESERVATION" if abs(med) < 0.01 and (ratio.abs() < 0.01).mean() >= 0.7 else ("RESERVATION" if med > 0.5 else "INCONCLUSIVE")
    else:
        v = "INCONCLUSIVE (no accounts with large resting orders)"
    print(f"\nVERDICT {v}")


if __name__ == "__main__":
    main()
