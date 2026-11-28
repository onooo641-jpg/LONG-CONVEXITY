"""Batch D4 #686-#687: #529 and #536 on Binance spot 2018-01..2019-12 (docs/PREREG_BATCH_D4_20261128.md).

    uv run python -m scripts.batch_d4_20261128 | tee docs/jx_runs/batch_d4_20261128.txt

USDT pairs are used where they exist; otherwise the BTC-quoted pair is used and its returns are measured in BTC terms (a wick bid and
its same/next-day exit are a within-pair trade), with quote volume converted to USD at that day's BTCUSDT close.
"""
from __future__ import annotations

import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_d3_20261128 as D3
import scripts.batch_nf14_20261128 as B14
import scripts.batch_wk_20261128 as WK

T = WK.T
WIN = (T("2018-01-01"), T("2019-12-31"))
YEARS = [("2018", T("2018-01-01"), T("2018-12-31")), ("2019", T("2019-01-01"), T("2019-12-31"))]
SPOT = (0.001, 0.001)


def load():
    d = pd.read_parquet(WK.PUB / "batchd4_binance_spot_1d.parquet")
    d["day"] = pd.to_datetime(d["t"], unit="s", utc=True).dt.normalize()
    d = d.drop_duplicates(["sym", "day"])
    btc = d[d["sym"] == "BTCUSDT"].set_index("day")["c"]
    d["base"] = d["sym"].str.replace(r"(USDT|BTC)$", "", regex=True)
    d["quote"] = d["sym"].str.extract(r"(USDT|BTC)$")[0]
    has_usdt = set(d.loc[d["quote"] == "USDT", "base"])
    d = d[(d["quote"] == "USDT") | (~d["base"].isin(has_usdt) & (d["base"] != ""))].copy()
    d["usdvol"] = d["qvol"] * d["day"].map(btc).where(d["quote"] == "BTC", 1.0)
    d = d.rename(columns={"sym": "coin"})
    return d.dropna(subset=["usdvol"]), btc


def main():
    d, btc = load()
    print(f"Binance spot daily: {d['coin'].nunique()} pairs used ({(d.drop_duplicates('coin')['coin'].str.endswith('USDT')).sum()} USDT, rest BTC-quoted), "
          f"{d['day'].min().date()}..{d['day'].max().date()}\n")
    D1.WIN, D1.YEARS, D3.WIN, D3.YEARS = WIN, YEARS, WIN, YEARS
    reg = (btc / btc.shift(90) - 1).apply(lambda x: "bull" if x > 0.2 else ("bear" if x < -0.2 else "flat") if pd.notna(x) else "n/a")
    a389, a389s = D1.fills389(d, SPOT), D1.fills389(d, SPOT, 1.5)
    a522, a522s = D1.fills_k(d, 4, SPOT, 1), D1.fills_k(d, 4, SPOT, 1, 1.5)
    D3.durability("#686", "#529 = #389 + #522 on one pot (spot)", D1.combined(a389, a522), D1.combined(a389s, a522s), reg)
    nd = d.rename(columns={"usdvol": "v_usd"})[["coin", "day", "o", "h", "l", "c", "v_usd"]].copy()
    nd["venue"] = "binance_spot"
    B14.MK, B14.TK = SPOT
    f = B14.wick(nd, "new")
    f15 = B14.wick(nd, "new", 1.5)
    f = f[f["day"] >= T("2018-01-01")] if len(f) else f
    D3.durability("#687", "#536 new pairs, first 30 days, bid at prev close x 0.85 (spot)", f, f15, reg)


if __name__ == "__main__":
    main()
