"""Convert an mt5/ExportM1.mq5 CSV (broker server time, BID bars, spread in points) to the US100 check's parquet format.

    CSV=US100_m1.csv OUT=data/cache/duka1m/US100_mt5_1m.parquet [WINTER_MIN=120] [US_DST=1] \
        uv run python -m scripts.mt5_m1_to_parquet
    then: US100_PATH=data/cache/duka1m/US100_mt5_1m.parquet VMODE=v4 uv run python -m scripts.cfdverify_us100_20261217

Server clock -> UTC: most CFD brokers run GMT+2 in the US winter and GMT+3 in the US summer (``US_DST=1``). The winter
offset defaults to the one the export recorded when the export ran in US winter (Nov-Mar); otherwise give WINTER_MIN.
Raw broker data stays under data/cache (ignored by git) and is never committed.
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd


def us_dst(utc: pd.Series) -> np.ndarray:
    y = utc.dt.year
    out = np.zeros(len(utc), bool)
    for yr in y.unique():
        m = pd.Timestamp(f"{yr}-03-01", tz="UTC")
        s = m + pd.Timedelta(days=(6 - m.dayofweek) % 7 + 7, hours=7)          # 2nd Sunday of March, 02:00 EST
        n = pd.Timestamp(f"{yr}-11-01", tz="UTC")
        e = n + pd.Timedelta(days=(6 - n.dayofweek) % 7, hours=6)              # 1st Sunday of November, 02:00 EDT
        sel = (y == yr).to_numpy()
        out[sel] = ((utc[sel] >= s) & (utc[sel] < e)).to_numpy()
    return out


def main() -> int:
    src, out = os.environ["CSV"], os.environ.get("OUT", "data/cache/duka1m/US100_mt5_1m.parquet")
    d = pd.read_csv(src)
    srv = pd.to_datetime(d["server_time"], format="%Y.%m.%d %H:%M").dt.tz_localize("UTC")
    recorded = int(d["server_gmt_offset_min_now"].iloc[0])
    winter = int(os.environ.get("WINTER_MIN", recorded))
    shift = os.environ.get("US_DST", "1") not in ("0", "false")
    utc = srv - pd.Timedelta(minutes=winter)
    if shift:
        utc = utc - pd.to_timedelta(us_dst(utc).astype(int) * 60, unit="min")
    b = pd.DataFrame({"ts": utc, "open": d.open, "high": d.high, "low": d.low, "close": d.close,
                      "spread": d.spread_pts * d.point})
    b = b.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    b.to_parquet(out)
    print(f"{src}: {len(b):,} bars {b.ts.min()} .. {b.ts.max()}, winter offset {winter} min, US DST shift {shift}, "
          f"median spread {b.spread.median():.2f} -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
