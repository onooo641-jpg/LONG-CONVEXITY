"""#828: the live engine running each session ORB sends exactly the generator's order, Asia across midnight included."""
from __future__ import annotations

import dataclasses

import pandas as pd
import pytest

from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.signals import SESSION_ORB, SESSION_ORB_RANGE, session_minutes
from bridge.topstepx import DryRunBroker
from ict import data as D
from strategies.session_orb import SessionORBConfig, generate_orders
from tests.test_live import cfg, needs_data

NY = "America/New_York"
DAYS = ["2023-03-08", "2024-06-12", "2025-10-15"]
START = {"ASIA": ("-1 day", "19:55"), "LONDON": ("0 days", "02:55"), "NY": ("0 days", "09:25")}


_ES = None


def window(day, market="NQ"):
    global _ES
    edge = pd.Timestamp(day, tz="UTC")
    if market == "ES":
        if _ES is None:
            _ES = D.load_raw("ES_v_0_1m_*.parquet")
        f = _ES[(_ES.ts >= edge - pd.Timedelta(days=2)) & (_ES.ts < edge + pd.Timedelta(days=1))]
        return f.reset_index(drop=True)
    f = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet",
                        filters=[("ts", ">=", edge - pd.Timedelta(days=2)), ("ts", "<", edge + pd.Timedelta(days=1))])
    return f.reset_index(drop=True)


@needs_data
@pytest.mark.parametrize("day", DAYS)
@pytest.mark.parametrize("name", list(SESSION_ORB))
def test_engine_matches_generator(name, day, tmp_path):
    sess, length = SESSION_ORB[name]
    cutoff, flat = session_minutes(name)
    es = "_ES_" in name
    conf = dataclasses.replace(cfg(), strategy=name, cutoff_minute=cutoff, flat_minute=flat,
                               **({"point_value": 5.0, "market": "ES"} if es else {}))
    f = window(day, "ES" if es else "NQ")
    j = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=f[["ts", "open", "high", "low", "close", "volume"]]),
                     journal=j, risk_usd=900.0)
    off, hhmm = START[sess]
    t0 = pd.Timestamp(f"{day} {hhmm}", tz=NY) + pd.Timedelta(off)
    for m in pd.date_range(t0, t0 + pd.Timedelta(hours=3), freq="1min"):
        eng.tick(m.tz_convert("UTC"))
        if eng.closed:
            break
    sent = [(r["key"].split("|")[0], r["entry"], r["stop"], r["target"]) for r in j.read() if r["event"] == "placed"]
    t = D.add_time_columns(f)
    lo, hi = SESSION_ORB_RANGE.get(name, (20.0, 150.0))
    o = generate_orders(t[t["trading_date"] == pd.Timestamp(day).date()],
                        SessionORBConfig(session=sess, range_minutes=length, target_r=1.25, min_range=lo, max_range=hi))
    want = [(pd.Timestamp(r.valid_from).isoformat(), float(r.entry_price), float(r.stop_price), float(r.target_price))
            for r in o.itertuples()]
    assert sent == want


def test_asia_deadlines_sort_after_the_evening():
    from bridge.live import since_roll
    cutoff, flat = session_minutes("session_orb_ASIA_30")
    assert since_roll(20 * 60) < since_roll(cutoff) < since_roll(flat)
    assert since_roll(9 * 60 + 30) < since_roll(15 * 60 + 30) < since_roll(16 * 60)


def test_topstep_3k_challenge_preset_runs_an_own_stream_capped_at_10_micros(monkeypatch):
    """#853: own streams on a Topstep $3K Challenge drop. The preset loads with a session engine and caps size at 10."""
    from bridge.config import Config
    from bridge.guards import clamp_size
    for k, v in {"TOPSTEPX_USERNAME": "u", "TOPSTEPX_API_KEY": "k", "TOPSTEPX_ACCOUNT_ID": "1",
                 "BRIDGE_PRESET": "Topstep $3K Challenge", "BRIDGE_STRATEGY": "session_orb_NY_15", "BRIDGE_USE_GUARD": "0"}.items():
        monkeypatch.setenv(k, v)
    cfg = Config.from_env()
    assert cfg.max_contracts == 10 and cfg.max_loss_limit == 1000.0 and cfg.floor_mode == "static"
    assert cfg.strategy == "session_orb_NY_15"
    assert clamp_size(13, cfg) == 10
