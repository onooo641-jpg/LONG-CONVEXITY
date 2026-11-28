"""Batch R4 #741: #555 Upbit pump-day short on unseen Binance perps 2020-06..2023-05 (docs/PREREG_BATCH_R4_20261128.md).

    uv run python -m scripts.batch_r4_20261128 | tee docs/jx_runs/batch_r4_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d8_20261128 as D8
import scripts.batch_wk_20261128 as WK
from scripts.batch_nf5_20261128 import EXCL

LO, HI, H, COST = pd.Timestamp("2020-06-01"), pd.Timestamp("2023-05-28"), 3, 0.0010


def main():
    up = pd.read_parquet(WK.PUB / "distinct_upbit_1d.parquet")
    up["day"] = pd.to_datetime(up["day"]).dt.tz_localize(None) if getattr(pd.to_datetime(up["day"]).dt, "tz", None) else pd.to_datetime(up["day"])
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn["tk"] = bn["coin"].map(D8.base)
    bn["day"] = bn["day"].dt.tz_localize(None)
    px = bn.drop_duplicates(["tk", "day"]).pivot(index="day", columns="tk", values="c").sort_index()
    btc = px["BTC"]
    trades = []
    for coin, g in up.groupby("coin"):
        coin = str(coin).upper()
        if coin in EXCL or coin not in px:
            continue
        g = g.set_index("day").sort_index()
        val, cl = g["krw_value"], g["krw_close"]
        med = val.shift().rolling(30, min_periods=20).median()
        ret = cl.pct_change()
        busy = None
        for i, d in enumerate(g.index):
            if not (LO <= d <= HI):
                continue
            if not (val.iloc[i] >= 10 * med.iloc[i] and ret.iloc[i] >= 0.3):
                continue
            if busy is not None and d <= busy:
                continue
            d1 = d + pd.Timedelta(days=H)
            if d not in px.index or d1 not in px.index or not (px.at[d, coin] > 0 and px.at[d1, coin] > 0):
                continue
            r = -((px.at[d1, coin] / px.at[d, coin] - 1) - (btc[d1] / btc[d] - 1)) - COST
            trades.append((d, coin, r))
            busy = d1
    t = pd.DataFrame(trades, columns=["d", "coin", "r"])
    rr = px.drop(columns=[c for c in ("BTC", "ETH") if c in px])
    ex = -((rr.shift(-H) / rr - 1).sub(btc.shift(-H) / btc - 1, axis=0)) - COST
    base = float(ex.loc[LO:HI].stack().mean())
    print(f"#741 #555 Upbit pump-day short, Binance perps {LO.date()}..{HI.date()}: {len(t)} trades on {t['coin'].nunique() if len(t) else 0} coins")
    print(f"   random alt-short 3 d baseline {base:+.2%}")
    if t.empty:
        print("   VERDICT DOES NOT HOLD (no trades)")
        return
    r = t["r"]
    tt = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan
    ex3 = r.sort_values().iloc[:-3].sum() if len(r) > 3 else np.nan
    print(f"   mean {r.mean():+.2%} (t {tt:.2f}), median {r.median():+.2%}, win {(r > 0).mean():.0%}; sum without 3 best {ex3:+.1%}")
    for y, g in t.groupby(t["d"].dt.year):
        print(f"   {y}: trades {len(g)}, mean {g['r'].mean():+.2%}")
    print(f"   at $3,000 per trade: ${3000 * r.sum() / ((HI - LO).days / 365.25):,.0f}/yr")
    ok = len(r) >= 15 and r.mean() >= 0.02 and tt >= 2 and ex3 > 0 and r.mean() >= base + 0.01
    print(f"   VERDICT {'HOLDS on the unseen era' if ok else 'DOES NOT HOLD'}")


if __name__ == "__main__":
    main()
