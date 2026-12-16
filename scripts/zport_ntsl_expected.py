"""ZPORT-NTSL: the trades the BlackArrow/NTSL port of Z (strategies/ntsl/z_ltf_sweep.ntsl, LateMode=1) should produce,
so a BlackArrow backtest export can be checked day by day (docs/PREREG_ZPORT_NTSL_20261216.md).

The port in LateMode=1 is the research book's "1 minute late" variant (valid_from + 1 minute; skip when the first candle
opens beyond the entry), with these designed differences:
  proxy    - the skip test uses the close of the candle before the first candle (NTSL sends at a candle's close and
             cannot see the next open). Where the two disagree, the port trades a book skip or skips a book trade.
  1530     - a book fill in the 15:30 bar: the port's last entry candle is 15:29 (as both other bots).
  timeexit - flat at 16:00: the port closes at the 15:59 candle's close; the book at the 16:00 bar's close.

    uv run python -m scripts.zport_ntsl_expected [from-date] [to-date]
Writes docs/jx_runs/zport_ntsl_expected.csv (one row per book order) and prints a summary.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from scripts.zport_nt_emulate import CAP, FILLS, RISK
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

OUT = Path(__file__).resolve().parent.parent / "docs/jx_runs/zport_ntsl_expected.csv"
ONE = pd.Timedelta(minutes=1)


def port_trades(bars: pd.DataFrame, risk: float = RISK, cap: int = CAP) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(late book with its own premise rule, the port's trades). Both: one row per order, simulate's columns."""
    o = A.snap_orders(generate_orders(bars, LTFSweepConfig(stop_leg_closed_only=True))).copy()
    o["valid_from"] = o["valid_from"] + ONE                                  # the book's "1 minute late" variant
    o = o.reset_index(drop=True)
    cfg = dict(risk_per_trade_usd=risk, max_contracts=cap, **FILLS)
    book = simulate(o, bars, BacktestConfig(**cfg)).reset_index(drop=True)
    port = simulate(o, bars, BacktestConfig(skip_marketable_entries=False, **cfg)).reset_index(drop=True)
    close = bars.set_index("ts")["close"]
    c = o["valid_from"].sub(ONE).map(close)                                  # close of the candle before the first one
    proxy = ((o["direction"] > 0) & (c < o["entry_price"])) | ((o["direction"] < 0) & (c > o["entry_price"]))
    et_fill = port["entry_ts"].dt.tz_convert("America/New_York")
    late_fill = port["filled"].astype(bool) & ((et_fill.dt.hour * 60 + et_fill.dt.minute) >= 930)
    port["exit_reason"] = port["exit_reason"].where(~late_fill, "1530").where(~proxy, "proxy_skip")
    port["filled"] = port["filled"].astype(bool) & ~late_fill & ~proxy
    port.loc[~port["filled"], "net_pnl"] = 0.0
    return book, port


def main() -> int:
    args = [a for a in sys.argv[1:] if a[:2] in ("19", "20")]    # audit_w appends its own flags to sys.argv on import
    lo = args[0] if len(args) > 0 else "2024-01-01"
    hi = args[1] if len(args) > 1 else "2026-11-01"
    bars = D.load("1m")
    bars = bars[(bars.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=3))
                & (bars.ts < pd.Timestamp(hi, tz="UTC") + pd.Timedelta(days=1))].reset_index(drop=True)
    book, port = port_trades(bars)
    keep = (book.valid_from >= pd.Timestamp(lo, tz="UTC")) & (book.valid_from < pd.Timestamp(hi, tz="UTC"))
    book, port = book[keep], port[keep]
    et = lambda ts: ts.tz_convert("America/New_York")  # noqa: E731
    rows, cls = [], Counter()
    for b, p in zip(book.itertuples(), port.itertuples()):
        vf = et(b.valid_from)
        if b.filled and p.filled:
            k = "same trade, exit at 16:00:00 (timeexit)" if b.exit_reason == "time_exit" else "same trade"
            if b.entry_ts != p.entry_ts:
                k = "MISMATCH entry candle"
        elif b.filled:
            k = f"book trade, port none ({p.exit_reason})"
        elif p.filled:
            k = f"port trade, book none (book {b.exit_reason})"
        else:
            k = f"no trade either (book {b.exit_reason}, port {p.exit_reason})"
        cls[k] += 1
        rows.append({"date_et": vf.date(), "first_candle_et": vf.strftime("%H:%M"),
                     "side": "BUY" if b.direction > 0 else "SELL", "entry": b.entry_price, "stop": b.stop_price,
                     "target": b.target_price, "qty_micros": int(p.contracts) if p.filled else "",
                     "port_fill_et": et(p.entry_ts).strftime("%H:%M") if p.filled else "",
                     "port_exit_et": et(p.exit_ts).strftime("%H:%M") if p.filled else "",
                     "port_exit_reason": p.exit_reason, "port_net": round(p.net_pnl, 2) if p.filled else 0.0,
                     "book_result": b.exit_reason, "book_net": round(b.net_pnl, 2) if b.filled else 0.0, "class": k})
    df = pd.DataFrame(rows)
    df.to_csv(OUT, index=False)
    print(f"ZPORT-NTSL expected trades (LateMode=1, ${RISK:,.0f}, cap {CAP} micros) {lo}..{hi}: orders {len(df)}, "
          f"late-book trades {int(book.filled.sum())}, port trades {int(port.filled.sum())}")
    for k, v in sorted(cls.items()):
        print(f"  {v:>5}  {k}")
    print(f"late book net ${df.book_net.sum():,.0f}; port net ${df.port_net.sum():,.0f} (timeexit at the book's price)")
    print(f"wrote {OUT.relative_to(OUT.parent.parent.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
