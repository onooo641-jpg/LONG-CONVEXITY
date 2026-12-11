"""Payout alert for a funded LucidFlex account (PAYDELAY, docs/PREREG_PAYDELAY_20261211.md).

Lucid pays only when the trader asks, and every Lucid figure assumes the request goes in at the first close where the
account is eligible. PAYDELAY measured the cost of asking late: 3 days cost $1,911/yr in 2024-26 on one account. So at
each session's end the bot reads the account balance, keeps a small state file, and journals ``payout_allowed`` (a
priority-5 phone alert through bridge/notify.py) once the LucidFlex funded rules are met.

LucidFlex 50K funded rules, as modelled (backtest/rules_register.py, LUCID 12945796 / 12945815):
  - the loss limit has locked: the best closing profit has reached +$2,100 (or a payout was already taken);
  - 5 winning days of at least $150 since the last payout;
  - profit above the level right after the last payout;
  - request = 50% of profit, at most $2,000, at least $500.

A payout is detected, not typed in: a drop in balance between one session's close and the next session's open (no trades
in between) is a withdrawal. Off unless BRIDGE_PAYOUT_ALERT=lucidflex. Only reads the account; never places anything.
"""
from __future__ import annotations

import json
import pathlib
from dataclasses import asdict, dataclass

LOCK_AT = 2100.0
WIN_DAY = 150.0
WIN_DAYS = 5
SHARE = 0.5
CAP = 2000.0
MIN = 500.0


@dataclass
class PayoutState:
    #: Profit (balance minus the starting balance) at the last close the bot saw, and that day's date.
    last_close: float | None = None
    last_date: str | None = None
    #: Profit at this session's open (for the day's P&L), and the date of that open (a restart the same day keeps both).
    open_profit: float | None = None
    open_date: str | None = None
    peak: float = 0.0
    after_payout: float | None = None
    winning_days: int = 0
    payouts: int = 0


def load(path: pathlib.Path) -> PayoutState:
    try:
        return PayoutState(**json.loads(path.read_text()))
    except (OSError, ValueError, TypeError):
        return PayoutState()


def save(path: pathlib.Path, st: PayoutState) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(asdict(st), indent=1))


def on_open(st: PayoutState, profit: float, date: str) -> float | None:
    """Session start. Returns the payout amount detected since the last close, if any. A second start on the same
    date (a restart after a crash) changes nothing: a loss taken earlier that day is not a payout."""
    if st.open_date == date:
        return None
    taken = None
    if st.last_close is not None and st.last_date != date and profit < st.last_close - 1.0:
        taken = round(st.last_close - profit, 2)
        st.after_payout, st.winning_days, st.payouts = profit, 0, st.payouts + 1
    st.open_profit, st.open_date = profit, date
    return taken


def on_close(st: PayoutState, profit: float, date: str) -> None:
    """Session end: count the day, move the peak."""
    start = st.open_profit if st.open_profit is not None else st.last_close
    if start is not None and date != st.last_date and profit - start >= WIN_DAY:
        st.winning_days += 1
    st.peak = max(st.peak, profit)
    st.last_close, st.last_date = profit, date


def allowed(st: PayoutState) -> tuple[float, str]:
    """(amount, why not). Amount > 0 means a payout can be requested now."""
    profit = st.last_close if st.last_close is not None else 0.0
    if not (st.peak >= LOCK_AT or st.payouts > 0):
        return 0.0, f"loss limit not locked yet (best close ${st.peak:,.0f}, needs ${LOCK_AT:,.0f})"
    if st.winning_days < WIN_DAYS:
        return 0.0, f"{st.winning_days} of {WIN_DAYS} winning days (>= ${WIN_DAY:.0f}) since the last payout"
    if st.after_payout is not None and profit <= st.after_payout:
        return 0.0, "no profit since the last payout"
    amount = min(profit * SHARE, CAP)
    if amount < MIN:
        return 0.0, f"request would be ${amount:,.0f}, below the ${MIN:,.0f} minimum"
    return round(amount, 2), ""
