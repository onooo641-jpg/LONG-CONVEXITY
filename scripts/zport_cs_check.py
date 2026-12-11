"""ZPORT C# check: compile ninjatrader/LtfSweepZ.cs against the stand-ins in ninjatrader/check (mono mcs), feed it the
1-minute bars, and compare every order it would send with strategies.ltf_sweep.generate_orders plus the live bot's
tick snapping and sizing ($1,300, MNQ, cap 40).

    uv run python -m scripts.zport_cs_check [from-date]     # needs mono-mcs (apt-get install mono-mcs)
"""
from __future__ import annotations

import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

from bridge.topstepx import snap_entry
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

TICK, PV, RISK, CAP = 0.25, 2.0, 1300.0, 40
LINE = re.compile(r"^Z (?:\(history, not sent\)|skipped \(under one contract\)): (\S+ \S+) ET (BUY|SELL) (-?\d+) @ (\S+) "
                  r"stop (\S+) target (\S+) \(model entry (\S+)\)")


def expected(o) -> tuple:
    side = "buy" if o.direction > 0 else "sell"
    e = snap_entry(float(o.entry_price), side, TICK)
    st = round(abs(e - float(o.stop_price)) / TICK)
    tg = round(abs(float(o.target_price) - e) / TICK)
    qty = min(int(RISK / (st * TICK * PV)), CAP) if st >= 1 else 0
    d = int(o.direction)
    return ("BUY" if d > 0 else "SELL", qty, e, round(e - d * st * TICK, 6), round(e + d * tg * TICK, 6))


def main() -> int:
    lo = sys.argv[1] if len(sys.argv) > 1 else "2024-01-01"
    root = Path(__file__).resolve().parent.parent
    bars = D.load("1m")
    bars = bars[bars.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=3)].reset_index(drop=True)
    with tempfile.TemporaryDirectory() as tmp:
        exe, csv = Path(tmp) / "z.exe", Path(tmp) / "bars.csv"
        src = [root / "ninjatrader/LtfSweepZ.cs", root / "ninjatrader/check/NtStubs.cs", root / "ninjatrader/check/Harness.cs"]
        subprocess.run(["mcs", "-nologo", f"-out:{exe}", *map(str, src)], check=True)
        pd.DataFrame({"t": bars.ts.dt.strftime("%Y-%m-%d %H:%M"), "o": bars.open, "h": bars.high, "l": bars.low,
                      "c": bars.close}).to_csv(csv, index=False, header=False)
        out = subprocess.run(["mono", str(exe), str(csv)], check=True, capture_output=True, text=True).stdout
    got = {}
    for ln in out.splitlines():
        m = LINE.match(ln)
        if m:
            vf = pd.Timestamp(m.group(1), tz="America/New_York")
            got[vf.tz_convert("UTC")] = (m.group(2), int(m.group(3)), float(m.group(4)), float(m.group(5)),
                                          float(m.group(6)), float(m.group(7)))
    ref = generate_orders(bars, LTFSweepConfig())
    ref = ref[ref.valid_from >= pd.Timestamp(lo, tz="UTC")]
    got = {k: v for k, v in got.items() if k >= pd.Timestamp(lo, tz="UTC")}
    same = diff = 0
    bad = []
    for o in ref.itertuples():
        g = got.pop(o.valid_from, None)
        x = expected(o)
        ok = g is not None and g[0] == x[0] and g[1] == x[1] and all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(g[2:5], x[2:]))
        ok = ok and math.isclose(g[5], float(o.entry_price), abs_tol=1e-6)
        same += ok
        if not ok:
            diff += 1
            bad.append((o.valid_from, x, g))
    print(f"ZPORT C# check from {lo}: generator {len(ref)} orders; C# matches {same}, differs/missing {diff}, "
          f"C# extra {len(got)}")
    for b in bad[:10]:
        print("  ", b)
    for k in list(got)[:10]:
        print("   extra", k, got[k])
    ok = diff == 0 and not got
    print(f"\nVERDICT ZPORT C#: {'IDENTICAL (logic; NinjaTrader behaviour still needs the Sim run)' if ok else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
