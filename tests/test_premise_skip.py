"""The live bot skips a limit entry the market is already through, as the research book does
(engine.skip_marketable_entries; bridge/live.py premise_price)."""
from __future__ import annotations

from types import SimpleNamespace

import pandas as pd

from bridge.journal import Journal
from bridge.live import LiveEngine, premise_price
from bridge.topstepx import DryRunBroker
from tests.test_live import cfg

T0 = pd.Timestamp("2026-09-01 14:00", tz="UTC")


def bars(opens, closes):
    ts = pd.date_range(end=T0, periods=len(opens), freq="1min", tz="UTC")
    return pd.DataFrame({"ts": ts, "open": opens, "high": 1e9, "low": 0.0, "close": closes, "volume": 1.0})


def test_uses_the_open_of_the_first_bar_at_valid_from():
    b = bars([100.0, 101.0, 102.0], [100.5, 101.5, 102.5])
    assert premise_price(b, T0 - pd.Timedelta(minutes=1)) == (101.0, "open")


def test_falls_back_to_the_last_close_before_valid_from():
    b = bars([100.0, 101.0], [100.5, 101.5])
    assert premise_price(b, T0 + pd.Timedelta(minutes=1)) == (101.5, "close")


def test_unknown_without_bars():
    assert premise_price(None, T0) is None
    assert premise_price(bars([100.0], [100.0]).iloc[0:0], T0) is None


def _row(direction, entry, stop, target, valid_from):
    return SimpleNamespace(direction=direction, entry_price=entry, stop_price=stop, target_price=target,
                           trading_date="2026-09-01", valid_from=valid_from)


def _engine(tmp_path, b):
    conf = cfg()
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=Journal(tmp_path / "j.jsonl"), risk_usd=1000.0)
    eng._bars = b
    return eng


def test_a_buy_below_the_market_open_is_still_sent(tmp_path):
    eng = _engine(tmp_path, bars([20000.0, 20010.0], [20005.0, 20012.0]))
    d = eng.send(_row(1, 20000.0, 19980.0, 20020.0, T0), "k1", T0)
    assert d.status != "skipped", d


def test_a_buy_with_the_market_already_below_the_entry_is_skipped(tmp_path):
    eng = _engine(tmp_path, bars([20000.0, 19990.0], [20005.0, 19992.0]))
    d = eng.send(_row(1, 20000.0, 19980.0, 20020.0, T0), "k2", T0)
    assert d.status == "skipped" and "through the entry" in d.detail
    assert "k2" in eng.handled, "a skipped setup must not be retried next minute"
    rows = [r for r in eng.journal.read() if r["event"] == "skipped"]
    assert rows and rows[0]["why"].startswith("premise_failed")


def test_a_sell_with_the_market_already_above_the_entry_is_skipped(tmp_path):
    eng = _engine(tmp_path, bars([20000.0, 20010.0], [20005.0, 20012.0]))
    d = eng.send(_row(-1, 20000.0, 20020.0, 19980.0, T0), "k3", T0)
    assert d.status == "skipped"


def test_open_exactly_at_the_entry_is_not_through(tmp_path):
    eng = _engine(tmp_path, bars([20000.0, 20000.0], [20000.0, 20000.0]))
    d = eng.send(_row(1, 20000.0, 19980.0, 20020.0, T0), "k4", T0)
    assert d.status != "skipped"
