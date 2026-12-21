"""Fetch Dukascopy one-minute BID and ASK candles (full day, every minute) for TTRADES (docs/PREREG_TTRADES_20261215.md).

Cache: data/cache/duka1m/<INS>_<SIDE>_<YYYYMMDD>.npy (ignored by git; raw data is not committed).
Output: data/cache/duka1m/<INS>_1m.parquet with ts (UTC), open/high/low/close (BID) and spread (ASK close - BID close).
Run: uv run python -m scripts.fetch_duka1m_20261215 XAUUSD LIGHTCMDUSD
"""
import lzma
import struct
import sys
import os
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

CACHE = Path("data/cache/duka1m")
UA = {"User-Agent": "Mozilla/5.0"}
DIV = {"XAUUSD": 1000.0, "LIGHTCMDUSD": 1000.0, "USATECHIDXUSD": 1000.0,
       "DEUIDXEUR": 1000.0, "GBRIDXGBP": 1000.0, "JPNIDXJPY": 1000.0}  # CFDOPEN2 probe: GBR 7,745.7, JPN 38,636.5  # US100: checked by the CFDVERIFY price sanity print
START, END = "2016-01-01", "2026-11-30"
DEADLINE = float(os.environ.get("DUKA_DEADLINE", "inf"))  # epoch seconds; set by Actions jobs with a time limit


def day(ins, side, dd):
    f = CACHE / f"{ins}_{side}_{dd:%Y%m%d}.npy"
    if f.exists():
        return np.load(f)
    if time.time() > DEADLINE:  # past the job's deadline: stop fetching so the partial table is still written
        return None
    url = f"https://datafeed.dukascopy.com/datafeed/{ins}/{dd.year}/{dd.month - 1:02d}/{dd.day:02d}/{side}_candles_min_1.bi5"
    raw, st = b"", None
    for k in range(10):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                raw, st = r.read(), r.status
                break
        except urllib.error.HTTPError as e:
            st = e.code
            if e.code == 404:
                break
            time.sleep(min(60, 5 * (k + 1)))  # 429 rate limit / 503: back off
        except Exception:  # noqa: BLE001
            time.sleep(min(60, 5 * (k + 1)))
    if st not in (200, 404):
        return None
    rows = np.zeros((0, 6))
    if raw:
        b = lzma.decompress(raw)
        rows = np.array([struct.unpack(">IIIIIf", b[i:i + 24]) for i in range(0, len(b) - 23, 24)], dtype=float)
        rows = rows[rows[:, 5] > 0]  # minutes with ticks only (flat filler candles have zero volume)
        rows[:, 1:5] /= DIV[ins]
        rows[:, 0] += pd.Timestamp(dd, tz="UTC").timestamp()
    np.save(f, rows)
    return rows


def build(ins, workers=3, start=START, end=END, out=None, weekdays=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    days = list(pd.date_range(start, end, freq="D"))
    if weekdays:  # US cash-session studies only need Monday-Friday UTC days (13:30-21:00 UTC)
        days = [d for d in days if d.dayofweek < 5]
    sides = {}
    for side in ("BID", "ASK"):
        t0, miss, got = time.time(), 0, []
        with ThreadPoolExecutor(workers) as ex:
            for i, r in enumerate(ex.map(lambda d: day(ins, side, d), days)):
                if r is None:
                    miss += 1
                elif len(r):
                    got.append(r)
                if i % 500 == 0:
                    print(f"  {ins} {side} {i}/{len(days)} {time.time() - t0:.0f}s missing {miss}", flush=True)
        a = np.concatenate(got) if got else np.zeros((0, 6))
        sides[side] = pd.DataFrame(a[:, :5], columns=["t", "open", "close", "low", "high"]).set_index("t")
        print(f"  {ins} {side}: {len(a)} minutes, missing days {miss}", flush=True)
    bid, ask = sides["BID"], sides["ASK"]
    df = bid.copy()
    df["spread"] = (ask["close"].reindex(df.index) - df["close"]).clip(lower=0)
    df["spread"] = df["spread"].fillna(df["spread"].median())
    df["ts"] = pd.to_datetime(df.index, unit="s", utc=True)
    out = out or CACHE / f"{ins}_1m.parquet"
    df.reset_index(drop=True)[["ts", "open", "high", "low", "close", "spread"]].to_parquet(out)
    print(f"  wrote {out} rows {len(df)}", flush=True)


def merge(ins, parts):
    """Join chunk files (from parallel Actions jobs) into CACHE/<ins>_1m.parquet."""
    df = pd.concat([pd.read_parquet(p) for p in sorted(parts)]).drop_duplicates("ts").sort_values("ts")
    CACHE.mkdir(parents=True, exist_ok=True)
    df.reset_index(drop=True).to_parquet(CACHE / f"{ins}_1m.parquet")
    print(f"  merged {ins}: {len(parts)} chunks, rows {len(df)}, {df['ts'].min()} .. {df['ts'].max()}", flush=True)


if __name__ == "__main__":
    # chunk mode: --chunk INS START END OUTFILE ; merge mode: --merge INS FILE...
    if sys.argv[1] == "--chunk":
        ins, s0, s1, out = sys.argv[2:6]
        wk = len(sys.argv) > 6 and sys.argv[6] == "weekdays"
        for _ in range(3):  # extra passes pick up days that failed (not cached)
            build(ins, workers=2 if wk else 3, start=s0, end=s1, out=Path(out), weekdays=wk)
    elif sys.argv[1] == "--weekdays":
        # sequential, weekdays only: for a single machine that Dukascopy rate-limits (429). --weekdays INS START END
        ins, s0, s1 = sys.argv[2:5]
        for _ in range(3):
            build(ins, workers=1, start=s0, end=s1, weekdays=True)
    elif sys.argv[1] == "--merge":
        merge(sys.argv[2], sys.argv[3:])
    else:
        for ins in sys.argv[1:]:
            build(ins)
