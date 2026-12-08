"""#886 new signal families for Jx (not derived from the friend's sweep), docs/PREREG_886_NEW_SIGNALS_20261208.md.

**GAP (RTH opening-gap fade).** Gap = the 09:30 ET bar's open minus the prior trading day's last RTH close (the bar
before 16:00 ET). If |gap| >= ``min_gap_pct`` % of the prior close, a limit at the 09:30 bar's close is live 09:31–10:00, fading the gap. Target:
``fill`` × gap back toward the prior close. Stop: ``stop_k`` × |gap| beyond the entry. Flat 15:55 ET.

**ONB (overnight-range breakout).** Overnight range = high/low from 18:00 ET (trading-day start) to 09:29 ET. The first
1-minute close beyond it between 09:30 and 12:00 ET signals. A limit at the broken edge is live from the next minute to
12:00 ET (the retest). Stop at the range midpoint ("mid") or the opposite edge ("edge"). Target ``target_r`` × risk.
Flat 15:55 ET. Range filter [min_range_pct, max_range_pct] % of the range midpoint.
Thresholds are percentages so they mean the same in 2016 (NQ ~4,000) and 2026 (NQ ~20,000).

All inputs are known at the signal bar's close; at most one order per day per config.
"""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .base import day_groups, minute_cutoff

ONE_MIN = pd.Timedelta(minutes=1)
RTH_OPEN, GAP_DEADLINE, ONB_DEADLINE, FLAT, RTH_CLOSE = 9 * 60 + 30, 10 * 60, 12 * 60, 15 * 60 + 55, 16 * 60


@dataclass(frozen=True)
class GapConfig:
    min_gap_pct: float = 0.25
    fill: float = 1.0
    stop_k: float = 1.0


@dataclass(frozen=True)
class ONBConfig:
    target_r: float = 1.25
    stop_at: str = "mid"
    min_range_pct: float = 0.3
    max_range_pct: float = 2.5


def _row(sig_ts, vf, exp, d, entry, stop, target, flat, date, strat, note):
    return {"signal_ts": sig_ts, "valid_from": vf, "expires_at": exp, "direction": d, "entry_price": entry,
            "stop_price": stop, "target_price": target, "time_exit_ts": flat, "trading_date": date, "strategy": strat,
            "risk_points": abs(entry - stop), "setup_note": note}


def gap_orders(df1m: pd.DataFrame, c: GapConfig) -> pd.DataFrame:
    rows, prev_close = [], None
    for date, day in day_groups(df1m).items():
        m = day["minutes_from_midnight"]
        rth = day[(m >= RTH_OPEN) & (m < RTH_CLOSE)]
        o930 = day[m == RTH_OPEN]
        t_dead, t_flat = minute_cutoff(day, GAP_DEADLINE), minute_cutoff(day, FLAT)
        if prev_close is not None and len(o930) and t_dead is not None:
            bar = o930.iloc[0]
            gap = float(bar["open"]) - prev_close
            if abs(gap) >= c.min_gap_pct / 100 * prev_close:
                d = -1 if gap > 0 else 1
                entry = float(bar["close"])
                target = entry + d * c.fill * abs(gap)
                stop = entry - d * c.stop_k * abs(gap)
                if (target - entry) * d > 0:
                    rows.append(_row(bar["ts"], bar["ts"] + ONE_MIN, t_dead, d, entry, stop, target, t_flat, date,
                                     f"gap_{c.min_gap_pct:g}_{c.fill:g}_{c.stop_k:g}", f"gap {gap:+.1f}"))
        prev_close = float(rth["close"].iloc[-1]) if len(rth) else prev_close
    return pd.DataFrame(rows)


def onb_orders(df1m: pd.DataFrame, c: ONBConfig) -> pd.DataFrame:
    rows = []
    for date, day in day_groups(df1m).items():
        m = day["minutes_from_midnight"]
        night = day[(day["ts_ny"].dt.hour >= 18) | (m < RTH_OPEN)]
        t_dead, t_flat = minute_cutoff(day, ONB_DEADLINE), minute_cutoff(day, FLAT)
        if len(night) < 300 or t_dead is None:
            continue
        hi, lo = float(night["high"].max()), float(night["low"].min())
        mid = (hi + lo) / 2
        if not (c.min_range_pct / 100 * mid <= hi - lo <= c.max_range_pct / 100 * mid):
            continue
        after = day[(m >= RTH_OPEN) & (day["ts"] + ONE_MIN <= t_dead) & (day["ts_ny"].dt.hour < 18)]
        brk = after[(after["close"] > hi) | (after["close"] < lo)]
        if brk.empty:
            continue
        bar = brk.iloc[0]
        d = 1 if bar["close"] > hi else -1
        entry = hi if d == 1 else lo
        stop = (hi + lo) / 2 if c.stop_at == "mid" else (lo if d == 1 else hi)
        risk = abs(entry - stop)
        if bar["ts"] + ONE_MIN >= t_dead:
            continue
        rows.append(_row(bar["ts"], bar["ts"] + ONE_MIN, t_dead, d, entry, stop, entry + d * c.target_r * risk, t_flat,
                         date, f"onb_{c.target_r:g}_{c.stop_at}", f"ON range {hi - lo:.1f}"))
    return pd.DataFrame(rows)
