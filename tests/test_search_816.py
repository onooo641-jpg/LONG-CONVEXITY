"""#816 executable fill rule on a tiny synthetic listing."""
import numpy as np
import pandas as pd

from scripts.search_816_20261201 import fills, peak_capital


def _coin(rows):
    ts = (pd.Timestamp("2024-01-01", tz="UTC") + pd.to_timedelta(np.arange(len(rows)), unit="h")).tz_convert(None).to_numpy()
    return [("NEW", ts, np.array(rows, float))]


def test_bid_fills_only_through_and_exits_same_hour():
    # o, h, l, c, v_usd: hour 1 trades down to 90 (bid 92 = 100 x 0.92 fills), closes 95; hour 2 dips only to 92.0 (not through)
    coins = _coin([[100, 101, 99, 100, 1e6], [99, 100, 90, 95, 1e6], [95, 96, 87.4 + 0.1, 95, 1e6]])
    f = fills(coins, 0.08, 0, 72)
    assert len(f) == 1
    assert abs(f["ret"].iloc[0] - (95 / 92 - 1 - 0.0007)) < 1e-12


def test_gap_open_fills_at_open_and_no_overlap():
    coins = _coin([[100, 101, 99, 100, 1e6], [85, 90, 84, 88, 1e6], [88, 89, 70, 80, 1e6], [80, 82, 79, 81, 1e6]])
    f = fills(coins, 0.08, 1, 72)
    assert abs(f["ret"].iloc[0] - (80 / 85 - 1 - 0.0007)) < 1e-12      # filled at the gap open 85, exit next hour close 80
    assert len(f) == 1                                                   # hour 2 is busy (position open until its close)


def test_window_limits_hours():
    rows = [[100, 101, 99, 100, 1e6]] + [[100, 100, 50, 60, 1e6]] * 30
    assert len(fills(_coin(rows), 0.08, 0, 24)) == 23


def test_peak_capital():
    t = pd.Timestamp("2024-01-01", tz="UTC")
    f = pd.DataFrame({"ts": [t, t, t + pd.Timedelta(hours=5)], "exit": [t, t + pd.Timedelta(hours=1), t + pd.Timedelta(hours=5)],
                      "size": [100.0, 200.0, 50.0]})
    assert peak_capital(f) == 300.0
