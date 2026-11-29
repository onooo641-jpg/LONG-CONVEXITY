"""#529 order planner for Hyperliquid (DRY-RUN by default). Rules: docs/PREREG_BATCH_WK2_20261128.md (#529 = #389 + #522, one pot).

What it does each UTC day (run just after 00:00 UTC):
  1. reads the last 45 completed daily candles of every live Hyperliquid perp (public API, no key);
  2. computes the two registered bid levels per coin:
        #389: previous close x 0.85                                  -> exit at that day's close
        #522: previous close x (1 - clip(4 x sigma30, 5%, 30%))      -> exit at the NEXT day's close
     (sigma30 = std of the 30 daily returns up to the previous close; coin must have >= 32 bars and be >= 30 days old)
  3. order set per coin, so that live behaviour matches the backtest's "a coin-day where both fill counts as #522":
        if level522 >= level389: one bid at level522 (#522 only; a #389 fill could not happen without #522 filling first)
        else:                    bids at level389 (#389) and at level522 (#522); if the #522 bid fills, every position in that
                                 coin that day exits at the next close (documented deviation: double size on deep crash days)
  4. size per bid = min($1,500, 1% of the PREVIOUS day's USD volume) (no look-ahead), post-only (ALO) limit orders.
  5. writes the plan to wick529_plan_<day>.csv and prints a summary.

Pot control: Hyperliquid does not reserve margin for resting orders (S2d, docs/jx_runs/s2d_margin_20261128.txt); fills beyond margin are
rejected. Run the account at a leverage where equity x leverage = the intended pot (e.g. $15,000 equity at 1x for a $15,000 pot).

LIVE mode is NOT used by this repo: `--live` requires the owner's own API wallet key in HL_SECRET_KEY and HL_ACCOUNT on the owner's own
machine, and the hyperliquid-python-sdk package. Never commit keys. Going live is Jx's decision after the forward test (N10, to 2027-01-26).

    uv run python tools/wick529/planner.py                 # dry run for today
    uv run python tools/wick529/planner.py --day 2026-12-05
"""
from __future__ import annotations

import argparse
import json
import math
import os
import time
import urllib.request
from pathlib import Path

HL_INFO = "https://api.hyperliquid.xyz/info"
CAP_USD, VOL_SHARE, X389 = 1500.0, 0.01, 0.15
CLIP_LO, CLIP_HI, K = 0.05, 0.30, 4.0
DAY_MS = 86_400_000


def _post(body, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(HL_INFO, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except Exception:  # noqa: BLE001
            time.sleep(2 * (k + 1))
    return None


def levels(bars):
    """bars: list of (t_ms, o, h, l, c, v_base) for COMPLETED days, oldest first. Returns dict or None (rule inputs for the next day)."""
    if len(bars) < 32:
        return None
    closes = [b[4] for b in bars]
    rets = [closes[i] / closes[i - 1] - 1 for i in range(1, len(closes))]
    last30 = rets[-30:]
    mu = sum(last30) / 30
    sig = math.sqrt(sum((x - mu) ** 2 for x in last30) / 29)
    prev = closes[-1]
    x = min(max(K * sig, CLIP_LO), CLIP_HI)
    usdvol_prev = bars[-1][5] * bars[-1][4]
    return {"prev_close": prev, "sigma30": sig, "x522": x, "level522": prev * (1 - x), "level389": prev * (1 - X389),
            "size_usd": min(CAP_USD, VOL_SHARE * usdvol_prev)}


def plan_for(coin, bars, sz_decimals=None):
    lv = levels(bars)
    if lv is None or lv["size_usd"] <= 0:
        return []
    out = [{"coin": coin, "rule": "522", "limit_px": lv["level522"], "size_usd": lv["size_usd"], "exit": "next day's close", **lv}]
    if lv["level522"] < lv["level389"]:
        out.append({"coin": coin, "rule": "389", "limit_px": lv["level389"], "size_usd": lv["size_usd"],
                    "exit": "this day's close (next day's close if the #522 bid also fills)", **lv})
    for o in out:
        o["size_coin"] = round(o["size_usd"] / o["limit_px"], sz_decimals) if sz_decimals is not None else o["size_usd"] / o["limit_px"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", help="UTC day to plan (default: today)")
    ap.add_argument("--out", default=".")
    ap.add_argument("--live", action="store_true", help="place orders with the owner's key (owner's machine only)")
    a = ap.parse_args()
    day0 = int(time.time() // 86400 * 86400 * 1000) if not a.day else int(time.mktime(time.strptime(a.day, "%Y-%m-%d")) - time.timezone) * 1000
    meta = _post({"type": "meta"}) or {}
    uni = [u for u in meta.get("universe", []) if not u.get("isDelisted")]
    rows = []
    for u in uni:
        k = _post({"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1d", "startTime": day0 - 46 * DAY_MS, "endTime": day0 - 1}}) or []
        bars = [(int(b["t"]), float(b["o"]), float(b["h"]), float(b["l"]), float(b["c"]), float(b["v"])) for b in k if int(b["t"]) < day0]
        if bars and bars[0][0] > day0 - 31 * DAY_MS:  # listed < 30 days before the planned day
            continue
        rows += plan_for(u["name"], bars, u.get("szDecimals"))
        time.sleep(0.2)
    day_s = time.strftime("%Y-%m-%d", time.gmtime(day0 / 1000))
    p = Path(a.out) / f"wick529_plan_{day_s}.csv"
    cols = ["coin", "rule", "limit_px", "size_usd", "size_coin", "exit", "prev_close", "sigma30", "x522", "level522", "level389"]
    with open(p, "w") as f:
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(r[c]) for c in cols) + "\n")
    tot = sum(r["size_usd"] for r in rows)
    print(f"{day_s}: {len(rows)} resting bids on {len({r['coin'] for r in rows})} perps, total resting notional ${tot:,.0f} -> {p}")
    if a.live:
        key, acct = os.environ.get("HL_SECRET_KEY"), os.environ.get("HL_ACCOUNT")
        if not key or not acct:
            raise SystemExit("--live needs HL_SECRET_KEY and HL_ACCOUNT in the environment (owner's machine only)")
        raise SystemExit("live order placement is intentionally not implemented until the forward test (N10) passes "
                         "and Jx approves; see docs/PREREG_UNCHARTED_20261125.md S2c")


if __name__ == "__main__":
    main()
