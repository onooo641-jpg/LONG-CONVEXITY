"""Batch NF45 #760-#762: Bittensor mining economics for a newcomer (docs/PREREG_BATCH_NF45_20261129.md).

    uv run python -m scripts.batch_nf45_20261129 | tee docs/jx_runs/batch_nf45_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB


def gini(x):
    x = np.sort(np.asarray(x, float))
    if x.sum() <= 0:
        return np.nan
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum()))


def main():
    m = pd.read_parquet(PUB / "batchnf45_miners.parquet")
    s = pd.read_parquet(PUB / "batchnf45_subnets.parquet").set_index("netuid")
    tao = float(s["tao_usd"].iloc[0])
    print(f"subnets {len(s)}, UIDs {len(m):,}, TAO ${tao:,.2f}, block {int(m['block'].iloc[0]):,}")
    tot = m.groupby("netuid")["emission"].sum() * (7200 / s["tempo"].reindex(m["netuid"].unique()).values)
    print(f"sanity: median subnet total emission per day {np.median(tot):,.1f} alpha (expect order 10^3 if units are alpha per tempo)\n")
    mi = m[~m["validator_permit"]].copy()
    mi["usd_day"] = mi["emission"] * (7200 / mi["netuid"].map(s["tempo"])) * mi["netuid"].map(s["alpha_price_tao"]) * tao
    mi["tenure_d"] = (mi["block"] - mi["reg_block"]) / 7200
    rows = []
    for n, g in mi.groupby("netuid"):
        if len(g) < 20:
            continue
        burn_usd = float(s.at[n, "burn_tao"]) * tao
        ten = float(g["tenure_d"].median())
        burn_m = burn_usd * 30 / max(ten, 30)
        p25 = float(g["usd_day"].quantile(0.25))
        rows.append({"netuid": n, "miners": len(g), "p25_day": p25, "median_day": float(g["usd_day"].median()),
                     "p75_day": float(g["usd_day"].quantile(0.75)), "earning_share": float((g["usd_day"] > 0).mean()),
                     "gini": gini(g["usd_day"]), "burn_usd": burn_usd, "tenure_med_d": ten, "burn_month": burn_m,
                     "net150": p25 * 30 - 150 - burn_m, "net600": p25 * 30 - 600 - burn_m})
    r = pd.DataFrame(rows).sort_values("net150", ascending=False)
    pd.set_option("display.width", 220)
    print("Top 20 subnets by newcomer net/month at a $150 server (p25 miner earnings):")
    print(r.head(20).round(2).to_string(index=False))
    print(f"\nsubnets with >= 20 miners: {len(r)}; median miner earning share {r['earning_share'].median():.0%}; median Gini {r['gini'].median():.2f}")
    for num, col in (("#760", "net150"), ("#761", "net600")):
        k = int((r[col] >= 100).sum())
        print(f"{num} subnets with newcomer net >= $100/month: {k} -> {'SURVIVES snapshot (4-week forward log + task desk check)' if k >= 3 else 'KILL (Stage 1)'}")
    print(f"#762 concentration: median Gini {r['gini'].median():.2f}; subnets where < 50% of miners earn anything: {int((r['earning_share'] < 0.5).sum())}")


if __name__ == "__main__":
    main()
