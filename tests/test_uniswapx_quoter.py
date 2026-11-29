"""UniswapX quote server: spec format, 204 rules, circuit breaker, paper-mode safety."""
from __future__ import annotations

import importlib.util
import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("uxq", ROOT / "tools" / "uniswapx_quoter" / "server.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

WETH, USDC = "0x82aF49447D8a07e3bd95BD0d56f35241523fBab1", "0xaf88d065e77c8cC2239327C5EDb3A432268e5831"
REQ = {"requestId": "r1", "tokenInChainId": 42161, "tokenOutChainId": 42161, "swapper": "0xabc", "tokenIn": WETH, "tokenOut": USDC,
       "amount": "1000000000000000000", "type": "EXACT_INPUT", "protocol": "v1", "numOutputs": 1, "quoteId": "q1"}


def fake(out=3_000_000_000, out_usd=3000.0, gas_usd=0.3):
    return lambda tin, tout, amt: {"out": out, "out_usd": out_usd, "gas_usd": gas_usd}


def test_live_quote_fields_and_amount():
    q = S.Quoter(pricer=fake(), margin_bps=3, filler="0xF1", live=True)
    st, p = q.handle(dict(REQ))
    assert st == 200
    assert set(p) == {"chainId", "requestId", "tokenIn", "amountIn", "tokenOut", "amountOut", "filler", "swapper", "quoteId"}
    assert p["chainId"] == 42161 and p["amountIn"] == REQ["amount"] and p["quoteId"] == "q1"
    expected = int(3_000_000_000 * (1 - 3 / 1e4)) - int(3_000_000_000 * 0.3 / 3000)
    assert int(p["amountOut"]) == expected and isinstance(p["amountOut"], str)


def test_paper_mode_never_quotes():
    q = S.Quoter(pricer=fake(), live=False)
    assert q.handle(dict(REQ)) == (204, None)


def test_204_cases():
    q = S.Quoter(pricer=fake(), live=True, filler="0xF1")
    assert q.handle(dict(REQ, tokenInChainId=1))[0] == 204
    assert q.handle(dict(REQ, tokenOut="0x000000000000000000000000000000000000dead"))[0] == 204
    assert q.handle(dict(REQ, type="EXACT_OUTPUT"))[0] == 204
    assert S.Quoter(pricer=lambda *a: None, live=True, filler="0xF1").handle(dict(REQ))[0] == 204
    assert q.handle({"garbage": 1})[0] == 204


def test_circuit_breaker():
    now = [1000.0]
    q = S.Quoter(pricer=fake(), live=True, filler="0xF1", clock=lambda: now[0])
    assert q.handle({"blockUntilTimestamp": 2000})[0] == 200
    assert q.handle(dict(REQ))[0] == 204
    now[0] = 2001.0
    assert q.handle(dict(REQ))[0] == 200


def test_slow_pricer_is_204():
    now = [0.0]

    def slow(*a):
        now[0] += 0.5
        return {"out": 1, "out_usd": 1.0, "gas_usd": 0.0}
    q = S.Quoter(pricer=slow, live=True, filler="0xF1", clock=lambda: now[0])
    assert q.handle(dict(REQ))[0] == 204


def test_http_roundtrip():
    q = S.Quoter(pricer=fake(), live=True, filler="0xF1")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), S.make_handler(q))
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        url = f"http://127.0.0.1:{srv.server_address[1]}/"
        r = urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(REQ).encode(), headers={"content-type": "application/json"}))
        assert r.status == 200 and json.loads(r.read())["requestId"] == "r1"
        r2 = urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(dict(REQ, type="EXACT_OUTPUT")).encode()))
        assert r2.status == 204 and r2.read() == b""
    finally:
        srv.shutdown()


def test_callback_encoding_matches_abi():
    cb = importlib.util.spec_from_file_location("uxcb", ROOT / "tools" / "uniswapx_quoter" / "callback.py")
    C = importlib.util.module_from_spec(cb)
    cb.loader.exec_module(C)
    enc = C.encode_callback([WETH], [USDC], bytes.fromhex("deadbeef"))
    w = [enc[i:i + 32] for i in range(0, len(enc), 32)]
    assert int.from_bytes(w[0], "big") == 96 and int.from_bytes(w[1], "big") == 160 and int.from_bytes(w[2], "big") == 224
    assert int.from_bytes(w[3], "big") == 1 and w[4][12:].hex() == WETH[2:].lower()
    assert int.from_bytes(w[5], "big") == 1 and w[6][12:].hex() == USDC[2:].lower()
    assert int.from_bytes(w[7], "big") == 4 and w[8][:4].hex() == "deadbeef" and len(enc) == 9 * 32
