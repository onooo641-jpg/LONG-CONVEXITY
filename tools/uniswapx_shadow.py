"""#820 UniswapX shadow quoter (docs/PREREG_820_UNISWAPX_SHADOW_20261201.md). Read-only, public APIs, no keys, nothing sent.

Polls Arbitrum open orders every 0.5 s. For each new order: one immediate multi-source quote (the shadow quote at creation).
When the order leaves the open list: one post-fill quote (execution check). Then the settled amounts from the orders API.

    python3 tools/uniswapx_shadow.py --hours 5.5 --dir data/uniswapx_shadow
    python3 tools/uniswapx_shadow.py --summarize --dir data/uniswapx_shadow
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uniswapx_bench as B  # noqa: E402

P = B.P
MARGINS = (1, 3, 5, 10)
ZERO = "0x0000000000000000000000000000000000000000"


def run(hours):
    end_at = time.time() + hours * 3600
    B.warm()
    tracked, gone = {}, {}
    B.log({"event": "start", "hours": hours, "poll_s": 0.5})
    last_sum = 0.0
    while time.time() < end_at:
        t0 = time.time()
        d = P.get(f"{P.UX}?{urllib.parse.urlencode({'orderStatus': 'open', 'chainId': P.CHAIN, 'limit': 50})}")
        open_now = {o["orderHash"]: o for o in (d.get("orders") or []) if o.get("orderHash")}
        for h, o in open_now.items():
            if h not in tracked:
                legs = P.order_legs(o)
                tracked[h] = legs
                B.log({"event": "new", "hash": h, "legs": [str(x) for x in legs] if legs else None, "exclusive": P.excl(o)})
                if legs:
                    B.log({"event": "q0", "hash": h, "src": B.quote_all(legs[0], legs[2], legs[1])})
        for h in list(tracked):
            if h not in open_now and h not in gone:
                gone[h] = time.time()
                legs = tracked[h]
                if legs:
                    B.log({"event": "qpost", "hash": h, "src": B.quote_all(legs[0], legs[2], legs[1])})
        for h in list(gone):
            rec = P.fetch_fill(h) if time.time() - gone[h] > 20 else None
            if rec and rec.get("orderStatus") in ("filled", "expired", "cancelled", "error", "insufficient-funds"):
                B.log({"event": "final", "hash": h, "status": rec.get("orderStatus"), "fillTimestamp": rec.get("fillTimestamp"),
                       "settledAmounts": rec.get("settledAmounts")})
                gone.pop(h)
                tracked.pop(h, None)
            elif time.time() - gone[h] > 1800:
                B.log({"event": "final", "hash": h, "status": "unknown"})
                gone.pop(h)
                tracked.pop(h, None)
        if not open_now and int(time.time()) % 30 < 1:
            B.warm()
        if time.time() - last_sum > 900:
            summarize(quiet=False)
            last_sum = time.time()
        time.sleep(max(0.0, 0.5 - (time.time() - t0)))
    B.log({"event": "stop"})
    summarize(quiet=False)


def best_net(src, upu, budget=True):
    """Best output net of gas (output units) among sources; within BUDGET_MS if budget; plus that source's latency."""
    best = None
    for k, r in (src or {}).items():
        if not r.get("out") or r.get("ms") is None or (budget and r["ms"] > B.BUDGET_MS):
            continue
        gas_units = (r.get("gas_usd") or 0.0) / upu if upu else 0.0
        net = r["out"] - gas_units
        if best is None or net > best[0]:
            best = (net, r["ms"], k)
    return best


def evaluate(rows):
    """rows: per order dict(exclusive, q0, qpost, settled_out, upu). Returns per-margin stats (pure, unit-tested)."""
    out = {}
    lat = [r["q0"][1] for r in rows if r.get("q0")]
    for m in MARGINS:
        wins, profit = 0, []
        n = 0
        for r in rows:
            if not r.get("q0") or r.get("settled_out") is None:
                continue
            n += 1
            quote = r["q0"][0] * (1 - m / 10_000)
            if quote >= r["settled_out"]:
                wins += 1
                post = r["qpost"][0] if r.get("qpost") else None
                if post is not None:
                    profit.append((post - quote) / r["settled_out"])
        out[m] = {"orders": n, "wins": wins, "share": wins / n if n else 0.0,
                  "mean_profit_bps": (sum(profit) / len(profit) * 1e4) if profit else None, "n_profit": len(profit)}
    return out, sorted(lat)


def load_rows():
    ev = [json.loads(x) for x in open(B.LOG)] if Path(B.LOG).exists() else []
    by = {}
    for e in ev:
        h = e.get("hash")
        if not h:
            continue
        r = by.setdefault(h, {})
        if e["event"] == "new":
            r["legs"], r["exclusive"] = e.get("legs"), e.get("exclusive")
        elif e["event"] in ("q0", "qpost"):
            r[e["event"] + "_raw"] = e.get("src")
        elif e["event"] == "final":
            r["status"], r["settled"] = e.get("status"), e.get("settledAmounts")
    rows = []
    for h, r in by.items():
        if r.get("status") != "filled" or not r.get("legs") or not r.get("settled"):
            continue
        if not r.get("exclusive") or r["exclusive"] == ZERO:
            continue  # RFQ-won orders only
        k = (r.get("q0_raw") or {}).get("kyber") or {}
        upu = (k.get("out_usd") / k["out"]) if k.get("out_usd") and k.get("out") else None
        try:
            settled_out = float(sum(int(s["amountOut"]) for s in r["settled"]))
        except Exception:  # noqa: BLE001
            continue
        rows.append({"exclusive": r["exclusive"], "q0": best_net(r.get("q0_raw"), upu, True),
                     "qpost": best_net(r.get("qpost_raw"), upu, False), "settled_out": settled_out, "upu": upu})
    return rows


def summarize(quiet=True):
    rows = load_rows()
    stats, lat = evaluate(rows)
    p95 = lat[int(0.95 * (len(lat) - 1))] if lat else None
    lines = [f"#820 UniswapX shadow quoter (Arbitrum) - {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC",
             f"RFQ-won filled orders with a budget quote: {stats[3]['orders']}; quote latency p95 {p95} ms"]
    for m, s in stats.items():
        mp = "n/a" if s["mean_profit_bps"] is None else f"{s['mean_profit_bps']:+.2f} bps"
        lines.append(f"   margin {m:>2} bps: shadow wins {s['wins']} ({s['share']:.1%}); mean profit if won (post-fill re-quote) {mp} "
                     f"over {s['n_profit']}")
    s3 = stats[3]
    if s3["orders"] < 150:
        v = f"not final ({s3['orders']} < 150 orders)"
    else:
        go = s3["share"] >= 0.20 and s3["n_profit"] >= 30 and (s3["mean_profit_bps"] or -1) > 0 and p95 is not None and p95 <= 350
        v = "GO (stage 1: application)" if go else "STOP"
    lines.append(f"VERDICT {v}")
    Path(B.LOG).with_name("uniswapx_shadow_summary.txt").write_text("\n".join(lines) + "\n")
    if not quiet:
        print("\n".join(lines), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=0.25)
    ap.add_argument("--dir", default="data/uniswapx_shadow")
    ap.add_argument("--summarize", action="store_true")
    a = ap.parse_args()
    B.set_dir(a.dir)
    if a.summarize:
        summarize(quiet=False)
    else:
        run(a.hours)


if __name__ == "__main__":
    main()
