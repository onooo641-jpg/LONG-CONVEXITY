"""CFD opening-drive forward paper log (docs/PREREG_CFDFWD_20261218.md).

Each weekday after the close: fetch NQ 1-minute bars (Yahoo NQ=F, last 7 days) and 5-minute bars (last 60 days, for the
20-day median 09:30-16:00 range), build each finished session's trade with the same code as the backtest
(`cfdbest.family_setups` for the entry, `cfdimprove.leg` for the exit), and append one row per rule to
data/forward/cfd_log.csv. Paper only: nothing is sent anywhere. A date already logged is skipped.

Rules logged (CFDIMPROVE settings, stop = 0.125 x median range of the 20 previous sessions, target 8 x stop):
  OD575 plain  - Finotive 1-Phase / Pro, Hola, FundingPips, FunderPro
  OD575 H2     - WSFunded Ultra (no exit in the first minute)
  OD590 H2     - Funded Squad 1-Step Lite

    uv run python scripts/forward_cfd.py
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.cfdbest_20261217 as B  # noqa: E402
import scripts.cfdimprove_20261217 as CI  # noqa: E402
from ict import data as D  # noqa: E402

NY = "America/New_York"
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval={iv}&range={rg}"
LOG = Path(__file__).resolve().parent.parent / "data" / "forward" / "cfd_log.csv"
RULES = (("OD", 575, False), ("OD", 575, True), ("OD", 590, True))
F, K = 0.125, 8
COLS = ["date", "rule", "hold", "side", "entry", "stop_pts", "stop", "target", "exit_kind", "exit_ts_ny", "pts", "R",
        "med20", "range_days"]


def yahoo(iv: str, rg: str, sym: str = "NQ=F") -> pd.DataFrame:
    req = urllib.request.Request(URL.format(sym=sym, iv=iv, rg=rg), headers={"User-Agent": "Mozilla/5.0 (research script)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.loads(r.read().decode())["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    f = pd.DataFrame({c: q[c] for c in ("open", "high", "low", "close")})
    f["ts"] = pd.to_datetime(res["timestamp"], unit="s", utc=True)
    f = f.dropna(subset=["open", "high", "low", "close"])
    return f[["ts", "open", "high", "low", "close"]].sort_values("ts").drop_duplicates("ts").reset_index(drop=True)


def rth_ranges(bars: pd.DataFrame) -> pd.Series:
    """trading day -> 09:30-15:55 high - low (bars stamped 09:30..15:55 New York)."""
    t = D.add_time_columns(bars)
    t = t[(t.minutes_from_midnight >= 570) & (t.minutes_from_midnight <= 955)]
    g = t.groupby("trading_date")
    return (g.high.max() - g.low.min()).sort_index()


def prior_median(rng: pd.Series) -> dict:
    med = rng.rolling(20, min_periods=20).median().shift(1)
    return {pd.Timestamp(k): v for k, v in med.items()}


def trades(b1: pd.DataFrame, M: dict, days: set) -> list[dict]:
    """Same entry and exit code as the backtest; b1 = 1-minute bars with time columns."""
    b1 = b1.reset_index(drop=True)
    st, arrs, _ = B.family_setups(b1)
    rows = []
    for fam, T, h2 in RULES:
        for s in st.get((fam, T), []):
            day = pd.Timestamp(s["day"])
            if str(day.date()) not in days:
                continue
            m = M.get(day, np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = F * m
            CI.EMERG = float("inf")
            g = CI.leg(arrs, s["e"], s["last"], s["px"], s["drive"], S, K, h2)
            ex = pd.Timestamp(arrs[3][g["x"]]).tz_localize("UTC").tz_convert(NY)
            d = s["drive"]
            rows.append(dict(date=str(day.date()), rule=f"{fam}{T}", hold="H2" if h2 else "plain",
                             side="buy" if d > 0 else "sell", entry=round(s["px"], 2), stop_pts=round(S, 2),
                             stop=round(s["px"] - d * S, 2), target=round(s["px"] + d * K * S, 2), exit_kind=g["kind"],
                             exit_ts_ny=ex.strftime("%H:%M"), pts=round(g["pts"], 2), R=round(g["pts"] / S, 3),
                             med20=round(m, 2), range_days=20))
    return rows


def main() -> None:
    b1 = D.add_time_columns(yahoo("1m", "7d"))
    b5 = yahoo("5m", "60d")
    now = pd.Timestamp.now(tz=NY)
    done = set()
    for d in sorted(b1["trading_date"].unique()):
        n = ((b1.trading_date == d) & (b1.minutes_from_midnight >= 570) & (b1.minutes_from_midnight <= 955)).sum()
        if now >= pd.Timestamp(f"{d} 16:05", tz=NY) and n >= 300:
            done.add(str(d))
    rng = rth_ranges(b5)
    r1 = rth_ranges(b1)                      # 1-minute ranges replace 5-minute ones where both exist
    for k, v in r1.items():
        if str(k) in done:
            rng[k] = v
    rng = rng.sort_index()
    M = prior_median(rng)
    old = pd.read_csv(LOG) if LOG.exists() else pd.DataFrame(columns=COLS)
    new = [r for r in trades(b1, M, done - set(old["date"].astype(str)))]
    if not new:
        print(f"forward_cfd: nothing new (sessions seen {sorted(done)})")
        return
    out = pd.concat([old, pd.DataFrame(new, columns=COLS)], ignore_index=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(LOG, index=False)
    for r in new:
        print(f"forward_cfd {r['date']} {r['rule']} {r['hold']:5s} {r['side']:4s} entry {r['entry']} stop {r['stop_pts']} pts"
              f" -> {r['exit_kind']} {r['exit_ts_ny']} {r['R']:+.2f}R")


if __name__ == "__main__":
    main()
