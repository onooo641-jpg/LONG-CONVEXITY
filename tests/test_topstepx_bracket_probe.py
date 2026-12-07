"""TopstepX practice-account bracket probe (the open stop-bracket-type question, AUDIT_RESPONSE_20261207)."""
import pandas as pd

from bridge.config import Config
from bridge.journal import Journal
from bridge.roundtrip import topstepx_bracket_probe
from bridge.topstepx import order_payload, Order


class FakeTS:
    """Fills the marketable buy at once; rests the stop bracket as `stop_type`. A limit-type stop below the market
    fills immediately, so the position disappears, as on a real exchange."""

    def __init__(self, cfg, name="PRAC-V2-1", stop_type=4):
        self.cfg, self.name, self.stop_type = cfg, name, stop_type
        self.orders, self.pos, self.cancelled, self.closed = [], [], [], 0

    def accounts(self):
        return [{"id": self.cfg.account_id, "name": self.name}]

    def retrieve_bars(self, start, end, limit=2000):
        return pd.DataFrame({"ts": [pd.Timestamp("2026-12-08 15:00", tz="UTC")], "open": [20000.0], "high": [20000.0],
                             "low": [20000.0], "close": [20000.0], "volume": [1]})

    def place(self, order):
        p = order_payload(order, self.cfg)
        fill = 20000.0
        st = fill - p["stopLossBracket"]["ticks"] * 0.25
        tg = fill + p["takeProfitBracket"]["ticks"] * 0.25
        if p["stopLossBracket"]["type"] == 1:          # sell limit below the market: fills now, OCO cancels the target
            return {"success": True, "orderId": 1}
        self.pos = [{"contractId": self.cfg.contract_id, "size": 1, "averagePrice": fill}]
        c = self.cfg.contract_id
        self.orders = [{"id": 2, "contractId": c, "type": p["stopLossBracket"]["type"], "side": 1, "stopPrice": st},
                       {"id": 3, "contractId": c, "type": 1, "side": 1, "limitPrice": tg}]
        return {"success": True, "orderId": 1}

    def open_orders(self):
        return list(self.orders)

    def open_positions(self):
        return list(self.pos)

    def close_position(self):
        self.closed += 1
        self.pos = []
        return {"success": True}

    def cancel(self, oid):
        self.cancelled.append(oid)
        self.orders = [o for o in self.orders if o["id"] != oid]
        return {"success": True}


def _cfg(monkeypatch):
    for k, v in {"BRIDGE_BROKER": "topstepx", "TOPSTEPX_USERNAME": "x", "TOPSTEPX_API_KEY": "x",
                 "TOPSTEPX_ACCOUNT_ID": "7", "BRIDGE_PRESET": "Topstep 50K"}.items():
        monkeypatch.setenv(k, v)
    return Config.from_env(live=False)


def _events(j):
    return [r["event"] for r in j.read()]


def test_real_stop_passes_and_flattens(monkeypatch, tmp_path):
    monkeypatch.setenv("TOPSTEPX_STOP_BRACKET_TYPE", "4")
    cfg = _cfg(monkeypatch)
    b, j = FakeTS(cfg), Journal(tmp_path / "j.jsonl")
    assert topstepx_bracket_probe(cfg, b, j, sleep=lambda s: None)
    assert "ts_bracket_probe_protected" in _events(j)
    assert b.closed == 1 and not b.orders and not b.pos


def test_limit_stop_is_reported_as_failure(monkeypatch, tmp_path):
    monkeypatch.delenv("TOPSTEPX_STOP_BRACKET_TYPE", raising=False)    # the bot's current payload (type 1)
    cfg = _cfg(monkeypatch)
    b, j = FakeTS(cfg), Journal(tmp_path / "j.jsonl")
    assert not topstepx_bracket_probe(cfg, b, j, sleep=lambda s: None)
    res = [r for r in j.read() if r["event"] == "ts_bracket_probe_result"][0]
    assert not res["ok"] and "position gone" in res["why"]


def test_refuses_non_practice_account(monkeypatch, tmp_path):
    cfg = _cfg(monkeypatch)
    b, j = FakeTS(cfg, name="50KTC-V2-123"), Journal(tmp_path / "j.jsonl")
    assert not topstepx_bracket_probe(cfg, b, j, sleep=lambda s: None)
    assert "ts_bracket_probe_refused" in _events(j) and not b.pos and not b.orders


def test_default_payload_unchanged(monkeypatch):
    monkeypatch.delenv("TOPSTEPX_STOP_BRACKET_TYPE", raising=False)
    cfg = _cfg(monkeypatch)
    p = order_payload(Order(side="buy", size=1, entry=100.0, stop=80.0, target=120.0, tag="t"), cfg)
    assert p["stopLossBracket"]["type"] == 1 and p["takeProfitBracket"]["type"] == 1


def test_front_mnq_rolls_eight_days_before_expiry():
    import datetime as dt
    from bridge.config import front_mnq
    assert front_mnq(dt.date(2026, 12, 7)) == "CON.F.US.MNQ.Z26"    # Dec 2026 expires Fri 18 Dec; roll Thu 10 Dec
    assert front_mnq(dt.date(2026, 12, 9)) == "CON.F.US.MNQ.Z26"
    assert front_mnq(dt.date(2026, 12, 10)) == "CON.F.US.MNQ.H27"
    assert front_mnq(dt.date(2027, 1, 15)) == "CON.F.US.MNQ.H27"
    assert front_mnq(dt.date(2027, 3, 11)) == "CON.F.US.MNQ.M27"    # Mar 2027 expires Fri 19 Mar; roll Thu 11 Mar
