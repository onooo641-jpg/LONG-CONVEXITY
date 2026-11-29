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
    uv run python tools/wick529/planner.py --pot 30000 --paradex --newlistings   # bigger pot + #636 and #683 add-ons
    uv run python tools/wick529/planner.py --no-hyperliquid --dydx --paradex      # venues not on the SC Malaysia alert list only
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
PARADEX = "https://api.prod.paradex.trade/v1"
DYDX = "https://indexer.dydx.trade/v4"
CAP_USD, VOL_SHARE, X389 = 1500.0, 0.01, 0.15
X683 = 0.08  # #683: bid at the previous HOUR's close x 0.92 during a new perp's first 72 hours, exit at that hour's close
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
            "size_usd": min(CAP_USD, VOL_SHARE * usdvol_prev), "usdvol_prev": usdvol_prev}


def plan_636(coin, bars):
    """#636 (#520 rule on Paradex, zero fees): one bid at level522's distance (4 sigma30 clipped 5-30%), exit at THIS day's close."""
    lv = levels(bars)
    if lv is None or lv["size_usd"] <= 0:
        return []
    return [{"coin": coin, "rule": "636", "limit_px": lv["level522"], "size_usd": lv["size_usd"], "exit": "this day's close",
             "size_coin": lv["size_usd"] / lv["level522"], **lv}]


def plan_683(coin, hour_bars, listed_ms, now_ms):
    """#683: new perp (first 72 h after its first bar): bid at the last completed hour's close x 0.92 for the coming hour; exit at that
    hour's close. hour_bars: completed hourly (t_ms, o, h, l, c, v_base), oldest first."""
    if not hour_bars or now_ms >= listed_ms + 72 * 3_600_000:
        return []
    last = hour_bars[-1]
    usd = last[5] * last[4]
    if not (last[2] > last[3] and usd >= 20_000):
        return []
    size = min(CAP_USD, VOL_SHARE * usd)
    return [{"coin": coin, "rule": "683", "limit_px": last[4] * (1 - X683), "size_usd": size, "exit": "this hour's close",
             "size_coin": size / (last[4] * (1 - X683)), "prev_close": last[4]}]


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


def _get(url, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=30) as r:
                return json.loads(r.read())
        except Exception:  # noqa: BLE001
            time.sleep(2 * (k + 1))
    return None


def plan_paradex(day0):
    """#636 bids for every Paradex perp: daily bars built from hourly klines (open first, high max, low min, close last; volume is USD)."""
    mk = (_get(f"{PARADEX}/markets") or {}).get("results", [])
    rows = []
    for m in [x["symbol"] for x in mk if str(x.get("asset_kind")) == "PERP"]:
        k = (_get(f"{PARADEX}/markets/klines?symbol={m}&resolution=60&start_at={day0 - 46 * DAY_MS}&end_at={day0 - 1}") or {}).get("results", [])
        days = {}
        for t, o, h, lo, c, v in [x[:6] for x in k if isinstance(x, list) and len(x) >= 6]:
            d = int(t) // DAY_MS * DAY_MS
            b = days.setdefault(d, [d, float(o), float(h), float(lo), float(c), 0.0])
            b[2], b[3], b[4] = max(b[2], float(h)), min(b[3], float(lo)), float(c)
            b[5] += float(v) / max(float(c), 1e-12)  # stored volume is USD; convert to base so levels() can multiply back by close
        bars = [tuple(days[d]) for d in sorted(days) if d < day0]
        rows += [dict(r, venue="paradex") for r in plan_636(m, bars)]
        time.sleep(0.2)
    return rows


def plan_dydx(day0):
    """#529 bids (same rule as Hyperliquid) on every dYdX perpetual, from the indexer's 1DAY candles (usdVolume is USD)."""
    import urllib.parse as up
    mk = ((_get(f"{DYDX}/perpetualMarkets") or {}).get("markets") or {})
    rows = []
    for tk in mk:
        c = (_get(f"{DYDX}/candles/perpetualMarkets/{up.quote(tk, safe='-')}?resolution=1DAY&limit=46") or {}).get("candles", [])
        bars = []
        for x in c:
            t = int(time.mktime(time.strptime(x["startedAt"][:10], "%Y-%m-%d")) - time.timezone) * 1000
            if t < day0:
                cl = float(x["close"])
                bars.append((t, float(x["open"]), float(x["high"]), float(x["low"]), cl, float(x.get("usdVolume") or 0) / max(cl, 1e-12)))
        bars.sort()
        if bars and bars[0][0] > day0 - 31 * DAY_MS:
            continue
        rows += [dict(r, venue="dydx") for r in plan_for(tk, bars)]
        time.sleep(0.2)
    return rows


MIN_ORDER_USD = 10.0   # Hyperliquid minimum order value; applied to dYdX too (R12)
DYDX_MAX_ORDERS = 100  # dYdX stateful open-order limit for one subaccount with $10K-$100K net collateral (R12, docs/PREREG_BATCH_R12_20261129.md)


def cap_orders(rows, k):
    """R12: keep whole coins in descending previous-day USD volume while the total order count stays <= k; drop orders < $10."""
    rows = [r for r in rows if r["size_usd"] >= MIN_ORDER_USD]
    by = {}
    for r in rows:
        by.setdefault(r["coin"], []).append(r)
    out, n = [], 0
    for coin in sorted(by, key=lambda c: -by[c][0].get("usdvol_prev", 0.0)):
        if n + len(by[coin]) > k:
            break
        out += by[coin]
        n += len(by[coin])
    return out


def plan_hl_newlistings(uni):
    now = int(time.time() * 1000)
    rows = []
    for u in uni:
        k = _post({"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1h", "startTime": now - 80 * 3_600_000, "endTime": now}}) or []
        hb = [(int(b["t"]), float(b["o"]), float(b["h"]), float(b["l"]), float(b["c"]), float(b["v"])) for b in k]
        hb = [b for b in hb if b[0] + 3_600_000 <= now]
        if not hb or hb[0][0] < now - 74 * 3_600_000:  # older than 72 h (or listed before the window): not new
            continue
        rows += plan_683(u["name"], hb, hb[0][0], now)
        time.sleep(0.2)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", help="UTC day to plan (default: today)")
    ap.add_argument("--out", default=".")
    ap.add_argument("--live", action="store_true", help="place orders with the owner's key (owner's machine only)")
    ap.add_argument("--pot", type=float, default=15000.0, help="pot size; per-fill cap defaults to pot / 10")
    ap.add_argument("--cap", type=float, default=None)
    ap.add_argument("--paradex", action="store_true", help="also plan #636 bids on Paradex (daily bars built from hourly klines)")
    ap.add_argument("--newlistings", action="store_true", help="plan #683 hourly bids for Hyperliquid perps listed < 72 h ago")
    ap.add_argument("--dydx", action="store_true", help="also plan #529 bids on dYdX (not on the SC Malaysia alert list)")
    ap.add_argument("--dydx-max-orders", type=int, default=DYDX_MAX_ORDERS,
                    help="dYdX stateful open-order limit for the subaccount's equity tier (100 at $10K-$100K net collateral)")
    ap.add_argument("--no-hyperliquid", action="store_true", help="skip Hyperliquid (e.g. if access is restricted)")
    a = ap.parse_args()
    global CAP_USD
    CAP_USD = a.cap if a.cap else a.pot / 10
    day0 = int(time.time() // 86400 * 86400 * 1000) if not a.day else int(time.mktime(time.strptime(a.day, "%Y-%m-%d")) - time.timezone) * 1000
    meta = {} if a.no_hyperliquid else (_post({"type": "meta"}) or {})
    uni = [u for u in meta.get("universe", []) if not u.get("isDelisted")]
    rows = []
    for u in uni:
        k = _post({"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1d", "startTime": day0 - 46 * DAY_MS, "endTime": day0 - 1}}) or []
        bars = [(int(b["t"]), float(b["o"]), float(b["h"]), float(b["l"]), float(b["c"]), float(b["v"])) for b in k if int(b["t"]) < day0]
        if bars and bars[0][0] > day0 - 31 * DAY_MS:  # listed < 30 days before the planned day
            continue
        rows += [r for r in plan_for(u["name"], bars, u.get("szDecimals")) if r["size_usd"] >= MIN_ORDER_USD]
        time.sleep(0.2)
    if a.paradex:
        rows += plan_paradex(day0)
    if a.dydx:
        rows += cap_orders(plan_dydx(day0), a.dydx_max_orders)
    if a.newlistings:
        rows += plan_hl_newlistings(uni)
    day_s = time.strftime("%Y-%m-%d", time.gmtime(day0 / 1000))
    p = Path(a.out) / f"wick529_plan_{day_s}.csv"
    cols = ["venue", "coin", "rule", "limit_px", "size_usd", "size_coin", "exit", "prev_close", "sigma30", "x522", "level522", "level389"]
    with open(p, "w") as f:
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(r.get(c, "hyperliquid" if c == "venue" else "")) for c in cols) + "\n")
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
