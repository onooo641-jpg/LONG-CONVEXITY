"""Batch R3 #732-#733: #682/#683 on unseen Binance listings 2023-06..2026-10 (docs/PREREG_BATCH_R3_20261128.md).

    uv run python -m scripts.batch_r3_20261128 | tee docs/jx_runs/batch_r3_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf15_20261128 as B15
import scripts.batch_nf34_20261128 as N34

T = N34.T
LO, HI = T("2023-06-01"), T("2026-10-31")


def judge(num, label, e):
    print(f"{num} {label}")
    e = e[(e["listed"] >= LO) & (e["listed"] <= HI)] if len(e) else e
    if e.empty:
        print("   no fills\n")
        return
    s = N34.stats(e)
    print(N34.fmt("listed 2023-06..2026-10", s))
    st = (e["ret"] - 0.00035).mean()
    print(f"   stress mean {st:+.2%}")
    yrs = ((HI - LO).days + 1) / 365.25
    print(f"   $/yr at registered size (no pot cap needed: one fill at a time per listing): ${(e['size'] * e['ret']).sum() / yrs:,.0f}")
    for y, g in e.groupby(e["listed"].dt.year):
        print(f"   listed {y}: fills {len(g)} on {g['coin'].nunique()} listings, mean {g['ret'].mean():+.2%}")
    ok = s.get("n", 0) >= 30 and s["m"] >= 0.003 and s["t"] >= 2 and s["ex3"] > 0 and st > 0
    print(f"   VERDICT {'HOLDS on unseen listings' if ok else 'DOES NOT HOLD'}\n")


def main():
    bn = pd.read_parquet(B15.PUB / "batchr3_binance_new_1h.parquet")
    g = B15.prep(bn.assign(t=bn["t"].astype("int64")))
    first = g.groupby("coin")["ts"].min()
    print(f"Binance new listings (first bar >= 2023-06-01): {int((first >= LO).sum())} of {len(first)} symbols fetched\n")
    judge("#732", "#682 rule: first 72h, bid at prev-hour close x 0.92, exit +4h", N34.new_listing_trades(g, LO, "bid4h", 0.0007))
    judge("#733", "#683 rule: same bid, exit same-hour close", N34.new_listing_trades(g, LO, "bidA", 0.0007))


if __name__ == "__main__":
    main()
