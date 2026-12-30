"""Free cost quote (nothing is bought or downloaded) for SECONDMARKET: crude oil futures, 1-minute bars, only 09:00-14:30 New York.
DATABENTO_API_KEY=... uv run python scripts/databento_quote_secondmarket_20261230.py   (the key is read from the environment only)"""
import os

import databento as db
import pandas as pd

client = db.Historical(os.environ["DATABENTO_API_KEY"])


def cost(sym, a, b):
    return client.metadata.get_cost(dataset="GLBX.MDP3", symbols=[sym], stype_in="continuous", schema="ohlcv-1m", start=a, end=b)


for sym, lo, hi, tz in (("CL.v.0", "09:00", "14:30", "America/New_York"), ("6E.v.0", "08:00", "16:30", "Europe/London")):
    for first, last in (("2016-01-01", "2026-12-29"), ("2010-07-01", "2015-12-31")):
        try:
            days = pd.bdate_range(first, last)
            pick = days[10::21]                                             # one day a month
            c = [cost(sym, pd.Timestamp(f"{d:%Y-%m-%d} {lo}", tz=tz).tz_convert("UTC").isoformat(), pd.Timestamp(f"{d:%Y-%m-%d} {hi}", tz=tz).tz_convert("UTC").isoformat()) for d in pick]
            print(f"{sym} {first[:4]}-{last[:4]}: whole day ${cost(sym, first, last):.2f} | only {lo}-{hi} {tz}: about ${sum(c) / len(c) * len(days):.2f} ({len(pick)} days asked, {len(days)} days)", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"{sym} {first[:4]}: error {str(e)[:200]}", flush=True)
