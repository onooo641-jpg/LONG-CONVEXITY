import math

import scripts.pumpfun_859_20261202 as P


def tr(t, p, buy=True, w="a", slot=None):
    return {"t": t, "slot": slot or int(t), "w": w, "buy": buy, "sol": p, "tok": 1.0}


def test_net_flat_price_loses_costs():
    r = P.net(1e-7, 1e-7)
    # two 1.25% fees + 3% tx costs + tiny impact
    assert -0.06 < r < -0.055


def test_take_profit_fills_at_next_trade():
    trades = [tr(1, 1.0), tr(20, 1.5), tr(30, 2.1), tr(31, 1.8)]
    ex, tp, why = P.score(trades, 1.0, 10)
    assert tp and why == "tp" and ex == 1.8


def test_stop_and_time_exit():
    ex, tp, why = P.score([tr(20, 0.4), tr(21, 0.3)], 1.0, 10)
    assert why == "sl" and ex == 0.3 and not tp
    ex, tp, why = P.score([tr(20, 1.1), tr(10 + 1800, 1.2)], 1.0, 10)
    assert why == "time" and ex == 1.2


def test_no_trades_after_entry_marks_last():
    ex, tp, why = P.score([tr(5, 1.3)], 1.0, 10)
    assert why == "mark" and math.isclose(ex, 1.3)


def gtt(ts, h, kind="buy"):
    return {"tx_hash": h, "kind": kind, "from_token_amount": "1", "to_token_amount": "1",
            "block_timestamp": f"2026-12-02T00:{ts:02d}:00Z"}


def test_merge_two_reads():
    a = {"status": "ok", "truncated": False, "trades": [gtt(1, "a"), gtt(5, "b")]}
    b = {"status": "ok", "truncated": True, "trades": [gtt(4, "c"), gtt(5, "b"), gtt(30, "d")]}
    m = P.merge({"r10": a, "r40": b})
    assert not m["truncated"] and len(m["trades"]) == 4
    b_gap = {"status": "ok", "truncated": True, "trades": [gtt(20, "e"), gtt(30, "d")]}
    assert P.merge({"r10": a, "r40": b_gap})["truncated"]
    assert P.merge({"r10": {**a, "truncated": True}})["truncated"]
    assert P.merge({"r10": a})["status"] == "pending"
