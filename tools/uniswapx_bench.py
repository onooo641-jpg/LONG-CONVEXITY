"""#371 Stage 6: multi-source UniswapX quoter benchmark on Arbitrum (docs/PREREG_UNISWAPX_BENCH_20261129.md). Read-only, no keys.

Every 2 s, for each open Arbitrum UniswapX order, asks KyberSwap, Odos, ParaSwap and OpenOcean in parallel how much output the order's
input buys now, timing each answer. "Budget quote" = best output net of gas among sources that answered within 350 ms. When the order
fills, the last quotes before the fill are compared with what the winning quoter delivered.

    python3 tools/uniswapx_bench.py --hours 0.25 --dir data/uniswapx_bench_smoke
    python3 tools/uniswapx_bench.py --summarize --dir data/uniswapx_bench
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uniswapx_paper_filler as P  # noqa: E402

BUDGET_MS = 350.0
EEEE = "0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE"
LOG = Path("uniswapx_bench_log.jsonl")
SUMMARY = Path("uniswapx_bench_summary.txt")
_DEC = {P.NATIVE_UX: 18}
POOL = cf.ThreadPoolExecutor(max_workers=16)


def set_dir(d):
    global LOG, SUMMARY
    p = Path(d)
    p.mkdir(parents=True, exist_ok=True)
    LOG, SUMMARY = p / "uniswapx_bench_log.jsonl", p / "uniswapx_bench_summary.txt"


def log(event):
    event["ts"] = round(time.time(), 3)
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(event) + "\n")


try:  # persistent connections (keep-alive) when requests is available; plain urllib otherwise
    import requests as _rq
    _SESS = _rq.Session()
    _SESS.mount("https://", _rq.adapters.HTTPAdapter(pool_connections=16, pool_maxsize=32))
except Exception:  # noqa: BLE001
    _SESS = None


def _http(url, body=None, timeout=3.0):
    data = json.dumps(body).encode() if body is not None else None
    h = {"User-Agent": "Mozilla/5.0 (uniswapx-bench; read-only research)", "Accept": "application/json"}
    if _SESS is not None:
        try:
            r = _SESS.post(url, json=body, headers=h, timeout=timeout) if body is not None else _SESS.get(url, headers=h, timeout=timeout)
            if r.status_code >= 400:
                return {"_error": f"HTTP {r.status_code} {r.text[:160]}"}
            return r.json()
        except Exception as e:  # noqa: BLE001
            return {"_error": f"{type(e).__name__}: {str(e)[:120]}"}
    if data:
        h["Content-Type"] = "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            msg = e.read().decode()[:160]
        except Exception:  # noqa: BLE001
            msg = ""
        return {"_error": f"HTTP {e.code} {msg}"}
    except Exception as e:  # noqa: BLE001
        return {"_error": f"{type(e).__name__}: {str(e)[:120]}"}


def decimals(tok):
    t = tok.lower()
    if t in _DEC:
        return _DEC[t]
    body = {"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": tok, "data": "0x313ce567"}, "latest"]}
    for url in P.RPCS:
        d = _http(url, body, 10)
        r = (d or {}).get("result")
        if isinstance(r, str) and r.startswith("0x") and len(r) > 2:
            _DEC[t] = int(r, 16)
            return _DEC[t]
    return None


def nat(tok, native):
    return native if tok.lower() == P.NATIVE_UX else tok


def q_kyber(tin, tout, amt):
    q = urllib.parse.urlencode({"tokenIn": nat(tin, EEEE), "tokenOut": nat(tout, EEEE), "amountIn": str(amt), "gasInclude": "true"})
    d = _http(f"{P.KYBER}?{q}")
    rs = ((d or {}).get("data") or {}).get("routeSummary") or {}
    if not rs.get("amountOut"):
        return {"error": d.get("_error") or "no route"}
    return {"out": int(rs["amountOut"]), "gas_usd": float(rs.get("gasUsd") or 0), "out_usd": float(rs.get("amountOutUsd") or 0),
            "gas_units": float(rs.get("gas") or 0)}


def q_odos(tin, tout, amt):
    body = {"chainId": P.CHAIN, "inputTokens": [{"tokenAddress": nat(tin, P.NATIVE_UX), "amount": str(amt)}],
            "outputTokens": [{"tokenAddress": nat(tout, P.NATIVE_UX), "proportion": 1}], "slippageLimitPercent": 0.5, "compact": True}
    d = _http("https://api.odos.xyz/sor/quote/v3", body)
    if not (d or {}).get("outAmounts"):
        d = _http("https://api.odos.xyz/sor/quote/v2", body)
    outs = (d or {}).get("outAmounts") or []
    if not outs:
        return {"error": d.get("_error") or "no route"}
    return {"out": int(outs[0]), "gas_usd": float(d.get("gasEstimateValue") or 0)}


def q_paraswap(tin, tout, amt):
    di, do = decimals(tin), decimals(tout)
    if di is None or do is None:
        return {"error": "decimals"}
    q = urllib.parse.urlencode({"srcToken": nat(tin, EEEE), "destToken": nat(tout, EEEE), "amount": str(amt), "srcDecimals": di,
                                "destDecimals": do, "side": "SELL", "network": P.CHAIN, "version": "6.2"})
    d = _http(f"https://api.paraswap.io/prices/?{q}")
    pr = (d or {}).get("priceRoute") or {}
    if not pr.get("destAmount"):
        return {"error": d.get("_error") or d.get("error") or "no route"}
    return {"out": int(pr["destAmount"]), "gas_usd": float(pr.get("gasCostUSD") or 0)}


def q_openocean(tin, tout, amt):
    q = urllib.parse.urlencode({"inTokenAddress": nat(tin, EEEE), "outTokenAddress": nat(tout, EEEE), "amountDecimals": str(amt),
                                "gasPriceDecimals": "10000000", "slippage": "1"})
    d = _http(f"https://open-api.openocean.finance/v4/{P.CHAIN}/quote?{q}")
    x = (d or {}).get("data") or {}
    if not isinstance(x, dict) or not x.get("outAmount"):
        return {"error": d.get("_error") or str(d.get("error") or d.get("code") or "no route")[:120]}
    return {"out": int(x["outAmount"]), "gas_units": float(x.get("estimatedGas") or 0)}


SOURCES = {"kyber": q_kyber, "odos": q_odos, "paraswap": q_paraswap, "openocean": q_openocean}


def quote_all(tin, tout, amt):
    t0 = time.perf_counter()

    def timed(fn):
        r = fn(tin, tout, amt)
        r["ms"] = round((time.perf_counter() - t0) * 1000, 1)
        return r

    futs = {k: POOL.submit(timed, fn) for k, fn in SOURCES.items()}
    out = {}
    for k, f in futs.items():
        try:
            out[k] = f.result(timeout=5)
        except Exception as e:  # noqa: BLE001
            out[k] = {"error": type(e).__name__, "ms": None}
    k = out.get("kyber") or {}
    oo = out.get("openocean") or {}
    if oo.get("out") and k.get("gas_units") and oo.get("gas_units") is not None:
        oo["gas_usd"] = k["gas_usd"] * oo["gas_units"] / k["gas_units"]
    return out


def warm():
    """Open the keep-alive connections before measuring (WETH -> USDC on Arbitrum)."""
    weth, usdc = "0x82aF49447D8a07e3bd95BD0d56f35241523fBab1", "0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
    for _ in range(2):
        quote_all(weth, usdc, 10 ** 17)


def run(hours):
    end_at = time.time() + hours * 3600
    warm()
    tracked, gone, last_sum = {}, {}, 0.0
    log({"event": "start", "hours": hours})
    while time.time() < end_at:
        t0 = time.time()
        d = P.get(f"{P.UX}?{urllib.parse.urlencode({'orderStatus': 'open', 'chainId': P.CHAIN, 'limit': 50})}")
        open_now = {o["orderHash"]: o for o in (d.get("orders") or []) if o.get("orderHash")}
        for h, o in open_now.items():
            if h not in tracked:
                legs = P.order_legs(o)
                tracked[h] = legs
                log({"event": "new", "hash": h, "legs": [str(x) for x in legs] if legs else None, "exclusive": P.excl(o)})
            legs = tracked[h]
            if legs:
                log({"event": "mquote", "hash": h, "src": quote_all(legs[0], legs[2], legs[1])})
        for h in list(tracked):
            if h not in open_now and h not in gone:
                gone[h] = time.time()
        for h in list(gone):
            rec = P.fetch_fill(h) if time.time() - gone[h] > 20 else None
            if rec and rec.get("orderStatus") in ("filled", "expired", "cancelled", "error", "insufficient-funds"):
                log({"event": "final", "hash": h, "status": rec.get("orderStatus"), "fillTimestamp": rec.get("fillTimestamp"),
                     "settledAmounts": rec.get("settledAmounts")})
                gone.pop(h)
                tracked.pop(h, None)
            elif time.time() - gone[h] > 1800:
                log({"event": "final", "hash": h, "status": "unknown"})
                gone.pop(h)
                tracked.pop(h, None)
        if not open_now and int(time.time()) % 30 < 2:
            warm()  # keep connections alive between orders (not logged)
        if time.time() - last_sum > 600:
            summarize(quiet=False)
            last_sum = time.time()
        time.sleep(max(0.0, 2.0 - (time.time() - t0)))
    log({"event": "stop"})
    summarize(quiet=False)


def budget(src, upu):
    """Best (net_out, out, gas_usd, ms, source) among sources within BUDGET_MS; upu = USD per output unit."""
    best = None
    for k, r in src.items():
        if not r.get("out") or r.get("ms") is None or r["ms"] > BUDGET_MS:
            continue
        net = r["out"] - (r.get("gas_usd") or 0) / upu
        if best is None or net > best[0]:
            best = (net, r["out"], r.get("gas_usd") or 0, r["ms"], k)
    return best


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))] if xs else float("nan")


def summarize(quiet=True):
    if not LOG.exists():
        return None
    ev = [json.loads(x) for x in LOG.read_text(encoding="utf-8").splitlines() if x.strip()]
    hours, seg, last = 0.0, None, None
    for e in ev:
        if e["event"] == "start":
            seg = e["ts"]
        last = e["ts"]
        if e["event"] == "stop" and seg is not None:
            hours += (e["ts"] - seg) / 3600
            seg = None
    if seg is not None and last is not None:
        hours += (last - seg) / 3600
    legs, qs, fin = {}, {}, {}
    for e in ev:
        if e["event"] == "new" and e.get("legs"):
            legs[e["hash"]] = e["legs"]
        elif e["event"] == "mquote":
            qs.setdefault(e["hash"], []).append(e)
        elif e["event"] == "final" and e.get("status") == "filled":
            fin[e["hash"]] = e
    polls = [q for v in qs.values() for q in v]
    upu_last, lat, with_b, src_ok, src_err = {}, [], 0, {}, {}
    for q in polls:
        k = q["src"].get("kyber") or {}
        if k.get("out") and k.get("out_usd"):
            upu_last[q["hash"]] = k["out_usd"] / k["out"]
        for s, r in q["src"].items():
            (src_ok if r.get("out") else src_err).setdefault(s, []).append(r.get("ms") if r.get("out") else r.get("error"))
        upu = upu_last.get(q["hash"])
        b = budget(q["src"], upu) if upu else None
        if b:
            with_b += 1
            lat.append(b[3])
    rows = []
    for h, f in fin.items():
        lg, qq = legs.get(h), qs.get(h)
        if not lg or not qq:
            continue
        out_tok = lg[2].lower()
        settled = sum(int(s.get("amountOut") or 0) for s in (f.get("settledAmounts") or []) if str(s.get("tokenOut", "")).lower() == out_tok)
        ft = f.get("fillTimestamp")
        pre = [q for q in qq if ft is None or q["ts"] <= float(ft) + 2] or qq
        upu = None
        for q in pre:
            k = q["src"].get("kyber") or {}
            if k.get("out") and k.get("out_usd"):
                upu = k["out_usd"] / k["out"]
        if settled <= 0 or not upu:
            continue
        kq = next((q["src"]["kyber"] for q in reversed(pre) if (q["src"].get("kyber") or {}).get("out")), None)
        bq = next((b for b in (budget(q["src"], upu) for q in reversed(pre)) if b), None)
        r = {"vol": settled * upu}
        if kq:
            r["k_profit"] = (kq["out"] - settled) * upu - kq.get("gas_usd", 0) - P.FILL_OVERHEAD_USD
            r["k_bps"] = 1e4 * (kq["out"] - settled) / settled
        if bq:
            r["b_profit"] = (bq[1] - settled) * upu - bq[2] - P.FILL_OVERHEAD_USD
            r["b_bps"] = 1e4 * (bq[1] - settled) / settled
            r["b_src"] = bq[4]
        rows.append(r)
    n = len(rows)
    kc = [r for r in rows if r.get("k_profit", -1) > 0]
    bc = [r for r in rows if r.get("b_profit", -1) > 0]
    ks, bs = len(kc) / n if n else 0.0, len(bc) / n if n else 0.0
    cover = with_b / len(polls) if polls else 0.0
    p50, p95 = pct(lat, 0.5), pct(lat, 0.95)
    wins = {}
    for r in bc:
        wins[r["b_src"]] = wins.get(r["b_src"], 0) + 1
    ann = sum(r["b_profit"] for r in bc) * 365 * 24 / hours if hours > 0 else 0.0
    lat_ok = p95 <= 500 and cover >= 0.90
    if n < 150:
        verdict = f"not yet ({n} < 150 filled orders with a quote)"
    elif bs >= 0.60 and bs >= ks + 0.05 and lat_ok:
        verdict = "IMPROVED"
    elif lat_ok:
        verdict = "FAST, NOT BETTER"
    else:
        verdict = "FAIL"
    lines = [
        f"UniswapX multi-source quoter benchmark (Arbitrum) - written {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}",
        f"hours {hours:.2f}; orders seen {len(legs)}; filled {len(fin)}; filled with a quote {n}; polls {len(polls)}",
        f"competitive share: budget (best of sources <= {BUDGET_MS:.0f} ms) {bs:.1%} vs Kyber-only {ks:.1%}",
        f"median gap vs winner: budget {pct([r['b_bps'] for r in rows if 'b_bps' in r], 0.5):.1f} bps, "
        f"Kyber-only {pct([r['k_bps'] for r in rows if 'k_bps' in r], 0.5):.1f} bps",
        f"budget-quote latency p50 {p50:.0f} ms, p95 {p95:.0f} ms; polls with a budget quote {cover:.1%}",
        f"budget wins by source: {wins}",
        "per-source answers: " + "; ".join(f"{s} ok {len(src_ok.get(s, []))} (median {pct([x for x in src_ok.get(s, []) if x], 0.5):.0f} ms), "
                                           f"err {len(src_err.get(s, []))}" for s in SOURCES),
        "per-source first errors: " + "; ".join(f"{s}: {str((src_err.get(s) or ['-'])[0])[:80]}" for s in SOURCES),
        f"paper profit (budget, competitive orders) annualised ${ann:,.0f}/yr; volume measured ${sum(r['vol'] for r in rows):,.0f}",
        f"VERDICT {verdict}",
    ]
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if not quiet:
        print("\n".join(lines), flush=True)
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=0.25)
    ap.add_argument("--summarize", action="store_true")
    ap.add_argument("--dir", default="data/uniswapx_bench")
    a = ap.parse_args()
    set_dir(a.dir)
    if a.summarize:
        summarize(quiet=False)
        return
    run(a.hours)


if __name__ == "__main__":
    main()
