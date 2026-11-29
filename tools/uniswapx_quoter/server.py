"""UniswapX RFQ quote server (Arbitrum), built to Uniswap's "become a quoter" spec
(Uniswap/docs: content/liquidity/uniswapx/filling/mainnet/become-a-quoter.mdx, read 2026-11-29 via GitHub).

Spec points implemented:
  - POST with JSON {requestId, tokenInChainId, tokenOutChainId, swapper, tokenIn, tokenOut, amount, type, protocol, numOutputs, quoteId}
  - quote -> HTTP 200 {chainId, requestId, tokenIn, amountIn, tokenOut, amountOut, filler, swapper, quoteId}
  - no quote -> HTTP 204, empty body; answer EVERY request (never time out); respond within 500 ms (we budget 350 ms)
  - circuit breaker: a POST carrying blockUntilTimestamp -> stop quoting until then
  - fades (winning a quote and not filling) are penalised (15 min x 1.5^(fades-1) cooldowns; removal above ~10% fade rate)

SAFETY: the default mode is PAPER: quotes are computed and logged, but the server answers 204, so it can never win an order it cannot
fill. `--live` is refused unless a filler address and an executor address are configured; going live is Jx's decision after Uniswap
approval (developers.uniswap.org/quoter) and after the executor is deployed and fork-tested.

    uv run python tools/uniswapx_quoter/server.py --port 8080                 # paper mode
    uv run python tools/uniswapx_quoter/server.py --port 8080 --margin-bps 3
"""
from __future__ import annotations

import argparse
import json
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CHAIN = 42161
TOKENS = {  # Arbitrum allowlist (majors and stables only)
    "0x82af49447d8a07e3bd95bd0d56f35241523fbab1": "WETH",
    "0xaf88d065e77c8cc2239327c5edb3a432268e5831": "USDC",
    "0xfd086bc7cd5c481dcc9c85ebe478a1c0b69fcbb9": "USDT",
    "0x2f2a2543b76a4166549f7aab2e75bef0aefc5b0f": "WBTC",
    "0x912ce59144191c1204e64559fe8253a0e49e6548": "ARB",
}
KYBER = "https://aggregator-api.kyberswap.com/arbitrum/api/v1/routes"
BUDGET_S = 0.35


def kyber_price(tin, tout, amount, timeout=BUDGET_S):
    q = urllib.parse.urlencode({"tokenIn": tin, "tokenOut": tout, "amountIn": str(amount), "gasInclude": "true"})
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{KYBER}?{q}", headers={"Accept": "application/json",
                                                                                 "x-client-id": "research"}), timeout=timeout) as r:
            d = json.loads(r.read())
    except Exception:  # noqa: BLE001
        return None
    rs = (d.get("data") or {}).get("routeSummary") or {}
    try:
        return {"out": int(rs["amountOut"]), "out_usd": float(rs.get("amountOutUsd") or 0), "gas_usd": float(rs.get("gasUsd") or 0)}
    except (KeyError, TypeError, ValueError):
        return None


class Quoter:
    def __init__(self, pricer=kyber_price, margin_bps=3.0, filler="", live=False, log_path=None, clock=time.time):
        self.pricer, self.margin_bps, self.filler, self.live = pricer, margin_bps, filler, live
        self.block_until, self.clock = 0.0, clock
        self.log_path = Path(log_path) if log_path else None
        self.lock = threading.Lock()

    def _log(self, ev):
        if self.log_path:
            with self.lock, open(self.log_path, "a") as f:
                f.write(json.dumps(ev) + "\n")

    def handle(self, body):
        """Returns (status, payload_dict_or_None)."""
        t0 = self.clock()
        if isinstance(body, dict) and "blockUntilTimestamp" in body:
            self.block_until = float(body["blockUntilTimestamp"])
            self._log({"event": "circuit_breaker", "until": self.block_until, "t": t0})
            return 200, None
        if self.clock() < self.block_until:
            return 204, None
        try:
            chain_in, chain_out = int(body["tokenInChainId"]), int(body["tokenOutChainId"])
            tin, tout = str(body["tokenIn"]).lower(), str(body["tokenOut"]).lower()
            amount, kind = int(body["amount"]), str(body["type"])
        except (KeyError, TypeError, ValueError):
            return 204, None
        if chain_in != CHAIN or chain_out != CHAIN or tin not in TOKENS or tout not in TOKENS or tin == tout:
            return 204, None
        if kind != "EXACT_INPUT":  # EXACT_OUTPUT needs a reverse quote; not offered at launch
            return 204, None
        p = self.pricer(tin, tout, amount)
        dt = self.clock() - t0
        if not p or p["out"] <= 0 or dt > BUDGET_S:
            self._log({"event": "no_quote", "reason": "price" if not p else "slow", "ms": round(dt * 1000), "req": body.get("requestId")})
            return 204, None
        gas_out = int(p["out"] * (p["gas_usd"] / p["out_usd"])) if p.get("out_usd") else 0
        out = int(p["out"] * (1 - self.margin_bps / 1e4)) - gas_out
        if out <= 0:
            return 204, None
        quote = {"chainId": CHAIN, "requestId": body.get("requestId"), "tokenIn": body["tokenIn"], "amountIn": str(amount),
                 "tokenOut": body["tokenOut"], "amountOut": str(out), "filler": self.filler, "swapper": body.get("swapper"),
                 "quoteId": body.get("quoteId")}
        self._log({"event": "quote", "live": self.live, "ms": round(dt * 1000), "route_out": p["out"], "gas_out": gas_out, **quote})
        return (200, quote) if self.live else (204, None)


def make_handler(q):
    class H(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802
            n = int(self.headers.get("content-length") or 0)
            try:
                body = json.loads(self.rfile.read(n) or b"{}")
            except ValueError:
                body = {}
            st, payload = q.handle(body)
            data = json.dumps(payload).encode() if payload is not None else b""
            self.send_response(st)
            if data:
                self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            if data:
                self.wfile.write(data)

        def log_message(self, *a):
            pass
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--margin-bps", type=float, default=3.0)
    ap.add_argument("--filler", default="")
    ap.add_argument("--executor", default="")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--log", default="uniswapx_quotes.jsonl")
    a = ap.parse_args()
    if a.live and not (a.filler and a.executor):
        raise SystemExit("--live needs --filler and --executor (deployed, fork-tested); otherwise every won quote would be a fade")
    q = Quoter(margin_bps=a.margin_bps, filler=a.filler, live=a.live, log_path=a.log)
    print(f"UniswapX quoter on :{a.port} ({'LIVE' if a.live else 'PAPER: answers 204, logs quotes'})", flush=True)
    ThreadingHTTPServer(("0.0.0.0", a.port), make_handler(q)).serve_forever()


if __name__ == "__main__":
    main()
