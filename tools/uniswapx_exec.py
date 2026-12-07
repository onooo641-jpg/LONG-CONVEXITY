"""#820c UniswapX shadow quoter scored on simulated swaps (docs/PREREG_820C_UNISWAPX_EXECUTABLE_20261207.md).

Read-only: builds each aggregator's swap transaction for a research address that holds nothing, and simulates it
with eth_call plus a state override (input balance + router allowance). Nothing is signed or sent; no keys.

    python3 tools/uniswapx_exec.py --hours 0.5 --dir data/uniswapx_exec_smoke
    python3 tools/uniswapx_exec.py --summarize --dir data/uniswapx_exec
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import statistics as S
import sys
import threading
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uniswapx_bench as B  # noqa: E402
import uniswapx_shadow as SH  # noqa: E402

P = B.P
MARGINS = SH.MARGINS
ZERO = SH.ZERO
EEEE = B.EEEE
SIM_POOL = cf.ThreadPoolExecutor(max_workers=6)
_LOCK = threading.Lock()
SUMMARY_NAME = "uniswapx_exec_summary.txt"


def keccak256(data: bytes) -> bytes:
    """Pure-Python Keccak-256 (Ethereum variant), same as scripts/fetch_uncharted.keccak256."""
    rc = [0x1, 0x8082, 0x800000000000808A, 0x8000000080008000, 0x808B, 0x80000001, 0x8000000080008081, 0x8000000000008009, 0x8A,
          0x88, 0x80008009, 0x8000000A, 0x8000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
          0x8000000000008002, 0x8000000000000080, 0x800A, 0x800000008000000A, 0x8000000080008081, 0x8000000000008080,
          0x80000001, 0x8000000080008008]
    rot = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
    m = (1 << 64) - 1

    def rol(x, n):
        return ((x << n) | (x >> (64 - n))) & m if n else x
    p = bytearray(data) + b"\x01"
    while len(p) % 136:
        p += b"\x00"
    p[-1] |= 0x80
    s = [[0] * 5 for _ in range(5)]
    for off in range(0, len(p), 136):
        for i in range(17):
            s[i % 5][i // 5] ^= int.from_bytes(p[off + 8 * i: off + 8 * i + 8], "little")
        for r in rc:
            c = [s[x][0] ^ s[x][1] ^ s[x][2] ^ s[x][3] ^ s[x][4] for x in range(5)]
            d = [c[(x - 1) % 5] ^ rol(c[(x + 1) % 5], 1) for x in range(5)]
            s = [[s[x][y] ^ d[x] for y in range(5)] for x in range(5)]
            b = [[0] * 5 for _ in range(5)]
            for x in range(5):
                for y in range(5):
                    b[y][(2 * x + 3 * y) % 5] = rol(s[x][y], rot[x][y])
            s = [[b[x][y] ^ ((~b[(x + 1) % 5][y]) & b[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
            s[0][0] ^= r
    return b"".join(s[i % 5][i // 5].to_bytes(8, "little") for i in range(4))


# Fixed research address with no key behind it (derived from a label), so it holds nothing on chain.
RESEARCH = "0x" + keccak256(b"LONG-CONVEXITY #820c research address (no key)")[-20:].hex()
ERC7201_ERC20 = 0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00   # OpenZeppelin v5 namespaced ERC20
SLOTS = list(range(101)) + [ERC7201_ERC20, ERC7201_ERC20 + 1]
BASE = 10 ** 36


def w32(x: int) -> bytes:
    return int(x).to_bytes(32, "big")


def a32(a: str) -> bytes:
    return bytes.fromhex(a[2:].lower().rjust(64, "0"))


def hx(b: bytes) -> str:
    return "0x" + b.hex()


def map_slot(key: bytes, slot: int, vyper: bool) -> bytes:
    return keccak256(w32(slot) + key if vyper else key + w32(slot))


def bal_slot(owner, slot, vyper):
    return map_slot(a32(owner), slot, vyper)


def allow_slot(owner, spender, slot, vyper):
    inner = map_slot(a32(owner), slot, vyper)
    return keccak256(inner + a32(spender)) if vyper else keccak256(a32(spender) + inner)


def _rpc(method, params, timeout=8.0):
    err = None
    for url in P.RPCS:
        d = B._http(url, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout)
        if isinstance(d, dict) and "result" in d:
            return d["result"], None
        err = (d or {}).get("error") or (d or {}).get("_error") or "no result"
        if isinstance(err, dict) and "revert" in str(err.get("message", "")).lower():
            return None, str(err)[:200]   # a revert is an answer; do not ask the next RPC
    return None, str(err)[:200]


def _probe(tok, data, slot_fn):
    """One eth_call with every candidate slot overridden to a distinct value; returns (slot, vyper) or None."""
    diff = {}
    for i, s in enumerate(SLOTS):
        for v in (0, 1):
            diff[hx(slot_fn(s, bool(v)))] = hx(w32(BASE + 2 * i + v))
    res, _ = _rpc("eth_call", [{"to": tok, "data": data}, "latest", {tok: {"stateDiff": diff}}])
    if not isinstance(res, str) or len(res) < 66:
        return None
    k = int(res[2:66], 16) - BASE
    if 0 <= k < 2 * len(SLOTS):
        return SLOTS[k // 2], bool(k % 2)
    return None


_SLOT_CACHE = {}


def token_slots(tok, spender):
    """(balance slot key, allowance slot key) for RESEARCH at tok, or None when the layout is not a plain mapping."""
    key = (tok.lower(), spender.lower())
    if key in _SLOT_CACHE:
        return _SLOT_CACHE[key]
    b = _probe(tok, "0x70a08231" + a32(RESEARCH).hex(), lambda s, v: bal_slot(RESEARCH, s, v))
    a = _probe(tok, "0xdd62ed3e" + a32(RESEARCH).hex() + a32(spender).hex(),
               lambda s, v: allow_slot(RESEARCH, spender, s, v)) if b else None
    out = (hx(bal_slot(RESEARCH, *b)), hx(allow_slot(RESEARCH, spender, *a))) if (b and a) else None
    _SLOT_CACHE[key] = out
    return out


def simulate(tx, tin, amt):
    """eth_call of a built swap from RESEARCH; returns {'sim': amount out (first return word)} or {'error': ...}."""
    native = tin.lower() == P.NATIVE_UX
    over = {RESEARCH: {"balance": hex(10 ** 21 + (amt if native else 0))}}
    if not native:
        sl = token_slots(tin, tx["to"])
        if not sl:
            return {"error": "slots not found"}
        over[tin] = {"stateDiff": {sl[0]: hx(w32(amt * 2)), sl[1]: hx(w32(2 ** 255))}}
    call = {"from": RESEARCH, "to": tx["to"], "data": tx["data"], "value": hex(int(tx.get("value") or 0)), "gas": hex(30_000_000)}
    res, err = _rpc("eth_call", [call, "latest", over], timeout=12)
    if not isinstance(res, str) or len(res) < 66:
        return {"error": err or f"short return {str(res)[:40]}"}
    return {"sim": int(res[2:66], 16)}


# ------------------------------------------------------------------ swap transaction builders (public, keyless)
def tx_kyber(tin, tout, amt):
    q = urllib.parse.urlencode({"tokenIn": B.nat(tin, EEEE), "tokenOut": B.nat(tout, EEEE), "amountIn": str(amt), "gasInclude": "true"})
    d = B._http(f"{P.KYBER}?{q}")
    rs = ((d or {}).get("data") or {}).get("routeSummary")
    if not rs:
        return {"error": (d or {}).get("_error") or "no route"}
    b = B._http(P.KYBER.replace("/routes", "/route/build"),
                {"routeSummary": rs, "sender": RESEARCH, "recipient": RESEARCH, "slippageTolerance": 100}, 6.0)
    x = (b or {}).get("data") or {}
    if not x.get("data") or not x.get("routerAddress"):
        return {"error": (b or {}).get("_error") or str((b or {}).get("message"))[:120]}
    return {"to": x["routerAddress"], "data": x["data"], "value": int(x.get("transactionValue") or 0), "quoted": int(x.get("amountOut") or 0)}


def tx_paraswap(tin, tout, amt):
    di, do = B.decimals(tin), B.decimals(tout)
    if di is None or do is None:
        return {"error": "decimals"}
    src, dst = B.nat(tin, EEEE), B.nat(tout, EEEE)
    q = urllib.parse.urlencode({"srcToken": src, "destToken": dst, "amount": str(amt), "srcDecimals": di, "destDecimals": do,
                                "side": "SELL", "network": P.CHAIN, "version": "6.2", "userAddress": RESEARCH})
    d = B._http(f"https://api.paraswap.io/prices/?{q}")
    pr = (d or {}).get("priceRoute")
    if not pr:
        return {"error": (d or {}).get("_error") or (d or {}).get("error") or "no route"}
    body = {"srcToken": src, "destToken": dst, "srcAmount": str(amt), "slippage": 100, "priceRoute": pr, "userAddress": RESEARCH,
            "srcDecimals": di, "destDecimals": do}
    t = B._http(f"https://api.paraswap.io/transactions/{P.CHAIN}?ignoreChecks=true&ignoreGasEstimate=true", body, 6.0)
    if not (t or {}).get("data") or not t.get("to"):
        return {"error": (t or {}).get("_error") or str((t or {}).get("error"))[:120]}
    return {"to": t["to"], "data": t["data"], "value": int(t.get("value") or 0), "quoted": int(pr.get("destAmount") or 0)}


def tx_openocean(tin, tout, amt):
    q = urllib.parse.urlencode({"inTokenAddress": B.nat(tin, EEEE), "outTokenAddress": B.nat(tout, EEEE), "amountDecimals": str(amt),
                                "gasPriceDecimals": "10000000", "slippage": "1", "account": RESEARCH})
    d = B._http(f"https://open-api.openocean.finance/v4/{P.CHAIN}/swap?{q}", None, 6.0)
    x = (d or {}).get("data") or {}
    if not isinstance(x, dict) or not x.get("data") or not x.get("to"):
        return {"error": (d or {}).get("_error") or str((d or {}).get("error") or (d or {}).get("code") or "no tx")[:120]}
    return {"to": x["to"], "data": x["data"], "value": int(x.get("value") or 0), "quoted": int(x.get("outAmount") or 0)}


def tx_odos(tin, tout, amt):
    body = {"chainId": P.CHAIN, "inputTokens": [{"tokenAddress": B.nat(tin, P.NATIVE_UX), "amount": str(amt)}],
            "outputTokens": [{"tokenAddress": B.nat(tout, P.NATIVE_UX), "proportion": 1}], "slippageLimitPercent": 1,
            "userAddr": RESEARCH, "compact": True}
    d = B._http("https://api.odos.xyz/sor/quote/v2", body)
    if not (d or {}).get("pathId"):
        return {"error": (d or {}).get("_error") or "no path"}
    a = B._http("https://api.odos.xyz/sor/assemble", {"userAddr": RESEARCH, "pathId": d["pathId"], "simulate": False}, 6.0)
    t = (a or {}).get("transaction") or {}
    if not t.get("data"):
        return {"error": (a or {}).get("_error") or "no tx"}
    return {"to": t["to"], "data": t["data"], "value": int(t.get("value") or 0), "quoted": int((d.get("outAmounts") or [0])[0])}


BUILDERS = {"kyber": tx_kyber, "paraswap": tx_paraswap, "openocean": tx_openocean, "odos": tx_odos}


def sim_source(name, tin, tout, amt):
    t0 = time.perf_counter()
    try:
        tx = BUILDERS[name](tin, tout, amt)
        r = dict(tx) if "error" in tx else {"quoted": tx["quoted"], **simulate(tx, tin, amt)}
    except Exception as e:  # noqa: BLE001
        r = {"error": f"{type(e).__name__}: {str(e)[:100]}"}
    r.pop("data", None)
    r.pop("to", None)
    r["ms"] = round((time.perf_counter() - t0) * 1000, 1)
    return r


def sim_all(tin, tout, amt):
    futs = {k: B.POOL.submit(sim_source, k, tin, tout, amt) for k in BUILDERS}
    out = {}
    for k, f in futs.items():
        try:
            out[k] = f.result(timeout=40)
        except Exception as e:  # noqa: BLE001
            out[k] = {"error": type(e).__name__}
    return out


def log(event):
    with _LOCK:
        B.log(event)


def _bg_sim(event, h, legs):
    log({"event": event, "hash": h, "src": sim_all(legs[0], legs[2], legs[1])})


def run(hours):
    end_at = time.time() + hours * 3600
    B.warm()
    tracked, gone, last_sum = {}, {}, 0.0
    log({"event": "start", "hours": hours, "poll_s": 0.5, "research": RESEARCH})
    while time.time() < end_at:
        t0 = time.time()
        d = P.get(f"{P.UX}?{urllib.parse.urlencode({'orderStatus': 'open', 'chainId': P.CHAIN, 'limit': 50})}")
        open_now = {o["orderHash"]: o for o in (d.get("orders") or []) if o.get("orderHash")}
        for h, o in open_now.items():
            if h not in tracked:
                legs = P.order_legs(o)
                tracked[h] = legs
                log({"event": "new", "hash": h, "legs": [str(x) for x in legs] if legs else None, "exclusive": P.excl(o)})
                if legs:
                    log({"event": "q0", "hash": h, "src": B.quote_all(legs[0], legs[2], legs[1])})
                    SIM_POOL.submit(_bg_sim, "s0", h, legs)
        for h in list(tracked):
            if h not in open_now and h not in gone:
                gone[h] = time.time()
                legs = tracked[h]
                if legs:
                    SIM_POOL.submit(_bg_sim, "spost", h, legs)
                    log({"event": "qpost", "hash": h, "src": B.quote_all(legs[0], legs[2], legs[1])})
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
        if not open_now and int(time.time()) % 30 < 1:
            B.warm()
        if time.time() - last_sum > 900:
            summarize(quiet=False)
            last_sum = time.time()
        time.sleep(max(0.0, 0.5 - (time.time() - t0)))
    SIM_POOL.shutdown(wait=True)
    log({"event": "stop"})
    summarize(quiet=False)


# ------------------------------------------------------------------ scoring (pure functions, unit-tested)
def sane(r):
    """Simulated output that decoded sanely: within 0.5-1.5 of that source's own quote."""
    if not r or not r.get("sim") or not r.get("quoted"):
        return None
    return r["sim"] if 0.5 <= r["sim"] / r["quoted"] <= 1.5 else None


def best_sim(src, gas_out):
    vals = [v for v in (sane(r) for r in (src or {}).values()) if v]
    return (max(vals) - gas_out) if vals else None


def score(rows, margin):
    """rows: dict(q0=(net, ms, src)|None, settled_out, spost=src dict, gas_out, upu, s0=src dict). Pure."""
    n, wins, prof, usd, unexec = 0, 0, [], 0.0, 0
    for r in rows:
        if not r.get("q0") or r.get("settled_out") is None:
            continue
        n += 1
        quote = r["q0"][0] * (1 - margin / 10_000)
        if quote < r["settled_out"]:
            continue
        wins += 1
        s = best_sim(r.get("spost"), r.get("gas_out") or 0.0)
        if s is None:
            unexec += 1
            continue
        prof.append((s - quote) / r["settled_out"] * 1e4)
        if r.get("upu"):
            usd += (s - quote) * r["upu"]
    out = {"orders": n, "wins": wins, "share": wins / n if n else 0.0, "n_sim": len(prof), "unexec": unexec,
           "coverage": len(prof) / wins if wins else 0.0, "usd": usd}
    if prof:
        p = sorted(prof)
        t = p[len(p) // 20: len(p) - len(p) // 20] or p
        out.update(mean=S.mean(p), median=S.median(p), trimmed=S.mean(t), positive=sum(x > 0 for x in p) / len(p))
    return out


def verdict(s3, p95):
    if s3["orders"] < 150:
        return f"not final ({s3['orders']} < 150 orders)"
    if s3["wins"] and s3["coverage"] < 0.80:
        return "INCONCLUSIVE (simulation coverage < 80% of wins)"
    ok = (s3["share"] >= 0.20 and s3["n_sim"] >= 30 and s3.get("mean", -1) > 0 and s3.get("trimmed", -1) > 0 and s3["usd"] > 0
          and p95 is not None and p95 <= 350)
    return "PASS (back to GO for stage 1)" if ok else "FAIL (#820 stops)"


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
        elif e["event"] in ("q0", "qpost", "s0", "spost"):
            r[e["event"] + "_raw"] = e.get("src")
        elif e["event"] == "final":
            r["status"], r["settled"] = e.get("status"), e.get("settledAmounts")
    rows, orders_new = [], 0
    for h, r in by.items():
        orders_new += bool(r.get("legs"))
        if r.get("status") != "filled" or not r.get("legs") or not r.get("settled"):
            continue
        if not r.get("exclusive") or r["exclusive"] == ZERO:
            continue
        k = (r.get("q0_raw") or {}).get("kyber") or {}
        upu = (k.get("out_usd") / k["out"]) if k.get("out_usd") and k.get("out") else None
        kp = (r.get("qpost_raw") or {}).get("kyber") or {}
        gas_out = (kp.get("gas_usd") or 0.0) / upu if upu else 0.0
        try:
            settled_out = float(sum(int(s["amountOut"]) for s in r["settled"]))
        except Exception:  # noqa: BLE001
            continue
        rows.append({"q0": SH.best_net(r.get("q0_raw"), upu, True), "settled_out": settled_out, "spost": r.get("spost_raw"),
                     "s0": r.get("s0_raw"), "s0q": r.get("q0_raw"), "gas_out": gas_out, "upu": upu})
    return rows, by


def source_diag(by):
    """Per source: share of new orders with a sane creation-time simulation; median / p90 of (quote API / simulation - 1) bps."""
    lines = []
    for k in BUILDERS:
        tried, ok, gaps = 0, 0, []
        for r in by.values():
            s = (r.get("s0_raw") or {}).get(k)
            if s is None:
                continue
            tried += 1
            v = sane(s)
            if v:
                ok += 1
                q = ((r.get("q0_raw") or {}).get(k) or {}).get("out")
                if q:
                    gaps.append((q / v - 1) * 1e4)
        gaps.sort()
        g = f"quote API vs its simulation: median {S.median(gaps):+.1f} bps, p90 {gaps[int(0.9 * (len(gaps) - 1))]:+.1f} bps" if gaps else "no gaps"
        lines.append(f"   {k:<9} simulated OK {ok}/{tried}; {g}")
    return lines


def summarize(quiet=True):
    rows, by = load_rows()
    lat = sorted(r["q0"][1] for r in rows if r.get("q0"))
    p95 = lat[int(0.95 * (len(lat) - 1))] if lat else None
    stats = {m: score(rows, m) for m in MARGINS}
    lines = [f"#820c UniswapX quoter on simulated swaps (Arbitrum) - {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC",
             f"RFQ-won filled orders with a budget quote: {stats[3]['orders']}; quote latency p95 {p95} ms"]
    for m, s in stats.items():
        tail = (f"mean {s['mean']:+.2f} / median {s['median']:+.2f} / trimmed5% {s['trimmed']:+.2f} bps, {s['positive']:.0%} positive"
                if "mean" in s else "no simulated wins")
        lines.append(f"   margin {m:>2} bps: wins {s['wins']} ({s['share']:.1%}); simulated {s['n_sim']} (coverage {s['coverage']:.0%}); "
                     f"{tail}; shadow $ {s['usd']:+,.0f}")
    lines.append("Creation-time simulations by source (diagnostic, not judged):")
    lines += source_diag(by)
    alt = [dict(r, q0=((best_sim(r.get("s0"), r.get("gas_out") or 0.0)), 0, "sim")) if best_sim(r.get("s0"), 0.0) else dict(r, q0=None)
           for r in rows]
    a3 = score(alt, 3)
    if "mean" in a3:
        lines.append(f"Quoting from creation-time simulations instead (not judged), 3 bps: wins {a3['wins']} ({a3['share']:.1%}); "
                     f"mean {a3['mean']:+.2f} / median {a3['median']:+.2f} bps; shadow $ {a3['usd']:+,.0f}")
    lines.append(f"VERDICT {verdict(stats[3], p95)}")
    Path(B.LOG).with_name(SUMMARY_NAME).write_text("\n".join(lines) + "\n")
    if not quiet:
        print("\n".join(lines), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=0.25)
    ap.add_argument("--dir", default="data/uniswapx_exec")
    ap.add_argument("--summarize", action="store_true")
    ap.add_argument("--selftest", action="store_true", help="build + simulate one WETH->USDC swap per source and print")
    a = ap.parse_args()
    B.set_dir(a.dir)
    if a.selftest:
        weth, usdc = "0x82aF49447D8a07e3bd95BD0d56f35241523fBab1", "0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
        print("research address", RESEARCH)
        print("WETH->USDC 0.1", json.dumps(sim_all(weth, usdc, 10 ** 17)))
        print("USDC->WETH 300", json.dumps(sim_all(usdc, weth, 300 * 10 ** 6)))
        return
    if a.summarize:
        summarize(quiet=False)
    else:
        run(a.hours)


if __name__ == "__main__":
    main()
