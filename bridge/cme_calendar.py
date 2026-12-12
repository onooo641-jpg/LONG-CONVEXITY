"""CME equity-index futures holiday early closes (ET minute of the close), for the live bot's day deadlines.

Why: on a US-holiday early close (13:00 ET; 13:15 on the day after Thanksgiving, 3 Jul and 24 Dec) the market stops before
the bot's 15:30 cutoff and 16:00 flat. Without this an unfilled entry rests through the halt and a position is held
until the 18:00 reopen -- or over a weekend (day after Thanksgiving). Found by the NinjaTrader port check, 2026-12-12
(docs/jx_runs/zport_nt_emulate.txt: 2025-06-19).

Source: pandas_market_calendars "CME_Equity" (generated 2026-12-12), checked against our own NQ 1-minute bars: it lists
all 93 early closes in the data 2016-01..2026-11 and no day the data shows as normal, except 3 Good Fridays (it is
stricter there, which only ends the day sooner). It gives 13:00 for the 13:15 days too; earlier is the safe side.
Extend the table before 2029 (a test fails when it runs out).
"""
from __future__ import annotations

import pandas as pd

EARLY_CLOSE_ET: dict[str, int] = {
    "2026-12-24": 780,   # 13:00 ET
    "2027-01-18": 780,   # 13:00 ET
    "2027-02-15": 780,   # 13:00 ET
    "2027-05-31": 780,   # 13:00 ET
    "2027-06-18": 780,   # 13:00 ET
    "2027-07-05": 780,   # 13:00 ET
    "2027-09-06": 780,   # 13:00 ET
    "2027-11-25": 780,   # 13:00 ET
    "2027-11-26": 780,   # 13:00 ET
    "2028-01-17": 780,   # 13:00 ET
    "2028-02-21": 780,   # 13:00 ET
    "2028-05-29": 780,   # 13:00 ET
    "2028-06-19": 780,   # 13:00 ET
    "2028-07-03": 780,   # 13:00 ET
    "2028-07-04": 780,   # 13:00 ET
    "2028-09-04": 780,   # 13:00 ET
    "2028-11-23": 780,   # 13:00 ET
    "2028-11-24": 780,   # 13:00 ET
}
LAST_COVERED = "2028-12-31"
#: Cancel and flatten this many minutes before an early close.
MARGIN_MIN = 5


def early_close_minute(now: pd.Timestamp) -> int | None:
    """ET minute of today's early close, or None on a normal day."""
    return EARLY_CLOSE_ET.get(str(now.tz_convert("America/New_York").date()))


def day_deadlines(now: pd.Timestamp, cutoff_minute: int, flat_minute: int) -> tuple[int, int]:
    """Today's (cutoff, flat) in ET minutes: the configured ones, pulled to MARGIN_MIN before an early close.

    Only a daytime session is moved (cutoff and flat between 09:30 and 16:00 ET, as Z and the NY streams); an overnight
    session (#828 ASIA/LONDON) keeps its own minutes."""
    close = early_close_minute(now)
    if close is None or not (570 < cutoff_minute <= 960 and 570 < flat_minute <= 960):
        return cutoff_minute, flat_minute
    end = close - MARGIN_MIN
    return min(cutoff_minute, end), min(flat_minute, end)
