"""HEDGE2 rule C on the Z side (bridge/poslink.py + LiveEngine): never opposite a CFD account, CFD side first."""

from __future__ import annotations

import json
from types import SimpleNamespace

import pandas as pd
import pytest

from bridge import live as L
from bridge.config import Config
from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.poslink import PosLink, PosLinkError
from bridge.topstepx import DryRunBroker

T0 = pd.Timestamp("2026-11-23 15:00", tz="UTC")          # 10:00 New York
FLAT = pd.Timestamp("2026-11-23 21:00", tz="UTC")
START = pd.Timestamp("2026-11-23 14:30", tz="UTC")


def _cfg(monkeypatch) -> Config:
    for k in ("BRIDGE_MARKET", "BRIDGE_CONTRACT_ID", "BRIDGE_POSLINK_DIR"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("TOPSTEPX_USERNAME", "u")
    monkeypatch.setenv("TOPSTEPX_API_KEY", "k")
    monkeypatch.setenv("TOPSTEPX_ACCOUNT_ID", "1")
    return Config.from_env()


def _engine(tmp_path, monkeypatch):
    cfg = _cfg(monkeypatch)
    link = PosLink(tmp_path / "lc", cfg.engine_id)
    eng = LiveEngine(cfg=cfg, broker=DryRunBroker(cfg), journal=Journal(tmp_path / "j.jsonl"), risk_usd=900,
                     poslink=link)
    return eng, PosLink(tmp_path / "lc", "cfd:fundingpips1")


def _row(direction):
    e = 20000.0
    return SimpleNamespace(direction=direction, entry_price=e, stop_price=e - 20 * direction,
                           target_price=e + 20 * direction, trading_date="2026-11-23")


def _events(tmp_path):
    return [json.loads(x)["event"] for x in (tmp_path / "j.jsonl").read_text().splitlines()]


def test_publish_and_read_round_trip(tmp_path):
    a, b = PosLink(tmp_path, "z:1"), PosLink(tmp_path, "cfd:fp1")
    b.publish(-1, "open", START, FLAT, T0)
    assert [r.engine for r in a.opposite(1, T0)] == ["cfd:fp1"]
    assert a.opposite(-1, T0) == []                              # same side never blocks
    assert b.read(T0) == []                                      # an engine never sees itself
    assert a.opposite(1, FLAT + pd.Timedelta(seconds=1)) == []  # expired at its flat time


def test_resting_does_not_block_and_flat_never_blocks(tmp_path):
    a, b = PosLink(tmp_path, "z:1"), PosLink(tmp_path, "cfd:fp1")
    b.publish(-1, "resting", START, FLAT, T0)
    assert a.opposite(1, T0) == []
    b.publish(0, "flat", START, FLAT, T0)
    assert a.opposite(1, T0) == []


def test_unreadable_file_raises(tmp_path):
    a = PosLink(tmp_path, "z:1")
    (tmp_path / "cfd_x.csv").write_text("garbage\n")
    with pytest.raises(PosLinkError):
        a.read(T0)


def test_z_entry_blocked_opposite_a_cfd_position(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    cfd.publish(-1, "open", START, FLAT, T0)
    d = eng.send(_row(1), "z-long", T0)
    assert d.status == "blocked" and eng.broker.sent == []
    assert _events(tmp_path)[-1] == "blocked_link"
    d2 = eng.send(_row(-1), "z-short", T0)                       # same side as the CFD: fine
    assert d2.ok and len(eng.broker.sent) == 1 and eng.link_dir == -1
    own = PosLink(tmp_path / "lc", "other").read(T0)
    assert any(r.engine == eng.cfg.engine_id and r.state == "resting" and r.direction == -1 for r in own)


def test_z_entry_blocked_when_folder_unreadable(tmp_path, monkeypatch):
    eng, _ = _engine(tmp_path, monkeypatch)
    (tmp_path / "lc" / "broken.csv").write_text("x,y\n")
    d = eng.send(_row(1), "z-long", T0)
    assert d.status == "blocked" and eng.broker.sent == []


def test_cfd_claim_cancels_resting_z_order(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    assert eng.send(_row(1), "z-long", T0).ok
    cfd.publish(-1, "claim", START, FLAT, T0 + pd.Timedelta(seconds=10))
    eng.link_sweep(T0 + pd.Timedelta(seconds=12))
    assert eng.broker.cancelled == [-1] and eng.outstanding == {}
    assert "cancelled_link" in _events(tmp_path)
    own = PosLink(tmp_path / "lc", "other").read(T0)
    assert [r.state for r in own if r.engine == eng.cfg.engine_id] == ["flat"]
    # not re-placed: the setup is handled
    assert "z-long" in eng.handled


def test_filled_z_publishes_open_and_is_kept_against_a_claim(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    assert eng.send(_row(1), "z-long", T0).ok
    eng.broker.filled.add(-1)
    eng.broker.position_size = 2
    cfd.publish(-1, "claim", START, FLAT, T0)
    eng.link_sweep(T0 + pd.Timedelta(seconds=5))
    assert eng.broker.closed_positions == 0 and eng.broker.cancelled == []
    rows = cfd.read(T0)
    assert [(r.state, r.direction) for r in rows] == [("open", 1)]   # the claimer sees Z open and backs off


def test_opposite_cfd_position_closes_z(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    assert eng.send(_row(1), "z-long", T0).ok
    eng.broker.filled.add(-1)
    eng.broker.position_size = 2
    cfd.publish(-1, "open", START, FLAT, T0)
    eng.link_sweep(T0 + pd.Timedelta(seconds=5))
    assert eng.broker.closed_positions == 1
    assert "flattened_link" in _events(tmp_path)


def test_minute_refresh_turns_resting_into_open(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    assert eng.send(_row(-1), "z-short", T0).ok
    eng.broker.filled.add(-1)
    eng.broker.position_size = 1
    eng.link_sweep(T0 + pd.Timedelta(minutes=1), refresh=True)
    assert [(r.state, r.direction) for r in cfd.read(T0)] == [("open", -1)]
    eng.link_sweep(T0 + pd.Timedelta(minutes=1, seconds=5))          # no opposite, no refresh: no broker call needed
    assert eng.broker.closed_positions == 0


def test_run_loop_sweeps_between_minutes(tmp_path, monkeypatch):
    eng, cfd = _engine(tmp_path, monkeypatch)
    assert eng.send(_row(1), "z-long", T0).ok
    clock = [T0 + pd.Timedelta(seconds=2)]
    calls = []

    def fake_tick(now):
        calls.append(("tick", now))
        if len([c for c in calls if c[0] == "tick"]) == 1:
            cfd.publish(-1, "claim", START, FLAT, now)
        else:
            eng.closed = True

    def sleep(s):
        clock[0] += pd.Timedelta(seconds=s)

    eng.tick = fake_tick
    orig = eng.link_sweep
    eng.link_sweep = lambda now, refresh=False: (calls.append(("sweep", now)), orig(now, refresh))
    L.run(eng, sleep=sleep, now=lambda: clock[0])
    assert any(c[0] == "sweep" for c in calls)
    assert eng.broker.cancelled == [-1]


def test_recover_restores_direction(tmp_path, monkeypatch):
    eng, _ = _engine(tmp_path, monkeypatch)
    eng.announce()
    assert eng.send(_row(-1), "z-short", T0).ok
    eng2 = LiveEngine(cfg=eng.cfg, broker=eng.broker, journal=eng.journal, risk_usd=900, poslink=eng.poslink)
    eng2.recover(pd.Timestamp.now(tz="UTC"))
    assert eng2.link_dir == -1
