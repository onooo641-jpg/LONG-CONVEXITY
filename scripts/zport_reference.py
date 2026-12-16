"""Z (ltf_sweep, frozen defaults) rewritten as a bar-by-bar state machine that uses only what NTSL offers.

Purpose: the Rev One / BlackArrow port (docs/ZPORT_NTSL_SPEC.md). NTSL runs once per closed bar with scalar state and
fixed arrays, so before writing NTSL we prove that this NTSL-shaped logic reproduces ``strategies.ltf_sweep.
generate_orders`` order for order on the full history. The NTSL file is then a line-by-line translation of ``ZDay``.

    uv run python -m scripts.zport_reference | tee docs/jx_runs/zport_reference.txt

Rules per bar (all at bar close; nothing reads a later bar):
  1. 15m pool = max high / min low of the 4 completed 15-minute clock candles before the current one.
  2. Session = 09:30-16:00 ET bars of the trading date; indices restart each day.
  3. Swing (n=2, strict) at j = i-2, known at bar i; break checks at bar i run BEFORE absorbing it.
  4. MSB: close above the pending swing high (or below the pending low); CHoCH when it reverses the trend.
  5. FVG at bar i: low[i] > high[i-2] (bull) or high[i] < low[i-2] (bear), size >= 0.5.
  6. Sweep (bars up to 15:00 ET): high > pool_high + 0.25 and close < pool_high (bearish; checked first), or the mirror.
  7. A sweep's FIRST same-direction CHoCH strictly after it and within 29 minutes prices the order: entry = midpoint of
     the latest same-direction FVG after the sweep up to the CHoCH bar; stop = extreme of bars sweep..CHoCH -/+ 1.0;
     target 1R; risk 1-120 points; order valid from CHoCH close to 15:30 ET, flat 16:00 ET.
  8. The day's trade is the first order produced (ties: earliest sweep).
"""
from __future__ import annotations

import math
import sys

import numpy as np
import pandas as pd

from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

C = LTFSweepConfig()
ONE = pd.Timedelta(minutes=1)


def pools_15m(bars: pd.DataFrame) -> pd.DataFrame:
    """Pool known at each 1m bar from 15m clock candles (same as the strategy's resample + rolling(4).shift(1))."""
    df15 = D.resample(bars[["ts", "open", "high", "low", "close", "volume"]], "15min")
    p = pd.DataFrame({"ts": df15["ts"], "ph": df15["high"].rolling(C.lookback_candles).max().shift(1),
                      "pl": df15["low"].rolling(C.lookback_candles).min().shift(1)}).dropna()
    return pd.merge_asof(bars.sort_values("ts"), p.sort_values("ts"), on="ts", direction="backward")


def z_day(day: pd.DataFrame, min_session_bars: int) -> dict | None:
    """One trading day, bar by bar. Returns the day's order or None."""
    s = day[(day["minutes_from_midnight"] >= C.session_start) & (day["minutes_from_midnight"] <= C.exit_minute)]
    if len(s) < min_session_bars:          # backtest-only data check (look-ahead); live uses 0
        return None
    ts = s["ts"].to_list()
    hi, lo, cl = s["high"].to_numpy(), s["low"].to_numpy(), s["close"].to_numpy()
    ph, pl = s["ph"].to_numpy(dtype="float64"), s["pl"].to_numpy(dtype="float64")
    mfm = s["minutes_from_midnight"].to_numpy()
    date = s["trading_date"].iloc[0]

    pend_hi = pend_lo = None   # pending swing levels
    trend = 0
    fvgs: list[tuple[int, int, float]] = []          # (bar, dir, midpoint)
    sweeps: list[tuple[int, int, float]] = []        # open sweeps (bar, dir, wick extreme)
    sweeping = True
    n = C.swing_n
    for i in range(len(s)):
        # --- MSB at bar i (before absorbing swings confirmed at i)
        choch_dir = 0
        if pend_hi is not None and cl[i] > pend_hi:
            if trend < 0:
                choch_dir = 1
            trend, pend_hi = 1, None
        elif pend_lo is not None and cl[i] < pend_lo:
            if trend > 0:
                choch_dir = -1
            trend, pend_lo = -1, None
        # --- swing at j = i-n becomes known now (strict fractal, needs n bars on each side inside the session)
        j = i - n
        if j >= n:
            w_hi, w_lo = hi[j - n:j + n + 1], lo[j - n:j + n + 1]
            if all(hi[j] > w_hi[k] for k in range(2 * n + 1) if k != n):
                pend_hi = float(hi[j])
            if all(lo[j] < w_lo[k] for k in range(2 * n + 1) if k != n):
                pend_lo = float(lo[j])
        # --- FVG confirmed by bar i
        if i >= 2:
            if lo[i] > hi[i - 2] and lo[i] - hi[i - 2] >= C.min_fvg_size:
                fvgs.append((i, 1, (lo[i] + hi[i - 2]) / 2.0))
            elif hi[i] < lo[i - 2] and lo[i - 2] - hi[i] >= C.min_fvg_size:
                fvgs.append((i, -1, (lo[i - 2] + hi[i]) / 2.0))
        # --- open sweeps: a CHoCH at bar i is the first one for every open same-direction sweep inside its window
        if choch_dir != 0:
            done = []
            for (b, d, ext) in sweeps:
                if d != choch_dir or not (ts[i] > ts[b] and ts[i] + ONE <= ts[b] + C.confirm_within_bars * ONE):
                    continue
                done.append((b, d, ext))
                g = [m for (gb, gd, m) in fvgs if gd == d and ts[gb] > ts[b] and ts[gb] <= ts[i]]
                if not g:
                    continue
                entry = g[-1]
                if d > 0:
                    stop = min(ext, float(lo[b:i + 1].min())) - C.stop_buffer_points
                else:
                    stop = max(ext, float(hi[b:i + 1].max())) + C.stop_buffer_points
                risk = abs(entry - stop)
                if (d > 0 and stop >= entry) or (d < 0 and stop <= entry):
                    continue
                if not (C.min_risk_points <= risk <= C.max_risk_points):
                    continue
                if mfm[i] + 1 > C.entry_deadline:         # valid_from (CHoCH close) after 15:30 ET
                    continue
                return {"trading_date": date, "signal_ts": ts[b], "valid_from": ts[i] + ONE, "direction": d,
                        "entry_price": entry, "stop_price": stop, "target_price": entry + d * C.target_r * risk}
            sweeps = [x for x in sweeps if x not in done]
        # drop sweeps whose CHoCH window has passed
        sweeps = [x for x in sweeps if ts[i] + ONE < ts[x[0]] + C.confirm_within_bars * ONE]
        # --- new sweep at bar i (only up to 15:00 ET)
        if sweeping and mfm[i] > C.session_end:
            sweeping = False
        if sweeping:
            if not math.isnan(ph[i]) and hi[i] > ph[i] + C.min_penetration and cl[i] < ph[i]:
                sweeps.append((i, -1, float(hi[i])))
            elif not math.isnan(pl[i]) and lo[i] < pl[i] - C.min_penetration and cl[i] > pl[i]:
                sweeps.append((i, 1, float(lo[i])))
    return None


def main() -> int:
    bars = D.load("1m")
    ref = generate_orders(bars, C)
    merged = pools_15m(bars)
    mine = [o for _, day in merged.groupby("trading_date", sort=True)
            if (o := z_day(day, C.min_session_bars)) is not None]
    me = pd.DataFrame(mine)
    cols = ["trading_date", "valid_from", "direction", "entry_price", "stop_price", "target_price"]
    a = ref[cols].copy()
    b = me[cols].copy()
    m = a.merge(b, on="trading_date", how="outer", suffixes=("_ref", "_ntsl"), indicator=True)
    both = m[m["_merge"] == "both"]
    same = ((both["valid_from_ref"] == both["valid_from_ntsl"]) & (both["direction_ref"] == both["direction_ntsl"])
            & np.isclose(both["entry_price_ref"], both["entry_price_ntsl"])
            & np.isclose(both["stop_price_ref"], both["stop_price_ntsl"])
            & np.isclose(both["target_price_ref"], both["target_price_ntsl"]))
    print("Z port reference (NTSL-shaped bar-by-bar logic) vs strategies.ltf_sweep.generate_orders, full history")
    print(f"reference orders {len(a):,}; NTSL-shaped orders {len(b):,}")
    print(f"days in both {len(both):,}; identical (time, side, entry, stop, target) {int(same.sum()):,}")
    print(f"only in reference {int((m['_merge'] == 'left_only').sum()):,}; only in NTSL-shaped "
          f"{int((m['_merge'] == 'right_only').sum()):,}")
    bad = pd.concat([both[~same], m[m["_merge"] != "both"]])
    if len(bad):
        print("\nfirst mismatches:")
        print(bad.head(15).to_string(index=False))
    return 0 if len(bad) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
