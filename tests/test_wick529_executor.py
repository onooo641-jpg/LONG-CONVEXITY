"""#529 executor (tools/wick529/executor.py): lots, exits, idempotence, cancels, kill switch, rounding, ALO choice."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "wick529"))
import executor as E  # noqa: E402

D0 = E.day_ms_of("2026-12-01")


class Fake:
    """In-memory exchange: 40 daily closes alternating 108/100, last 100 (sigma ~8% -> #522 clipped at 30%: bid 70; #389 at 85)."""

    def __init__(self, coins=("AAA",), szd=2, ask=100.0):
        self.coins, self.szd, self.ask = coins, szd, ask
        self.orders, self.fills, self.pos, self.eq, self.log = {}, [], {}, 15_000.0, []
        self.next_oid = 1

    def universe(self):
        return [{"name": c, "szDecimals": self.szd} for c in self.coins]

    def daily_bars(self, coin, day_ms):
        return [(day_ms - k * E.DAY_MS, 100, 109, 99, 100 if k % 2 else 108, 1e6) for k in range(40, 0, -1)]

    def open_orders(self):
        return [{"coin": o["coin"], "oid": oid, "cloid": o["cloid"]} for oid, o in self.orders.items()]

    def cancel(self, coin, oid):
        self.log.append(("cancel", coin, oid))
        self.orders.pop(oid)

    def fills_since(self, start_ms):
        return [f for f in self.fills if f["time"] >= start_ms]

    def position(self, coin):
        return self.pos.get(coin, 0.0)

    def equity(self):
        return self.eq

    def best_ask(self, coin):
        return self.ask

    def mid(self, coin):
        return 100.0

    def place_bid(self, coin, sz, px, tif, cid):
        self.log.append(("bid", coin, sz, px, tif, cid))
        self.orders[self.next_oid] = {"coin": coin, "sz": sz, "px": px, "cloid": cid}
        self.next_oid += 1
        return {"status": "resting"}

    def sell_ioc(self, coin, sz, px):
        self.log.append(("sell", coin, sz))
        self.pos[coin] = self.pos.get(coin, 0.0) - sz
        return sz

    # test helper: fill one of our resting bids during day `day_ms`
    def fill(self, rule, day_ms, coin="AAA"):
        cid = E.cloid(E.day_str(day_ms), coin, rule)
        oid = next(k for k, o in self.orders.items() if o["cloid"] == cid)
        o = self.orders.pop(oid)
        self.fills.append({"coin": coin, "px": o["px"], "sz": o["sz"], "side": "B", "cloid": cid, "time": day_ms + 3_600_000})
        self.pos[coin] = self.pos.get(coin, 0.0) + o["sz"]


def run(ex, st, day_ms, **kw):
    j = E.Journal(None)
    return E.cycle(ex, st, day_ms, E.Settings(**kw), j), j


def test_round_px_follows_hyperliquid_rules():
    assert E.round_px(123.456789, 2) == 123.45            # 5 significant figures, rounded down
    assert E.round_px(0.000123456, 0) == 0.000123          # at most 6 - szDecimals decimals
    assert E.round_px(98765.4, 1) == 98765.0
    assert E.round_px(123456.7, 0) == 123456.0             # integers always allowed
    assert E.round_sz(1.23999, 2) == 1.23


def test_first_cycle_places_both_bids_with_deterministic_ids_and_a_rerun_places_nothing():
    ex, st = Fake(), E.State()
    st, j = run(ex, st, D0)
    bids = [x for x in ex.log if x[0] == "bid"]
    assert sorted((b[3], b[4]) for b in bids) == [(70.0, "Alo"), (85.0, "Alo")]   # #522 at 70 (30% clip), #389 at 85
    assert {b[5] for b in bids} == {E.cloid("2026-12-01", "AAA", "389"), E.cloid("2026-12-01", "AAA", "522")}
    assert all(b[2] * b[3] <= 1500 + 1e-9 for b in bids)                       # cap = pot / 10
    st, _ = run(ex, st, D0)                                                     # same day again
    assert len([x for x in ex.log if x[0] == "bid"]) == 2 and not any(x[0] == "cancel" for x in ex.log)


def test_389_fill_exits_at_its_day_close_and_stale_bids_are_cancelled():
    ex, st = Fake(), E.State()
    st, _ = run(ex, st, D0)
    ex.fill("389", D0)      # the shallow bid (85) filled, the deep one (70) did not
    st, j = run(ex, st, D0 + E.DAY_MS)
    ev = [r["event"] for r in j.rows]
    assert "cancelled" in ev                                     # yesterday's #522 bid
    assert [x for x in ex.log if x[0] == "sell"] == [("sell", "AAA", pytest.approx(17.64))]
    assert st.lots == [] and ex.pos["AAA"] == pytest.approx(0.0)


def test_each_lot_keeps_its_own_exit_when_both_bids_of_a_coin_fill():
    """v2 addendum: #389 lot exits at its day's close, #522 lot at the next close, also on a deep day."""
    ex, st = Fake(), E.State()
    st, _ = run(ex, st, D0)
    ex.fill("522", D0)
    ex.fill("389", D0)
    st, _ = run(ex, st, D0 + E.DAY_MS)
    assert [x for x in ex.log if x[0] == "sell"] == [("sell", "AAA", pytest.approx(17.64))]       # the #389 lot
    assert [(x.rule, x.exit_day) for x in st.lots] == [("522", "2026-12-03")]
    st, _ = run(ex, st, D0 + 2 * E.DAY_MS)
    assert [x for x in ex.log if x[0] == "sell"][-1] == ("sell", "AAA", pytest.approx(21.42))
    assert st.lots == []


def test_must_stop_enforces_one_pot_new_and_two_pots_open():
    s = E.Settings(pot=15_000)
    assert not E.must_stop(13_000, 13_000, 1_500, s)
    assert E.must_stop(14_000, 14_000, 1_500, s)                 # next fill could push new fills past $15K
    assert E.must_stop(1_000, 29_000, 1_500, s)                  # carried lots: open would pass $30K
    assert not E.must_stop(20_000, 20_000, 0.0, s)               # nothing resting: nothing to stop


def test_watcher_cancels_the_days_remaining_bids_at_capacity():
    ex, st = Fake(coins=("AAA", "BBB")), E.State()
    st, _ = run(ex, st, D0, pot=3_000)                           # cap $300 a bid; $3K of new fills a day
    for c in ("AAA", "BBB"):
        ex.fill("389", D0, coin=c)
    j = E.Journal(None)
    assert not E.watch_once(ex, st, D0, E.Settings(pot=3_000), j)  # $600 filled + $300 < $3K
    ex.fills[-1]["sz"] *= 9                                        # pretend a large fill: $2.8K filled
    assert E.watch_once(ex, st, D0, E.Settings(pot=3_000), j)
    assert ex.open_orders() == [] and j.rows[-1]["event"] == "capacity_cancel"


def test_exit_never_sells_more_than_is_held():
    ex, st = Fake(), E.State()
    st, _ = run(ex, st, D0)
    ex.fill("389", D0)
    ex.pos["AAA"] = 5.0                                          # someone closed part by hand
    st, j = run(ex, st, D0 + E.DAY_MS)
    assert [x for x in ex.log if x[0] == "sell"] == [("sell", "AAA", 5.0)]
    assert any(r["event"] == "exit_mismatch" for r in j.rows) and st.lots == []


def test_kill_switch_stops_new_bids_but_not_exits():
    ex, st = Fake(), E.State()
    st, _ = run(ex, st, D0)
    ex.fill("389", D0)
    ex.eq = 15_000 - 7_600                                       # beyond the $7,500 worst-start loss
    n_bids = len([x for x in ex.log if x[0] == "bid"])
    st, j = run(ex, st, D0 + E.DAY_MS)
    assert st.killed and any(r["event"] == "killed" for r in j.rows)
    assert any(x[0] == "sell" for x in ex.log)
    assert len([x for x in ex.log if x[0] == "bid"]) == n_bids
    ex.eq = 20_000
    st, _ = run(ex, st, D0 + 2 * E.DAY_MS)
    assert st.killed                                             # stays off until reset by hand


def test_a_bid_at_or_above_the_ask_is_sent_as_a_plain_limit():
    ex, st = Fake(ask=80.0), E.State()
    st, _ = run(ex, st, D0)
    tifs = {b[3]: b[4] for b in ex.log if b[0] == "bid"}
    assert tifs == {85.0: "Gtc", 70.0: "Alo"}


def test_orders_under_ten_dollars_are_dropped():
    ex, st = Fake(), E.State()

    def thin(coin, day_ms):
        return [(day_ms - k * E.DAY_MS, 100, 101, 99, 100, 5.0) for k in range(40, 0, -1)]   # $500/day -> $5 bids
    ex.daily_bars = thin
    st, _ = run(ex, st, D0)
    assert not any(x[0] == "bid" for x in ex.log)


def test_young_coins_are_skipped():
    ex, st = Fake(), E.State()
    ex.daily_bars = lambda coin, day_ms: [(day_ms - k * E.DAY_MS, 100, 101, 99, 100, 1e6) for k in range(29, 0, -1)]
    st, _ = run(ex, st, D0)
    assert not any(x[0] == "bid" for x in ex.log)


def test_state_round_trips(tmp_path):
    st = E.State(lots=[E.Lot("AAA", 1.0, 95.0, "522", "2026-12-01", "2026-12-03")], start_equity=15_000, placed={"0x1": {"coin": "AAA", "rule": "522", "day": "2026-12-01"}})
    st.save(tmp_path / "s.json")
    back = E.State.load(tmp_path / "s.json")
    assert back.lots == st.lots and back.start_equity == 15_000 and back.placed == st.placed


def test_live_refuses_without_the_approval_file(tmp_path, monkeypatch):
    monkeypatch.setenv("HL_SECRET_KEY", "x")
    monkeypatch.setenv("HL_ACCOUNT", "y")
    with pytest.raises(SystemExit, match="approval"):
        E.main(["--live", "--approval", str(tmp_path / "none.txt")])


def test_the_522_only_program_places_one_bid_per_coin():
    ex, st = Fake(), E.State()
    st, _ = run(ex, st, D0, rules=("522",))
    assert [(b[3], b[5]) for b in ex.log if b[0] == "bid"] == [(70.0, E.cloid("2026-12-01", "AAA", "522"))]


def test_parse_order_response_shapes():
    ok = lambda st: {"status": "ok", "response": {"type": "order", "data": {"statuses": [st]}}}
    assert E.parse_order_response(ok({"resting": {"oid": 7}})) == {"status": "resting", "oid": 7}
    assert E.parse_order_response(ok({"filled": {"totalSz": "1.5", "avgPx": "9", "oid": 8}}))["filled_sz"] == 1.5
    assert E.parse_order_response(ok({"error": "Post only order would have immediately matched"}))["status"] == "error"
    assert E.parse_order_response({"status": "err", "response": "bad"})["status"] == "error"


def test_fills_without_a_client_id_are_matched_by_order_id():
    ex, st = Fake(), E.State()
    orig = ex.place_bid

    def place(coin, sz, px, tif, cid):
        orig(coin, sz, px, tif, cid)
        return {"status": "resting", "oid": ex.next_oid - 1}
    ex.place_bid = place
    st, _ = run(ex, st, D0)
    ex.fill("389", D0)
    ex.fills[-1]["oid"] = next(v["oid"] for v in st.placed.values() if v["rule"] == "389")
    ex.fills[-1]["cloid"] = None                                 # the venue did not echo our id
    st, _ = run(ex, st, D0 + E.DAY_MS)
    assert [x for x in ex.log if x[0] == "sell"] == [("sell", "AAA", pytest.approx(17.64))]


def test_live_adapter_against_sdk_stand_ins(tmp_path):
    """LiveHL's calls and parsing, with stand-ins shaped like hyperliquid-python-sdk 0.24.1 (method names checked)."""
    class Info:
        def frontend_open_orders(self, address, dex=""):
            return [{"coin": "AAA", "oid": 5, "cloid": "0xab", "limitPx": "70"}]

        def user_fills_by_time(self, address, start_time, end_time=None, aggregate_by_time=False):
            return [{"coin": "AAA", "px": "70.0", "sz": "2", "side": "B", "time": 1, "oid": 5}]

        def user_state(self, address, dex=""):
            return {"marginSummary": {"accountValue": "15123.4"},
                    "assetPositions": [{"position": {"coin": "AAA", "szi": "2.0"}}]}

        def l2_snapshot(self, name):
            return {"levels": [[{"px": "99"}], [{"px": "101"}]]}

    class Ex:
        def __init__(self):
            self.calls = []

        def update_leverage(self, leverage, name, is_cross=True):
            self.calls.append(("lev", leverage, name, is_cross))
            return {"status": "ok"}

        def order(self, name, is_buy, sz, limit_px, order_type, reduce_only=False, cloid=None, builder=None):
            self.calls.append(("order", name, is_buy, sz, limit_px, order_type, reduce_only, cloid))
            st = {"resting": {"oid": 9}} if is_buy else {"filled": {"totalSz": str(sz), "avgPx": "98", "oid": 10}}
            return {"status": "ok", "response": {"type": "order", "data": {"statuses": [st]}}}

    class Cloid:
        @staticmethod
        def from_str(s):
            return ("cloid", s)

    hl = object.__new__(E.LiveHL)
    hl.info, hl.ex, hl.Cloid, hl.account = Info(), Ex(), Cloid, "0xacct"
    hl.lev_file, hl.lev_done, hl._meta, hl._mids, hl.sent = tmp_path / "lev.json", set(), {"universe": [{"name": "AAA", "szDecimals": 1}]}, {"AAA": 100.0}, []
    assert hl.open_orders() == [{"coin": "AAA", "oid": 5, "cloid": "0xab"}]
    assert hl.fills_since(0)[0]["oid"] == 5
    assert hl.position("AAA") == 2.0 and hl.equity() == 15123.4 and hl.best_ask("AAA") == 101.0
    assert hl.place_bid("AAA", 2.0, 70.0, "Alo", "0x" + "1" * 32) == {"status": "resting", "oid": 9}
    assert hl.place_bid("AAA", 1.0, 69.0, "Alo", "0x" + "2" * 32)["status"] == "resting"
    assert [c for c in hl.ex.calls if c[0] == "lev"] == [("lev", 2, "AAA", True)]       # once per coin, persisted
    assert (tmp_path / "lev.json").exists()
    assert hl.sell_ioc("AAA", 2.04, 95.12345) == 2.0                                     # size rounded to szDecimals
    sell = hl.ex.calls[-1]
    assert sell[2] is False and sell[6] is True and sell[5] == {"limit": {"tif": "Ioc"}} and sell[4] == 95.123
