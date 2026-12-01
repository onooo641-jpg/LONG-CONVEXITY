"""#817 trade rule: entry delay, minimum room, capital cap."""
import pandas as pd

from scripts.search_817_20261201 import trades


def _ok():
    cl = pd.DataFrame({"day": pd.to_datetime(["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"]),
                       "c": [10.0, 10.2, 10.4, 10.5, 10.6]})
    return pd.DataFrame([{"file_date": pd.Timestamp("2020-01-01"), "hi": 11.0, "final": 11.0,
                          "final_day": pd.Timestamp("2020-02-01"), "closes": cl}])


def test_delay_room_cap():
    t = trades(_ok(), 1, 0.0, None)
    assert len(t) == 1 and abs(t["pl"].iloc[0] - (99 * (11.0 - 10.0) - 52)) < 1e-9
    assert trades(_ok(), 5, 0.05, None).empty                 # room (11-10.6)/10.6 = 3.8% < 5%
    assert len(trades(_ok(), 3, 0.05, None)) == 1             # room (11-10.4)/10.4 = 5.8%
    assert trades(_ok(), 1, 0.0, 900.0).empty                 # 99 x 10 = $990 > $900 cap
