"""R7 diagnostic (post-run, not pre-registered): HL wick-hour volume behind #529 fills, 2026-04..2026-10 (HL hourly data on disk).

    uv run python -m scripts.batch_r7_diag_20261129 | tee docs/jx_runs/batch_r7_diag_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_wk_20261128 as WK

T = WK.T


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    f = D1.combined(R1._fills(hl, "389", (0.00015, 0.00045), 0.005, 1.0), R1._fills(hl, "522", (0.00015, 0.00045), 0.005, 1.0))
    f = f[(f["day"] >= T("2026-04-26")) & (f["day"] <= T("2026-10-31"))].copy()
    low = hl.set_index(["coin", "day"])["l"]
    f["lvl"] = [float(low.get((c, d), np.nan)) / (1 - dp) for c, d, dp in zip(f["coin"], f["day"], f["depth"])]
    h = pd.read_parquet(WK.PUB / "wickscale_hl_1h.parquet")
    h["day"] = pd.to_datetime(h["t"], unit="ms", utc=True).dt.normalize()
    h["v_usd"] = h["v"] * h["c"]
    m = h.merge(f[["coin", "day", "lvl"]], on=["coin", "day"], how="inner")
    below = m[m["l"] <= m["lvl"]]
    agg = below.groupby(["coin", "day"]).agg(wick_vol=("v_usd", "sum"), hours=("v_usd", "size")).reset_index()
    g = f.merge(agg, on=["coin", "day"], how="left")
    has = g["coin"].isin(set(h["coin"]))
    g = g[has].copy()
    g["wick_vol"] = g["wick_vol"].fillna(0.0)
    print(f"HL #529 fills 2026-04-26..10-31 with hourly data: {len(g)} (no hourly bar at/below bid: {int((g['wick_vol'] == 0).sum())})")
    q = g["wick_vol"].quantile([0.1, 0.25, 0.5, 0.75])
    print(f"   volume in hours at/below the bid: p10 ${q[0.1]:,.0f}, p25 ${q[0.25]:,.0f}, median ${q[0.5]:,.0f}, p75 ${q[0.75]:,.0f}")
    print(f"   one-hour wicks: {(g['hours'] == 1).mean():.0%}")
    for cap in (1500, 3000, 6000):
        for share in (0.05, 0.10):
            ok = (share * g["wick_vol"] >= cap).mean()
            print(f"   fill size ${cap:,} fits within {share:.0%} of wick-hour volume on {ok:.0%} of fills")
    # P&L-weighted: realised size = min(cap, share x wick volume)
    yrs = ((T("2026-10-31") - T("2026-04-26")).days + 1) / 365.25
    for cap in (1500, 3000, 6000):
        WK.POT = cap * 10
        x = g.assign(size=np.minimum(cap, 0.10 * g["wick_vol"]))
        x = D1.pot(x)
        y = g.assign(size=np.minimum(cap, WK.VOL_SHARE * g["wick_vol"] * 0 + cap))
        y = D1.pot(y)
        print(f"   cap ${cap:,} (pot ${cap * 10:,}): $/yr with size <= 10% of wick-hour volume ${x['pnl'].sum() / yrs:,.0f} "
              f"vs uncapped by wick volume ${y['pnl'].sum() / yrs:,.0f}")
    WK.POT = 15000


if __name__ == "__main__":
    main()
