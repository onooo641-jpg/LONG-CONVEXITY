import numpy as np
import pandas as pd

import scripts.batch_nf48_20261129 as N


def frame(days, closes, lows=None, value=1e7, opens=None):
    d = pd.DataFrame({"coin": "1234.KL", "day": pd.to_datetime(days), "c": closes})
    d["o"] = opens if opens is not None else d["c"]
    d["h"] = d["c"]
    d["l"] = lows if lows is not None else d["c"]
    d["value_myr"] = value
    d["usdvol"] = value / N.FX
    return d


def test_tick_rounding():
    assert np.allclose(N.floor_tick(np.array([0.857, 1.237, 12.345, 150.07])), [0.855, 1.23, 12.34, 150.0])


def test_389_fill_and_filters():
    days = pd.bdate_range("2026-01-01", periods=45)
    closes = [1.0] * 45
    lows = [1.0] * 44 + [0.80]
    f = N.fills(frame(days, closes, lows), "389", 0.02, 0.0)
    assert len(f) == 1 and np.isclose(f["ret"].iloc[0], 1.0 / 0.85 - 1)
    assert N.fills(frame(days, closes, lows, value=50_000), "389", 0.02, 0.0).empty          # below RM100K
    assert N.fills(frame(days, [0.1] * 45, [0.1] * 44 + [0.05]), "389", 0.02, 0.0).empty      # below RM0.20
    ev = {("1234.KL", days[-1])}
    assert N.fills(frame(days, closes, lows), "389", 0.02, 0.0, ev).empty                     # corporate-action day
    days_gap = list(days[:-1]) + [days[-2] + pd.Timedelta(days=9)]
    assert N.fills(frame(days_gap, closes, lows), "389", 0.02, 0.0).empty                     # stale previous close


def test_gap_open_fills_at_open():
    days = pd.bdate_range("2026-01-01", periods=45)
    closes = [1.0] * 45
    f = N.fills(frame(days, closes, [1.0] * 44 + [0.70], opens=[1.0] * 44 + [0.75]), "389", 0.02, 0.0)
    assert len(f) == 1 and bool(f["gap_open"].iloc[0]) and np.isclose(f["ret"].iloc[0], 1.0 / 0.75 - 1)
