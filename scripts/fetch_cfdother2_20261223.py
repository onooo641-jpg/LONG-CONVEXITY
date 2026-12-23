"""CFDOTHER2 data: BTC/ETH 5-minute spot bars (Binance's public archive on Amazon S3) and gold 1-minute bars (Dukascopy).

    uv run python -u -m scripts.fetch_cfdother2_20261223 bn|xau      -> data/cache/<...>.parquet (not committed)
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime as dt
import io
import lzma
import struct
import sys
import time
import urllib.error
import urllib.request
import zipfile

import numpy as np
import pandas as pd

S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/spot"


def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(5 * (i + 1) if e.code == 429 else 1 + i)
        except Exception:  # noqa: BLE001
            time.sleep(1 + i)
    raise RuntimeError(url)


def bn_month(a):
    s, ym = a
    b = get(f"{S3}/monthly/klines/{s}/5m/{s}-5m-{ym}.zip")
    if b is None:
        return None
    z = zipfile.ZipFile(io.BytesIO(b))
    d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4])
    d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    t = d[0].to_numpy()
    t = np.where(t > 1e14, t // 1000, t)          # microseconds since 2025
    return pd.DataFrame({"ts": pd.to_datetime(t.astype("int64"), unit="ms", utc=True), "open": d[1], "high": d[2], "low": d[3], "close": d[4]})


def bn():
    ms = [str(p) for p in pd.period_range("2017-08", "2026-11", freq="M")]
    for s in (sys.argv[2:] or ("BTCUSDT", "ETHUSDT")):
        with cf.ThreadPoolExecutor(8) as p:
            r = [x for x in p.map(bn_month, [(s, m) for m in ms]) if x is not None]
        d = pd.concat(r).drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
        d.to_parquet(f"data/cache/{s}_5m.parquet", index=False)
        print(s, len(d), len(r), "months", d.ts.iloc[0], d.ts.iloc[-1], flush=True)


def xau():
    out, day, end = [], dt.date(2015, 12, 1), dt.date(2026, 10, 29)
    days = [day + dt.timedelta(i) for i in range((end - day).days) if (day + dt.timedelta(i)).weekday() != 5]

    def one(d):
        b = get(f"https://datafeed.dukascopy.com/datafeed/XAUUSD/{d.year}/{d.month - 1:02d}/{d.day:02d}/BID_candles_min_1.bi5", 12)
        time.sleep(.15)
        if not b:
            return None
        raw = lzma.decompress(b)
        a = np.array([struct.unpack(">5if", raw[i:i + 24]) for i in range(0, len(raw), 24)])
        a = a[a[:, 5] > 0]
        if not len(a):
            return None
        t = pd.Timestamp(d, tz="UTC") + pd.to_timedelta(a[:, 0], unit="s")
        return pd.DataFrame({"ts": t, "open": a[:, 1] / 1e3, "close": a[:, 2] / 1e3, "low": a[:, 3] / 1e3, "high": a[:, 4] / 1e3})

    with cf.ThreadPoolExecutor(2) as p:
        for i, r in enumerate(p.map(one, days)):
            if r is not None:
                out.append(r)
            if i % 200 == 0:
                print(i, len(days), flush=True)
    d = pd.concat(out).sort_values("ts").reset_index(drop=True)
    d.to_parquet("data/cache/XAUUSD_1m.parquet", index=False)
    print("XAU", len(d), d.ts.iloc[0], d.ts.iloc[-1])


if __name__ == "__main__":
    {"bn": bn, "xau": xau}[sys.argv[1]]()
