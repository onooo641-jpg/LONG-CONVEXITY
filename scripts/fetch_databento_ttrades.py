"""TTRADES Addendum A: GC and CL front-month one-minute bars from Databento (Jx approved up to $40 of credit, 2026-12-15).

    DATABENTO_API_KEY=... uv run python scripts/fetch_databento_ttrades.py --max-cost-usd 36
Quotes first (free); buys only if the quote is within the cap. Output: data/cache/db1m/<GC|CL>_1m.parquet
(ts, open, high, low, close, instrument_id). Licensed: never committed.
"""
import argparse
import os
import sys
from pathlib import Path

import databento as db
import pandas as pd

OUT = Path("data/cache/db1m")
SYMS = {"GC": "GC.v.0", "CL": "CL.v.0"}
START, END = "2016-01-01", "2026-12-01"
YEARS = [(f"{y}-01-01", f"{y + 1}-01-01") for y in range(2016, 2026)] + [("2026-01-01", END)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-cost-usd", type=float, required=True)
    a = ap.parse_args()
    c = db.Historical(os.environ["DATABENTO_API_KEY"])
    kw = dict(dataset="GLBX.MDP3", stype_in="continuous", schema="ohlcv-1m")
    quotes = {k: c.metadata.get_cost(symbols=[s], start=START, end=END, **kw) for k, s in SYMS.items()}
    total = sum(quotes.values())
    for k, q in quotes.items():
        print(f"quote {SYMS[k]} ohlcv-1m {START}..{END}: ${q:.2f}", flush=True)
    print(f"quote total: ${total:.2f} (cap ${a.max_cost_usd:.2f})", flush=True)
    if total > a.max_cost_usd:
        print("ABORT: quote above cap; nothing bought", flush=True)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    for k, s in SYMS.items():
        parts = []
        for s0, s1 in YEARS:
            df = c.timeseries.get_range(symbols=[s], start=s0, end=s1, **kw).to_df()
            parts.append(df)
            print(f"  {k} {s0}: {len(df)} rows", flush=True)
        df = pd.concat(parts).reset_index()
        df = df.rename(columns={"ts_event": "ts"})[["ts", "open", "high", "low", "close", "volume", "instrument_id"]]
        df = df.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
        df.to_parquet(OUT / f"{k}_1m.parquet")
        print(f"wrote {k}: {len(df)} rows {df['ts'].min()} .. {df['ts'].max()}, contracts {df['instrument_id'].nunique()}",
              flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
