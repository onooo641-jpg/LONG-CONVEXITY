import io
import json
import urllib.error

import pytest

from bridge.topstepx import BrokerError, Order, TopstepXBroker
from tests.test_live import cfg


class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def ok(**extra):
    return Resp(json.dumps({"success": True, **extra}).encode())


def broker(script):
    """script: list of callables/values returned or raised by successive urlopen calls."""
    b = TopstepXBroker(cfg(), token="old")
    calls = []

    def fake(req, timeout):
        calls.append((req.full_url.split("/api/")[1], req.headers.get("Authorization")))
        item = script.pop(0)
        if isinstance(item, BaseException):
            raise item
        return item
    b._urlopen = fake
    b._sleep = lambda s: None
    return b, calls


def http(code):
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO(b"denied"))


def test_an_expired_token_logs_in_again_and_repeats_the_call():
    b, calls = broker([http(401), ok(token="new"), ok(orders=[{"id": 1}])])
    assert b.open_orders() == [{"id": 1}]
    assert [c[0] for c in calls] == ["Order/searchOpen", "Auth/loginKey", "Order/searchOpen"]
    assert calls[-1][1] == "Bearer new"


def test_an_order_refused_with_401_is_sent_again_after_login():
    b, calls = broker([http(401), ok(token="new"), ok(orderId=7)])
    assert b.place(Order(side="sell", size=1, entry=100.0, stop=101.0, target=99.0, tag="t"))["orderId"] == 7


def test_a_second_401_is_an_error_not_a_loop():
    b, calls = broker([http(401), ok(token="new"), http(401)])
    with pytest.raises(BrokerError):
        b.open_orders()
    assert len(calls) == 3


def test_a_read_is_repeated_after_a_network_blip():
    b, calls = broker([TimeoutError("read timed out"), urllib.error.URLError("reset"), ok(positions=[])])
    assert b.open_positions() == []
    assert len(calls) == 3


def test_a_read_gives_up_after_the_retries():
    b, calls = broker([TimeoutError()] * 5)
    with pytest.raises(BrokerError):
        b.open_positions()
    assert len(calls) == 3


def test_an_order_is_never_repeated_after_a_timeout():
    b, calls = broker([TimeoutError("read timed out"), ok(orderId=8)])
    with pytest.raises(BrokerError):
        b.place(Order(side="buy", size=1, entry=100.0, stop=99.0, target=101.0, tag="t"))
    assert len(calls) == 1, "a timed-out order may have reached the broker; repeating it could double the position"


def test_a_flatten_is_not_repeated_after_a_timeout():
    b, calls = broker([ConnectionResetError(), ok()])
    with pytest.raises(BrokerError):
        b.close_position()
    assert len(calls) == 1
