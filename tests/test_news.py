import json

import pandas as pd

from bridge.news import in_blackout, load_events


def _cal(tmp_path):
    p = tmp_path / "fomc.json"
    p.write_text(json.dumps({"meetings": [{"year": 2026, "month_start": "December", "month_end": "December",
                                           "day_start": 15, "day_end": 16, "sep": True}]}))
    return p


def test_fomc_decision_is_2pm_new_york_on_the_last_day(tmp_path):
    ev = load_events(_cal(tmp_path))
    assert ev == [pd.Timestamp("2026-12-16 14:00", tz="America/New_York").tz_convert("UTC")]


def test_blackout_window_is_5_minutes_before_to_1_after(tmp_path):
    ev = load_events(_cal(tmp_path))
    ny = lambda s: pd.Timestamp(f"2026-12-16 {s}", tz="America/New_York").tz_convert("UTC")  # noqa: E731
    assert in_blackout(ny("13:54"), ev) is None
    assert in_blackout(ny("13:55"), ev) is not None
    assert in_blackout(ny("14:01"), ev) is not None
    assert in_blackout(ny("14:02"), ev) is None


def test_engine_blackout_is_off_without_a_news_file():
    from tests.test_live import cfg
    from bridge.live import LiveEngine
    from bridge.journal import Journal
    from bridge.topstepx import DryRunBroker
    conf = cfg()
    empty = pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=empty), journal=Journal(None), risk_usd=1000.0)
    assert eng.news_blackout(pd.Timestamp("2026-12-16 19:00", tz="UTC")) is None


def test_engine_sees_the_blackout_with_a_news_file(tmp_path):
    from tests.test_live import cfg
    from bridge.live import LiveEngine
    from bridge.journal import Journal
    from bridge.topstepx import DryRunBroker
    conf = cfg(news_file=str(_cal(tmp_path)))
    empty = pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=empty), journal=Journal(None), risk_usd=1000.0)
    t = pd.Timestamp("2026-12-16 13:57", tz="America/New_York").tz_convert("UTC")
    assert eng.news_blackout(t) is not None
    assert eng.news_blackout(t + pd.Timedelta(minutes=10)) is None


def test_general_calendar_high_impact_usd_only_and_several_files(tmp_path):
    cal = tmp_path / "news.json"
    cal.write_text(json.dumps({"events": [
        {"time_utc": "2026-12-04T13:30:00+00:00", "title": "Non-Farm Employment Change", "country": "USD", "impact": "High"},
        {"time_utc": "2026-12-04T15:00:00+00:00", "title": "Factory Orders", "country": "USD", "impact": "Medium"},
        {"time_utc": "2026-12-04T09:00:00+00:00", "title": "German PMI", "country": "EUR", "impact": "High"}]}))
    ev = load_events(f"{_cal(tmp_path)},{cal}")
    assert pd.Timestamp("2026-12-04 13:30", tz="UTC") in ev
    assert pd.Timestamp("2026-12-04 15:00", tz="UTC") not in ev
    assert pd.Timestamp("2026-12-04 09:00", tz="UTC") not in ev
    assert len(ev) == 2


def test_finotive_window_two_minutes_each_side(tmp_path):
    cal = tmp_path / "news.json"
    cal.write_text(json.dumps({"events": [{"time_utc": "2026-12-04T13:30:00+00:00", "title": "NFP", "country": "USD",
                                           "impact": "High"}]}))
    ev = load_events(cal)
    t = lambda s: pd.Timestamp(f"2026-12-04 {s}", tz="UTC")  # noqa: E731
    assert in_blackout(t("13:27:59"), ev, 2, 2) is None
    assert in_blackout(t("13:28"), ev, 2, 2) is not None
    assert in_blackout(t("13:32"), ev, 2, 2) is not None
    assert in_blackout(t("13:32:01"), ev, 2, 2) is None
