"""FILLBAR: the fill bar's high may have printed before a resting buy limit filled."""
import pandas as pd

from backtest.engine import BacktestConfig, simulate


def _bars(rows):
    ts = pd.date_range("2024-03-05 14:40", periods=len(rows), freq="1min", tz="UTC")
    return pd.DataFrame({"ts": ts, "open": [r[0] for r in rows], "high": [r[1] for r in rows],
                         "low": [r[2] for r in rows], "close": [r[3] for r in rows], "volume": 100})


def _order(bars):
    return pd.DataFrame([{"trading_date": bars.ts.iloc[0].date(), "signal_ts": bars.ts.iloc[0], "valid_from": bars.ts.iloc[1],
                          "expires_at": bars.ts.iloc[-1], "time_exit_ts": bars.ts.iloc[-1], "direction": 1,
                          "entry_price": 100.0, "stop_price": 90.0, "target_price": 105.0, "risk_points": 10.0,
                          "strategy": "t", "setup_note": ""}])


def test_fill_bar_target_needs_certain_fill():
    # bar 1 opens ABOVE the buy limit (102), spikes to 106, dips to 100: OHLC cannot say the 106 came after the fill.
    bars = _bars([(103, 103.5, 102.5, 103), (102, 106, 99.5, 101), (101, 102, 100.5, 101.5), (101.5, 101.75, 101, 101.25)])
    old = simulate(_order(bars), bars, BacktestConfig())
    new = simulate(_order(bars), bars, BacktestConfig(fill_bar_target="certain_only"))
    assert old["exit_reason"].iloc[0].startswith("target")
    assert not new["exit_reason"].iloc[0].startswith("target")


def test_fill_at_open_keeps_fill_bar_target():
    # bar 1 opens AT/below the limit: filled at the open, so its high came after the fill.
    bars = _bars([(103, 103.5, 102.5, 103), (99.75, 106, 99.5, 101), (101, 102, 100.5, 101.5), (101.5, 101.75, 101, 101.25)])
    new = simulate(_order(bars), bars, BacktestConfig(fill_bar_target="certain_only", skip_marketable_entries=False))
    assert new["exit_reason"].iloc[0].startswith("target")
