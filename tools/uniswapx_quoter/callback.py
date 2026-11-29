"""Build UniswapXExecutor.reactorCallback data: abi.encode(address[] approveForRouter, address[] approveForReactor, bytes swapCalldata).

The swap calldata comes from KyberSwap's public route + build API, with the executor as sender AND recipient (the executor then
approves the output token to the reactor, which pays the swapper). No keys; nothing is sent on-chain here.

    from tools.uniswapx_quoter.callback import build_callback
    router, data = build_callback(executor, token_in, token_out, amount_in, slippage_bps=10)
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

KYBER = "https://aggregator-api.kyberswap.com/arbitrum/api/v1"


def _word(n: int) -> bytes:
    return int(n).to_bytes(32, "big")


def _addr(a: str) -> bytes:
    return bytes(12) + bytes.fromhex(a[2:] if a.startswith("0x") else a)


def _dyn_addrs(xs) -> bytes:
    return _word(len(xs)) + b"".join(_addr(x) for x in xs)


def _dyn_bytes(b: bytes) -> bytes:
    pad = (32 - len(b) % 32) % 32
    return _word(len(b)) + b + bytes(pad)


def encode_callback(approve_router, approve_reactor, swap_calldata: bytes) -> bytes:
    """Standard ABI encoding of (address[], address[], bytes)."""
    a, b, c = _dyn_addrs(approve_router), _dyn_addrs(approve_reactor), _dyn_bytes(swap_calldata)
    head = _word(96) + _word(96 + len(a)) + _word(96 + len(a) + len(b))
    return head + a + b + c


def _get(url, body=None, timeout=10):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Accept": "application/json", "Content-Type": "application/json", "x-client-id": "research"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def build_callback(executor, token_in, token_out, amount_in, slippage_bps=10):
    q = urllib.parse.urlencode({"tokenIn": token_in, "tokenOut": token_out, "amountIn": str(amount_in), "gasInclude": "true"})
    rs = _get(f"{KYBER}/routes?{q}")["data"]["routeSummary"]
    b = _get(f"{KYBER}/route/build", {"routeSummary": rs, "sender": executor, "recipient": executor, "slippageTolerance": slippage_bps})["data"]
    router, data = b["routerAddress"], bytes.fromhex(b["data"][2:])
    return router, encode_callback([token_in], [token_out], data), int(b.get("amountOut") or rs["amountOut"])
