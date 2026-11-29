"""Batch D13 #777: durable test of #555 Upbit pump-day short on 2020-05..2023-05, priced on Binance USD-M perps
(docs/PREREG_BATCH_D13_20261129.md).

    uv run python -m scripts.batch_d13_20261129 | tee docs/jx_runs/batch_d13_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

EXCL = {"BTC", "USDT", "USDC", "USDE", "USD1"}  # as NF5
LO, HI = pd.Timestamp("2020-05-01"), pd.Timestamp("2023-05-31")
H, COST = 3, 0.0009


def binance_px():
    b = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet", columns=["sym", "t", "c"])
    b["day"] = pd.to_datetime(b["t"], unit="s").dt.normalize()
    b = b.drop_duplicates(["sym", "day"])
    return b.pivot(index="day", columns="sym", values="c").sort_index()


def signals(up):
    out = []
    for coin, g in up.groupby("coin"):
        if coin in EXCL:
            continue
        g = g.set_index("day").sort_index()
        val, cl = g["krw_value"], g["krw_close"]
        med = val.shift().rolling(30, min_periods=20).median()
        ret = cl.pct_change()
        hit = (val >= 10 * med) & (ret >= 0.3)
        for d in g.index[hit.fillna(False).to_numpy()]:
            if LO <= d <= HI:
                out.append((coin, d))
    return out


def main():
    run(LO, HI, verdict=True)
    print("\nPipeline check (not part of the verdict): same code on the Hyperliquid-era window 2023-06..2026-10 priced on Binance perps")
    run(pd.Timestamp("2023-06-01"), pd.Timestamp("2026-10-28"), verdict=False)


def run(lo, hi, verdict):
    global LO, HI
    LO, HI = lo, hi
    up = pd.read_parquet(WK.PUB / "distinct_upbit_1d.parquet")
    up["day"] = pd.to_datetime(up["day"])
    px = binance_px()
    btc = px["BTCUSDT"]
    sig = signals(up)
    trades, skipped, busy = [], 0, {}
    for coin, d in sorted(sig, key=lambda x: x[1]):
        if coin in busy and d <= busy[coin]:
            continue
        sym = f"{coin}USDT" if f"{coin}USDT" in px else (f"1000{coin}USDT" if f"1000{coin}USDT" in px else None)
        d1 = d + pd.Timedelta(days=H)
        if sym is None or d not in px.index or d1 not in px.index or not (px.at[d, sym] > 0) or not (px.at[d1, sym] > 0):
            skipped += 1
            continue
        trades.append((d, coin, -((px.at[d1, sym] / px.at[d, sym] - 1) - (btc[d1] / btc[d] - 1)) - COST))
        busy[coin] = d1
    t = pd.DataFrame(trades, columns=["d", "coin", "r"])
    alts = px.drop(columns=["BTCUSDT", "ETHUSDT"], errors="ignore").loc[LO:HI + pd.Timedelta(days=H)]
    ex = -((alts.shift(-H) / alts - 1).sub(btc.loc[alts.index].shift(-H) / btc.loc[alts.index] - 1, axis=0)) - COST
    base = float(ex.loc[LO:HI].stack().mean())
    print(f"#555 durable test: Upbit pump-day short, signals {LO.date()}..{HI.date()}, priced on Binance USD-M perps")
    print(f"   Upbit signals in window {len(sig)}; traded {len(t)}; skipped (no Binance perp / no prices) {skipped}")
    print(f"   random Binance alt-short baseline (3 d excess): {base:+.2%}")
    n = len(t)
    if n == 0:
        print("VERDICT NOT TESTABLE (no trades)")
        return
    r = t["r"]
    tt = r.mean() / (r.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan
    ex3 = r.sort_values().iloc[:-3].sum() if n > 3 else np.nan
    print(f"   trades {n}, mean {r.mean():+.2%} (median {r.median():+.2%}, t {tt:.2f}), positive {(r > 0).mean():.0%}, "
          f"sum without best 3 {ex3:+.2f}")
    bad = []
    for y, g in t.groupby(t["d"].dt.year):
        print(f"   {y}: n {len(g)}, mean {g['r'].mean():+.2%}")
        if len(g) >= 5 and g["r"].mean() < -0.02:
            bad.append(y)
    if n < 15:
        v = "NOT TESTABLE (fewer than 15 trades)"
    else:
        ok = r.mean() >= 0.02 and tt >= 2 and r.mean() >= base + 0.01 and ex3 > 0 and not bad
        v = "DURABLE" if ok else "NOT DURABLE"
    if verdict:
        print(f"VERDICT {v}")


if __name__ == "__main__":
    main()
