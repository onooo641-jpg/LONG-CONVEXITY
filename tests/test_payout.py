"""Payout alert (bridge/payout.py, PAYDELAY): LucidFlex funded rules, payout detection, bot wiring."""
from __future__ import annotations

import pandas as pd

from bridge import payout as PO
from bridge.config import Config
from bridge.journal import Journal
from bridge.live import LiveEngine


def _days(st, closes, start=0.0):
    """Run sessions: each close follows an open at the previous close."""
    prev = start
    for i, c in enumerate(closes):
        d = f"2027-01-{i + 1:02d}"
        PO.on_open(st, prev, d)
        PO.on_close(st, c, d)
        prev = c
    return prev


def test_not_locked_before_plus_2100():
    st = PO.PayoutState()
    _days(st, [300, 600, 900, 1200, 1500, 1800])           # 6 winning days, best close $1,800
    amount, why = PO.allowed(st)
    assert amount == 0 and "not locked" in why


def test_allowed_after_lock_and_five_winning_days():
    st = PO.PayoutState()
    _days(st, [500, 1000, 1500, 2000, 2200])                # 5 days >= $150, peak $2,200
    assert PO.allowed(st) == (1100.0, "")                   # 50% of $2,200


def test_small_days_do_not_count_and_cap_applies():
    st = PO.PayoutState()
    _days(st, [100, 2600, 2800, 2850, 3050, 4100, 5000])   # +$100 and +$50 days do not count
    assert st.winning_days == 5
    assert PO.allowed(st) == (2000.0, "")                   # 50% of $5,000 capped at $2,000


def test_payout_detected_between_sessions_resets_the_count():
    st = PO.PayoutState()
    last = _days(st, [500, 1000, 1500, 2000, 2200])
    taken = PO.on_open(st, last - 1100, "2027-01-06")
    assert taken == 1100 and st.payouts == 1 and st.winning_days == 0
    PO.on_close(st, 1200, "2027-01-06")
    amount, why = PO.allowed(st)
    assert amount == 0 and "winning days" in why


def test_restart_after_a_loss_is_not_a_payout():
    st = PO.PayoutState()
    _days(st, [500, 1000])
    PO.on_open(st, 1000, "2027-01-03")
    assert PO.on_open(st, 600, "2027-01-03") is None        # same-day restart after a $400 loss
    assert st.payouts == 0 and st.open_profit == 1000


def test_needs_profit_since_last_payout():
    st = PO.PayoutState(last_close=2500, last_date="2027-01-10", peak=4000, after_payout=2500, winning_days=5, payouts=1)
    amount, why = PO.allowed(st)
    assert amount == 0 and "since the last payout" in why


def _cfg(**over):
    base = dict(
        username="u", api_key="k", base_url="http://example.invalid", account_id=1,
        contract_id="CON.F.US.MNQ.Z26", tick_size=0.25, point_value=2.0,
        webhook_secret="", live=False, live_data=False, cutoff_minute=15 * 60 + 30, flat_minute=16 * 60,
        max_bar_age_s=150.0, preset="LucidFlex 50K", account_start=50000.0,
        profit_target=3000.0, max_loss_limit=2000.0, daily_loss_limit=1200.0,
        max_contracts=40, safety_mult=1.5, use_guard=False, scaling_plan=True, consistency=0.4,
        broker="crosstrade", account_name="LFE0001", payout_alert="lucidflex",
    )
    base.update(over)
    return Config(**base)


class _Acct:
    def __init__(self):
        self.balance = 50000.0

    def account(self):
        return {"item": {"netLiquidation": self.balance}}


def test_bot_alerts_when_payout_allowed(tmp_path):
    j = Journal(tmp_path / "journal.jsonl")
    b = _Acct()
    eng = LiveEngine(cfg=_cfg(), broker=b, journal=j, risk_usd=1300.0)
    for i, profit in enumerate([500, 1000, 1500, 2000, 2200]):
        day = pd.Timestamp(f"2027-01-{i + 4:02d} 15:00", tz="America/New_York").tz_convert("UTC")
        eng.payout_open(day)
        b.balance = 50000.0 + profit
        eng.payout_close(day + pd.Timedelta(hours=1))
    rows = [r for r in j.read() if r["event"].startswith("payout")]
    assert [r["event"] for r in rows] == ["payout_not_yet"] * 4 + ["payout_allowed"]
    assert rows[-1]["request_usd"] == 1100.0
    assert (tmp_path / "payout_LFE0001.json").exists()


def test_bot_payout_check_is_off_by_default_and_never_raises(tmp_path):
    j = Journal(tmp_path / "journal.jsonl")
    eng = LiveEngine(cfg=_cfg(payout_alert=None), broker=object(), journal=j, risk_usd=1300.0)
    now = pd.Timestamp("2027-01-04 20:00", tz="UTC")
    eng.payout_open(now)
    eng.payout_close(now)
    assert j.read() == []
    eng2 = LiveEngine(cfg=_cfg(), broker=object(), journal=j, risk_usd=1300.0)   # no account(): must not raise
    eng2.payout_close(now)
    assert [r["event"] for r in j.read()] == ["payout_check_failed"]


def test_bot_reads_account_profit_for_the_scaling_ladder(tmp_path):
    from bridge.guards import scaling_cap
    j = Journal(tmp_path / "journal.jsonl")
    b = _Acct()
    b.balance = 51450.0                                     # +$1,450: Lucid's ladder allows 30 micros
    eng = LiveEngine(cfg=_cfg(account_profit=0.0), broker=b, journal=j, risk_usd=1300.0)
    eng.payout_open(pd.Timestamp("2027-01-04 14:00", tz="UTC"))
    assert eng.cfg.account_profit == 1450.0
    assert [r["event"] for r in j.read()] == ["scaling_profit_read"]
    assert scaling_cap(eng.cfg.account_profit, eng.cfg) == 30 and scaling_cap(0.0, eng.cfg) == 20
