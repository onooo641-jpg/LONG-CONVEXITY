import pandas as pd

from ict import data as D
from strategies.session_orb import SessionORBConfig, generate_orders

NY = "America/New_York"


def bars(day: str, start: str, prices: list[tuple[float, float, float, float]]) -> pd.DataFrame:
    ts = pd.date_range(pd.Timestamp(f"{day} {start}", tz=NY), periods=len(prices), freq="1min").tz_convert("UTC")
    f = pd.DataFrame({"ts": ts, "open": [p[0] for p in prices], "high": [p[1] for p in prices],
                      "low": [p[2] for p in prices], "close": [p[3] for p in prices], "volume": 1})
    return D.add_time_columns(f)


def ny_day(range_hi=100.0, range_lo=70.0, break_close=101.0, extra=None):
    p = [(85, range_hi, range_lo, 85)] + [(85, 90, 80, 85)] * 29          # 09:30-09:59 range
    p += [(85, 90, 80, 85)] * 5 + [(99, 102, 98, break_close)]            # break at 10:05
    p += extra or [(101, 103, 99, 101)] * 30
    return bars("2024-03-05", "09:30", p)


def test_long_break_places_a_retest_limit_with_opposite_stop_and_1_25r_target():
    o = generate_orders(ny_day(), SessionORBConfig(session="NY", range_minutes=30, target_r=1.25))
    assert len(o) == 1
    r = o.iloc[0]
    assert r.direction == 1 and r.entry_price == 100.0 and r.stop_price == 70.0
    assert r.target_price == 100.0 + 1.25 * 30.0
    assert r.valid_from == pd.Timestamp("2024-03-05 10:06", tz=NY).tz_convert("UTC")
    assert r.time_exit_ts == pd.Timestamp("2024-03-05 15:55", tz=NY).tz_convert("UTC")


def test_signal_waits_for_the_close_not_the_wick():
    # the 10:05 bar wicks above 100 but closes inside: no order
    o = generate_orders(ny_day(break_close=99.0, extra=[(85, 90, 80, 85)] * 30), SessionORBConfig(session="NY"))
    assert o.empty


def test_narrow_range_is_skipped_by_the_commission_rule():
    o = generate_orders(ny_day(range_hi=90.0, range_lo=80.0), SessionORBConfig(session="NY"))   # 10 pt < 20
    assert o.empty


def test_asia_session_belongs_to_the_next_trading_date():
    p = [(85, 100, 70, 85)] + [(85, 90, 80, 85)] * 29 + [(99, 102, 98, 101)] + [(101, 103, 99, 101)] * 10
    f = bars("2024-03-04", "20:00", p)           # Monday evening -> trading date Tuesday 2024-03-05
    o = generate_orders(f, SessionORBConfig(session="ASIA"))
    assert len(o) == 1 and str(o.iloc[0].trading_date) == "2024-03-05"
    assert o.iloc[0].time_exit_ts == pd.Timestamp("2024-03-05 01:30", tz=NY).tz_convert("UTC")


def test_orders_use_only_bars_up_to_the_signal():
    full = ny_day()
    cut = full[full["ts"] < pd.Timestamp("2024-03-05 10:06", tz=NY).tz_convert("UTC")]
    a, b = generate_orders(full, SessionORBConfig()), generate_orders(cut, SessionORBConfig())
    assert a[["valid_from", "entry_price", "stop_price", "target_price"]].equals(b[["valid_from", "entry_price", "stop_price", "target_price"]])
