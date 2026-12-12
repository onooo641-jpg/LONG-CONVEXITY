"""Holiday early closes: the bot cancels and flattens at 12:55 ET instead of 15:30 / 16:00 (bridge/cme_calendar.py)."""
from __future__ import annotations

import pandas as pd

from bridge.cme_calendar import EARLY_CLOSE_ET, LAST_COVERED, day_deadlines
from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.topstepx import DryRunBroker
from tests.test_live import cfg, frame


def test_normal_day_keeps_the_configured_minutes():
    assert day_deadlines(pd.Timestamp("2026-12-23 15:00", tz="UTC"), 930, 960) == (930, 960)


def test_christmas_eve_pulls_both_to_1255():
    assert day_deadlines(pd.Timestamp("2026-12-24 15:00", tz="UTC"), 930, 960) == (775, 775)


def test_an_overnight_session_is_not_moved():
    # #828 ASIA: entries to 22:30, flat 01:30 ET
    assert day_deadlines(pd.Timestamp("2026-12-24 15:00", tz="UTC"), 22 * 60 + 30, 90) == (22 * 60 + 30, 90)


def test_the_table_still_covers_the_next_year():
    assert pd.Timestamp(LAST_COVERED) >= pd.Timestamp.now() + pd.Timedelta(days=365), "extend EARLY_CLOSE_ET"
    assert all(700 <= v < 960 for v in EARLY_CLOSE_ET.values())


def test_the_engine_flattens_before_an_early_close(tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg()
    now = pd.Timestamp("2026-12-24 12:55", tz="America/New_York").tz_convert("UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    broker.position_size = 2
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)
    eng.tick(now)
    assert broker.closed_positions == 1, "a position must not be held through the 13:00 halt"
    ev = [r["event"] for r in journal.read()]
    assert "early_close_day" in ev and "entry_deadline" in ev


def test_the_engine_does_nothing_early_on_a_normal_day(tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg()
    now = pd.Timestamp("2026-12-23 12:55", tz="America/New_York").tz_convert("UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    broker.position_size = 2
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)
    eng.tick(now)
    assert broker.closed_positions == 0
    assert "early_close_day" not in [r["event"] for r in journal.read()]
