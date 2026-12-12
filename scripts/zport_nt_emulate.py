"""ZPORT order-handling check: run ninjatrader/LtfSweepZ.cs as State.Realtime with the order emulation in
ninjatrader/check/NtStubs.cs (mono), and compare its TRADES (fill, exit, reason, size) with the research book Z at
$1,300 (generate_orders -> snap -> simulate with the production fill rules, as scripts/friend_combo_875 `_book`).

Known differences that are the BACKTEST's, not NinjaTrader's (the Python live bot behaves as NinjaTrader here):
  (premise - the bar after the signal opens beyond the limit: the backtest skips the trade. LtfSweepZ now skips it
             too (bid/ask on the next bar's first tick; emulated with that bar's open), so it is NOT excused here. The
             Python bot via CrossTrade does not skip these yet.)
  1530     - fill in the 15:30-15:31 bar: the backtest's expiry includes it; both bots cancel at 15:30:00.
  timeexit - flat at 16:00: the backtest exits at the 16:00 bar's close; the bots at 16:00:00 (that bar's open).
Holiday early closes (session ends before 16:00 ET): the backtest exits at the last bar; LtfSweepZ relies on
NinjaTrader's exit-on-session-close (30 s before the template's close), emulated as a >60-minute gap.
Anything else is a mismatch.

    uv run python -m scripts.zport_nt_emulate [from-date]     # needs mono-mcs
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

FILLS = {"entry_fill_mode": "through", "exit_fill_mode": "through", "fill_bar_target": "certain_only"}
RISK, CAP = 1300.0, 40


def emulate(bars: pd.DataFrame) -> pd.DataFrame:
    root = Path(__file__).resolve().parent.parent
    with tempfile.TemporaryDirectory() as tmp:
        exe, csv = Path(tmp) / "zrt.exe", Path(tmp) / "bars.csv"
        src = [root / "ninjatrader/LtfSweepZ.cs", root / "ninjatrader/check/NtStubs.cs",
               root / "ninjatrader/check/HarnessRt.cs"]
        subprocess.run(["mcs", "-nologo", f"-out:{exe}", *map(str, src)], check=True)
        pd.DataFrame({"t": bars.ts.dt.strftime("%Y-%m-%d %H:%M"), "o": bars.open, "h": bars.high, "l": bars.low,
                      "c": bars.close}).to_csv(csv, index=False, header=False)
        out = subprocess.run(["mono", str(exe), str(csv)], check=True, capture_output=True, text=True).stdout
    rows = []
    for ln in out.splitlines():
        if ln.startswith("TRADE "):
            f = ln.split()
            rows.append({"entry_ts": pd.Timestamp(f"{f[1]} {f[2]}", tz="UTC"), "dir": int(f[3]), "qty": int(f[4]),
                         "fill": float(f[5]), "exit_ts": pd.Timestamp(f"{f[6]} {f[7]}", tz="UTC"),
                         "exit": float(f[8]), "reason": f[9]})
    return pd.DataFrame(rows)


def main() -> int:
    lo = sys.argv[1] if len(sys.argv) > 1 else "2016-01-01"
    bars = D.load("1m")
    bars = bars[bars.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=3)].reset_index(drop=True)
    o = A.snap_orders(generate_orders(bars, LTFSweepConfig(stop_leg_closed_only=True)))
    sim = simulate(o, bars, BacktestConfig(risk_per_trade_usd=RISK, **FILLS))
    sim = sim[sim.valid_from >= pd.Timestamp(lo, tz="UTC")]
    nt = emulate(bars)
    nt = nt[nt.entry_ts >= pd.Timestamp(lo, tz="UTC")]
    nt["day"] = nt.entry_ts.dt.tz_convert("America/New_York").dt.date
    by_day = {d: r for d, r in nt.set_index("day").iterrows()}
    et = lambda ts: ts.tz_convert("America/New_York")  # noqa: E731
    cls: Counter = Counter()
    bad = []
    for r in sim.itertuples():
        d = et(r.valid_from).date()
        n = by_day.pop(d, None)
        if not r.filled:
            if n is None:
                cls["both unfilled"] += 1
            elif r.exit_reason == "premise_failed":
                cls["MISMATCH: premise (backtest skips, NT filled at the open)"] += 1
                bad.append(("premise", d, dict(n)))
            else:
                cls["MISMATCH: NT filled, backtest did not"] += 1
                bad.append(("nt-only", d, r.exit_reason, dict(n)))
            continue
        if n is None:
            et_fill = et(r.entry_ts)
            if et_fill.hour * 60 + et_fill.minute == 930:
                cls["1530 (backtest fills in the 15:30 bar, bots cancelled)"] += 1
            else:
                cls["MISMATCH: backtest filled, NT did not"] += 1
                bad.append(("sim-only", d, r.entry_ts, r.exit_reason))
            continue
        qty = min(int(r.contracts), CAP)
        same_entry = n["entry_ts"] == r.entry_ts and abs(n["fill"] - r.entry_fill) < 1e-9 and n["qty"] == qty
        if not same_entry:
            cls["MISMATCH: entry"] += 1
            bad.append(("entry", d, (r.entry_ts, r.entry_fill, qty), (n["entry_ts"], n["fill"], n["qty"])))
            continue
        if r.exit_reason == "time_exit" and n["reason"] == "session_close" and n["exit_ts"] == r.exit_ts \
                and abs(n["exit"] - r.exit_price) < 1e-9:
            cls["early close (holiday): NinjaTrader's session-close exit = backtest's last bar"] += 1
        elif r.exit_reason == "time_exit" and n["reason"] == "time_exit":
            cls["timeexit (same trade; exit 1 bar apart by design)"] += 1
        elif n["exit_ts"] == r.exit_ts and n["reason"] == r.exit_reason and abs(n["exit"] - r.exit_price) < 1e-9:
            cls["IDENTICAL trade"] += 1
        else:
            cls["MISMATCH: exit"] += 1
            bad.append(("exit", d, (r.exit_ts, r.exit_price, r.exit_reason), (n["exit_ts"], n["exit"], n["reason"])))
    for d, n in by_day.items():
        cls["MISMATCH: NT trade with no backtest order"] += 1
        bad.append(("nt-extra", d, dict(n)))
    print(f"ZPORT order-handling check from {lo}: backtest orders {len(sim)}, emulated NinjaTrader trades {len(nt)}")
    for k, v in sorted(cls.items(), key=lambda kv: (kv[0].startswith("MISMATCH"), kv[0])):
        print(f"  {v:>5}  {k}")
    for b in bad[:15]:
        print("   ", b)
    nbad = sum(v for k, v in cls.items() if k.startswith("MISMATCH"))
    print(f"\nVERDICT ZPORT orders: {'NO UNEXPLAINED DIFFERENCE' if nbad == 0 else f'{nbad} UNEXPLAINED'}")
    return 0 if nbad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
