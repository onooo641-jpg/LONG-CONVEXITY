"""Session opening-range retest, built to the prop firms' payout shape (#828,
docs/PREREG_828_SESSION_ORB_PROP_SHAPE_20261201.md).

One trade per session per day:

1. **Range:** high and low of the 1-minute bars in [open, open + L).
2. **Signal:** the first 1-minute close above the high (long) or below the low (short) after the range ends, before the entry
   deadline. Known at that bar's close.
3. **Order:** a limit at the broken edge (the retest), live from the next minute until the deadline. Stop at the opposite
   edge (risk = range height); target at ``target_r`` × risk; flat at the session's flat time.
4. **Filter:** range height in [min_range, max_range]. A wide stop keeps the contract count, and so the commission, low
   (#826 addendum B).

Sessions are in New York time and never overlap, so accounts running different sessions never hold positions at the same time.
"""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .base import ORDER_SCHEMA, day_groups, minute_cutoff, one_trade_per_day

#: session -> (open, entry deadline, flat), minutes from midnight New York. ASIA opens the evening before the trading date.
SESSIONS = {"ASIA": (20 * 60, 22 * 60 + 30, 1 * 60 + 30),
            "LONDON": (3 * 60, 5 * 60 + 30, 8 * 60 + 30),
            "NY": (9 * 60 + 30, 12 * 60, 15 * 60 + 55)}
#: #833 windows that overlap no other session. Kept apart so code looping over SESSIONS (#828, #829, #832) is unchanged.
EXTRA_SESSIONS = {"GLOBEX": (18 * 60, 19 * 60, 19 * 60 + 55),
                  "PREMKT": (8 * 60 + 30, 9 * 60 + 10, 9 * 60 + 25)}
ALL_SESSIONS = {**SESSIONS, **EXTRA_SESSIONS}
ONE_MIN = pd.Timedelta(minutes=1)


@dataclass(frozen=True)
class SessionORBConfig:
    session: str = "NY"
    range_minutes: int = 30
    target_r: float = 1.25
    min_range: float = 20.0
    max_range: float = 150.0


def name(config: SessionORBConfig) -> str:
    return f"session_orb_{config.session}_{config.range_minutes}_{config.target_r:g}R"


def generate_orders(df1m: pd.DataFrame, config: SessionORBConfig | None = None) -> pd.DataFrame:
    """At most one order per trading day for the configured session (1-minute bars with time columns)."""
    config = config or SessionORBConfig()
    open_m, deadline_m, flat_m = ALL_SESSIONS[config.session]
    span = pd.Timedelta(minutes=config.range_minutes)
    rows = []
    for _, day in day_groups(df1m).items():
        t_open, deadline, flat = (minute_cutoff(day, m) for m in (open_m, deadline_m, flat_m))
        if t_open is None:
            continue
        ts = day["ts"]
        rng = day[(ts >= t_open) & (ts < t_open + span)]
        if len(rng) < 0.8 * config.range_minutes:
            continue
        hi, lo = float(rng["high"].max()), float(rng["low"].min())
        height = hi - lo
        if not (config.min_range <= height <= config.max_range):
            continue
        after = day[(ts >= t_open + span) & (ts + ONE_MIN <= deadline)]
        brk = after[(after["close"] > hi) | (after["close"] < lo)]
        if brk.empty:
            continue
        bar = brk.iloc[0]
        direction = 1 if bar["close"] > hi else -1
        entry, stop = (hi, lo) if direction == 1 else (lo, hi)
        valid_from = bar["ts"] + ONE_MIN
        if valid_from >= deadline:
            continue
        rows.append({
            "signal_ts": bar["ts"], "valid_from": valid_from, "expires_at": deadline, "direction": direction,
            "entry_price": entry, "stop_price": stop, "target_price": entry + direction * config.target_r * height,
            "time_exit_ts": flat, "trading_date": day["trading_date"].iloc[0], "strategy": name(config),
            "risk_points": height, "setup_note": f"{config.session} {config.range_minutes}m range {height:.1f}pt",
        })
    if not rows:
        return pd.DataFrame(columns=ORDER_SCHEMA)
    return one_trade_per_day(pd.DataFrame(rows)).reset_index(drop=True)
