"""ZPORT parity: Z's rules written bar by bar, exactly as ninjatrader/LtfSweepZ.cs runs them, checked against
strategies.ltf_sweep.generate_orders (the research and live-bot generator) on every day of the 1-minute history.

    uv run python -m scripts.zport_parity            # 2016-01 .. end of data
    uv run python -m scripts.zport_parity 2024-01-01  # from a date

The C# file is a line-for-line translation of `Stream` below (same names). Passing this check means the logic is the
same; it does not test NinjaTrader's own behaviour (bar time stamps, order handling), which the Sim run checks.
"""
from __future__ import annotations

import math
import sys

import pandas as pd

from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

TICK = 0.25


class Stream:
    """One bar at a time, in ET. Mirrors LtfSweepZ.OnBarUpdate."""

    def __init__(self, c: LTFSweepConfig):
        self.c = c
        self.cur_key = None
        self.cur_hi = self.cur_lo = 0.0
        self.done15: list[tuple[float, float]] = []   # completed 15m candles (high, low), last 4 kept
        self.day = None
        self.out: list[dict] = []

    def _new_day(self, d):
        self.day = d
        self.t, self.h, self.lo, self.cl, self.ph, self.pl = [], [], [], [], [], []
        self.pend_hi = self.pend_lo = None
        self.trend = 0
        self.sweeps: list[tuple[int, int, float]] = []   # (bar, dir, extreme)
        self.gaps: list[tuple[int, int, float, float]] = []  # (bar, dir, top, bottom)
        self.sent = False

    def bar(self, open_et: pd.Timestamp, o, h, low, cl):
        c = self.c
        key = open_et.floor("15min")
        if key != self.cur_key:
            if self.cur_key is not None:
                self.done15.append((self.cur_hi, self.cur_lo))
                self.done15 = self.done15[-c.lookback_candles:]
            self.cur_key, self.cur_hi, self.cur_lo = key, h, low
        else:
            self.cur_hi, self.cur_lo = max(self.cur_hi, h), min(self.cur_lo, low)
        full = len(self.done15) >= c.lookback_candles
        pool_hi = max(x[0] for x in self.done15) if full else math.nan
        pool_lo = min(x[1] for x in self.done15) if full else math.nan

        m = open_et.hour * 60 + open_et.minute
        if m < c.session_start or m > c.exit_minute:
            return
        if open_et.date() != self.day:
            self._new_day(open_et.date())
        k = len(self.t)
        self.t.append(open_et); self.h.append(h); self.lo.append(low); self.cl.append(cl)
        self.ph.append(pool_hi); self.pl.append(pool_lo)

        # 1. structure break on this bar's close (swings confirmed BY this bar are absorbed after)
        choch = 0
        if self.pend_hi is not None and cl > self.pend_hi:
            if self.trend < 0:
                choch = 1
            self.trend, self.pend_hi = 1, None
        elif self.pend_lo is not None and cl < self.pend_lo:
            if self.trend > 0:
                choch = -1
            self.trend, self.pend_lo = -1, None
        # 2. swing at bar k-n, confirmed now
        n = c.swing_n
        s = k - n
        if s >= n:
            if all(self.h[s] > self.h[s - j] and self.h[s] > self.h[s + j] for j in range(1, n + 1)):
                self.pend_hi = self.h[s]
            if all(self.lo[s] < self.lo[s - j] and self.lo[s] < self.lo[s + j] for j in range(1, n + 1)):
                self.pend_lo = self.lo[s]
        # 3. fair value gap confirmed by this bar
        if k >= 2:
            if low - self.h[k - 2] > 0 and low - self.h[k - 2] >= c.min_fvg_size:
                self.gaps.append((k, 1, low, self.h[k - 2]))
            if self.lo[k - 2] - h > 0 and self.lo[k - 2] - h >= c.min_fvg_size:
                self.gaps.append((k, -1, self.lo[k - 2], h))
        # 4. a CHoCH resolves every waiting sweep of its direction (its first CHoCH after the sweep)
        if choch != 0:
            keep = []
            for (i, d, ext) in self.sweeps:
                if d != choch:
                    keep.append((i, d, ext))
                    continue
                if (self.t[k] - self.t[i]) > pd.Timedelta(minutes=c.confirm_within_bars - 1):
                    continue
                o_ = self._order(i, d, ext, k)
                if o_ is not None and not self.sent:
                    self.sent = True
                    self.out.append(o_)
            self.sweeps = keep
        # 5. sweep on this bar (waits for a later CHoCH)
        if m <= c.session_end:
            if not math.isnan(pool_hi) and h > pool_hi + c.min_penetration and cl < pool_hi:
                self.sweeps.append((k, -1, h))
            elif not math.isnan(pool_lo) and low < pool_lo - c.min_penetration and cl > pool_lo:
                self.sweeps.append((k, 1, low))

    def _order(self, i, d, ext, k):
        c = self.c
        g = [x for x in self.gaps if x[1] == d and i < x[0] <= k]
        if not g:
            return None
        _, _, top, bot = g[-1]
        entry = (top + bot) / 2.0
        if d == 1:
            stop = min(ext, min(self.lo[i:k + 1])) - c.stop_buffer_points
        else:
            stop = max(ext, max(self.h[i:k + 1])) + c.stop_buffer_points
        risk = abs(entry - stop)
        if (d == 1 and stop >= entry) or (d == -1 and stop <= entry):
            return None
        if not (c.min_risk_points <= risk <= c.max_risk_points):
            return None
        valid_from = self.t[k] + pd.Timedelta(minutes=1)
        if valid_from.hour * 60 + valid_from.minute > c.entry_deadline:
            return None
        return {"trading_date": self.day, "direction": d, "entry_price": entry, "stop_price": stop,
                "target_price": entry + d * c.target_r * risk, "valid_from": valid_from}


def main() -> int:
    lo = sys.argv[1] if len(sys.argv) > 1 else "2016-01-01"
    bars = D.load("1m")
    bars = bars[bars.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=3)].reset_index(drop=True)
    c = LTFSweepConfig()
    ref = generate_orders(bars, c)
    ref = ref[ref.valid_from >= pd.Timestamp(lo, tz="UTC")]
    st = Stream(c)
    et = bars["ts"].dt.tz_convert("America/New_York")
    for t, o, h, low, cl in zip(et, bars.open, bars.high, bars.low, bars.close):
        st.bar(t, float(o), float(h), float(low), float(cl))
    mine = pd.DataFrame(st.out)
    mine["valid_from"] = mine["valid_from"].dt.tz_convert("UTC")
    mine = mine[mine.valid_from >= pd.Timestamp(lo, tz="UTC")]
    a = ref.assign(k=ref.valid_from.astype(str))[["k", "direction", "entry_price", "stop_price", "target_price"]]
    b = mine.assign(k=mine.valid_from.astype(str))[["k", "direction", "entry_price", "stop_price", "target_price"]]
    j = a.merge(b, on="k", how="outer", suffixes=("_ref", "_nt"), indicator=True)
    both = j[j["_merge"] == "both"]
    same = ((both.direction_ref == both.direction_nt)
            & ((both.entry_price_ref - both.entry_price_nt).abs() < 1e-9)
            & ((both.stop_price_ref - both.stop_price_nt).abs() < 1e-9)
            & ((both.target_price_ref - both.target_price_nt).abs() < 1e-9))
    print(f"ZPORT parity from {lo}: generator {len(a)} orders, bar-by-bar {len(b)} orders")
    print(f"  same time and prices: {int(same.sum())}; same time, different prices: {int((~same).sum())}; "
          f"generator only: {int((j._merge == 'left_only').sum())}; bar-by-bar only: {int((j._merge == 'right_only').sum())}")
    bad = pd.concat([both[~same], j[j._merge != "both"]]).sort_values("k").head(12)
    if len(bad):
        print(bad.to_string(index=False))
    ok = len(bad) == 0
    print(f"\nVERDICT ZPORT parity: {'IDENTICAL' if ok else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
