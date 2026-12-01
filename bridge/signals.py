"""Which signal model an engine trades, and the bars it needs.

"ltf_sweep" is the friend's model (strategies/ltf_sweep.py with the live config), unchanged. The other names are the repo's own
pre-registered NQ models (strategies/registry.py, frozen defaults) used by #822 (docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md):
one strategy per account. They sign on 5-minute bars built from the 1-minute feed exactly as the research data was
(``ict.data.resample``, epoch-aligned), using only 5-minute bars that have closed.
"""
from __future__ import annotations

import pandas as pd

from ict import data as D
from strategies import registry
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

#: The live ltf_sweep config (bridge/live.py explains the 0-bar session floor).
LIVE_CONFIG = LTFSweepConfig(min_session_bars=0)
OWN = ("silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal")   # ote_retracement repaints (#822 replay gate)
STRATEGY_NAMES = frozenset({"ltf_sweep", *OWN})
#: Calendar days of history before today's session that each model reads (turtle_soup needs the prior day's range;
#: 5 days matches the #822 replay gate).
LOOKBACK_DAYS = {"ltf_sweep": 0, **{n: 5 for n in OWN}}
OHLCV = ["ts", "open", "high", "low", "close", "volume"]
STEP_5M = pd.Timedelta("5min")


def closed_5m(bars1m: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    """5-minute bars whose five minutes have all closed by ``now``, with time columns."""
    if bars1m.empty:
        return bars1m
    five = D.resample(bars1m[OHLCV], "5min")
    five = five[five["ts"] + STEP_5M <= now].reset_index(drop=True)
    return D.add_time_columns(five) if not five.empty else five


def orders(strategy: str, bars1m: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    """The model's orders from the bars known at ``now`` (1-minute bars with time columns)."""
    if strategy == "ltf_sweep":
        return generate_orders(bars1m, LIVE_CONFIG)
    five = closed_5m(bars1m, now)
    if five.empty:
        return pd.DataFrame()
    return registry.generate(strategy, five)
