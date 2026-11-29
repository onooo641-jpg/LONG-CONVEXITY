import numpy as np
import pandas as pd

import scripts.batch_nf47_20261129 as N


def frame(days, closes, lows=None, vol=1e7):
    d = pd.DataFrame({"coin": "x", "net": "base", "day": pd.to_datetime(days, utc=True), "c": closes})
    d["o"] = d["c"]
    d["h"] = d["c"]
    d["l"] = lows if lows is not None else d["c"]
    d["usdvol"] = vol
    return d


def test_389_needs_contiguous_previous_day_and_volume():
    days = list(pd.date_range("2026-01-01", periods=40)) + [pd.Timestamp("2026-02-15")]  # gap before the last bar
    closes = [1.0] * 41
    lows = [1.0] * 40 + [0.5]
    assert N.fills(frame(days, closes, lows), "389", (0.0, 0.0)).empty          # gap: no fill
    days2 = list(pd.date_range("2026-01-01", periods=41))
    f = N.fills(frame(days2, closes, lows), "389", (0.0, 0.0))
    assert len(f) == 1 and np.isclose(f["ret"].iloc[0], 1.0 / 0.85 - 1)
    assert N.fills(frame(days2, closes, lows, vol=10_000), "389", (0.0, 0.0)).empty  # below the $50K floor


def test_522_needs_next_day_exit():
    rng = np.random.default_rng(0)
    days = list(pd.date_range("2026-01-01", periods=40))
    closes = list(1 + 0.001 * rng.standard_normal(40))
    lows = closes[:-1] + [0.5]
    assert N.fills(frame(days, closes, lows), "522", (0.0, 0.0)).empty  # last bar has no next day
    days2 = days + [days[-1] + pd.Timedelta(days=1)]
    f = N.fills(frame(days2, closes + [1.0], lows + [1.0]), "522", (0.0, 0.0))
    assert len(f) == 1
