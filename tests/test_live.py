"""Tests for the local signal engine.

Nothing here touches the network: ``DryRunBroker`` hands back bars from a frame
and records what it would have sent.

The replay tests use real 1-minute data because what they check is a property of
the engine over a real session -- that a setup, once confirmed, never changes
its mind. A hand-built fixture would only prove the property on bars chosen to
have it.
"""

from __future__ import annotations

import itertools

import pandas as pd
import pytest

from bridge.config import Config
from bridge.journal import Journal
from bridge.live import (LIVE_CONFIG, LiveEngine, day_start, et_minute, order_key,
                         position_size, run)
from bridge.topstepx import DryRunBroker, bars_payload, parse_bars
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

NY = "America/New_York"

#: A day whose signal is known to the minute from docs/ltf_signals_recent.csv:
#: swept 09:50 ET, CHoCH confirmed 09:57, short at 29127.88.
KNOWN_DAY = "2026-09-01"
KNOWN_CONFIRM_ET = "09:57"
KNOWN_ENTRY = 29127.875
#: What goes to the broker: the gap midpoint sits between ticks, so a short's
#: limit rounds UP to the grid (bridge.topstepx.snap_entry). Same fills as the
#: backtest's "high >= 29127.875" on 0.25 ticks, half a tick better.
KNOWN_LIMIT = 29128.0

needs_data = pytest.mark.skipif(
    not (D.PROCESSED_DIR / "nq_1m.parquet").exists(),
    reason="run `uv run python scripts/ingest.py` first",
)


def cfg(**over) -> Config:
    base = dict(
        username="u", api_key="k", base_url="http://example.invalid", account_id=1,
        contract_id="CON.F.US.MNQ.Z26", tick_size=0.25, point_value=2.0,
        webhook_secret="", live=False, live_data=False, cutoff_minute=15 * 60 + 30, flat_minute=16 * 60,
        max_bar_age_s=150.0, preset="Topstep 50K", account_start=50000.0,
        profit_target=3000.0, max_loss_limit=2000.0, daily_loss_limit=1000.0,
        max_contracts=50, safety_mult=1.5, use_guard=False, scaling_plan=False, consistency=0.55,
    )
    base.update(over)
    return Config(**base)


@pytest.fixture(scope="module")
def day() -> pd.DataFrame:
    """One trading day of real 1-minute bars.

    Filtered on ``ts`` at read time rather than after: the CME day rolls at
    18:00 ET so the window opens the evening before, and doing it this way round
    means ``add_time_columns`` runs over a thousand rows instead of the file's
    several million -- seconds instead of minutes, on every run of the suite.
    """
    edge = pd.Timestamp(f"{KNOWN_DAY} 00:00", tz="UTC")
    frame = pd.read_parquet(
        D.PROCESSED_DIR / "nq_1m.parquet",
        filters=[("ts", ">=", edge - pd.Timedelta(days=1)),
                 ("ts", "<", edge + pd.Timedelta(days=1))],
    )
    out = D.add_time_columns(frame)
    out = out[out["trading_date"] == pd.Timestamp(KNOWN_DAY).date()]
    return out.reset_index(drop=True)


def et(hhmm: str) -> pd.Timestamp:
    return pd.Timestamp(f"{KNOWN_DAY} {hhmm}", tz=NY).tz_convert("UTC")


def engine(day: pd.DataFrame, **over) -> LiveEngine:
    conf = cfg(**over)
    broker = DryRunBroker(conf, bars=day[["ts", "open", "high", "low", "close", "volume"]])
    return LiveEngine(cfg=conf, broker=broker, journal=Journal(None), risk_usd=1000.0)


# --------------------------------------------------------------------------
# the session guard: a backtest sanity check that would cripple live trading

@needs_data
def test_the_live_config_emits_a_setup_the_minute_it_confirms(day):
    """The default 60-bar floor holds every signal back until 10:29.

    In the backtest that threshold drops 1 day in 3,625 -- it is there to skip
    broken data. Replayed minute by minute it means something completely
    different, because a real session legitimately has 30 bars at 10:00. The
    setup below confirms at 09:57; under the default it does not appear until
    the 60th bar of the session closes, by which time the limit price is half
    an hour stale.
    """
    sofar = day[day["ts"] <= et(KNOWN_CONFIRM_ET)]

    assert generate_orders(sofar, LIVE_CONFIG).shape[0] == 1
    assert generate_orders(sofar, LTFSweepConfig()).empty

    late = day[day["ts"] <= et("10:29")]
    assert generate_orders(late, LTFSweepConfig()).shape[0] == 1, (
        "the default should catch up at the 60th session bar"
    )


@needs_data
def test_the_default_threshold_is_untouched(day):
    """Whatever live needs, the published backtest numbers must not move."""
    assert LTFSweepConfig().min_session_bars == 60


# --------------------------------------------------------------------------
# replay stability -- the property the whole design rests on

@needs_data
def test_a_confirmed_setup_never_changes_its_prices(day):
    """Re-running over a growing frame must not revise an order already sent.

    This is the guarantee that makes it safe to place on the first sighting. If
    an entry could still move, the engine would leave a live limit at a price
    nothing cancels -- the orphan order that produced fills hours outside the
    session in Pine v4.
    """
    seen: dict[str, tuple] = {}
    for minute in pd.date_range(et("09:30"), et("11:05"), freq="1min"):
        orders = generate_orders(day[day["ts"] <= minute], LIVE_CONFIG)
        for row in orders.itertuples():
            key = order_key(row)
            prices = (row.entry_price, row.stop_price, row.target_price,
                      row.direction, row.trading_date)
            if key in seen:
                assert prices == seen[key], f"{key} changed after it was confirmed"
            else:
                seen[key] = prices
    assert seen, "the replay produced no orders at all"


@needs_data
def test_the_engine_sends_a_setup_once_and_only_once(day):
    """Sixty ticks over the same confirmed setup must place one order."""
    eng = engine(day)
    for minute in pd.date_range(et("09:30"), et("10:55"), freq="1min"):
        eng.tick(minute)

    assert len(eng.broker.sent) == 1
    sent = eng.broker.sent[0]
    assert sent["limitPrice"] == KNOWN_LIMIT
    assert (sent["limitPrice"] / 0.25) % 1 == 0, "limit price must sit on the tick grid"
    assert sent["side"] == 1, "the known setup is a short"
    assert sent["stopLossBracket"]["ticks"] > 0
    assert sent["takeProfitBracket"]["ticks"] > 0


@needs_data
def test_nothing_is_sent_before_the_setup_confirms(day):
    eng = engine(day)
    for minute in pd.date_range(et("09:30"), et("09:56"), freq="1min"):
        eng.tick(minute)
    assert eng.broker.sent == []


@needs_data
def test_the_order_goes_out_the_instant_the_setup_confirms(day):
    """No bar of lag between the signal being knowable and the order resting.

    The setup confirms at 09:57 -- the close of the 09:56 bar. At 09:57:02 the
    engine has that bar, and ``backtest/engine.py`` opens its fill window at
    exactly 09:57:00, so the two now agree to within the poll offset.

    Getting here took fixing three separate places where a value was read off
    "the bars I happen to have" instead of off the session's schedule
    (``min_session_bars``, the CHoCH deadline, and ``minute_cutoff``). Each one
    cost a bar, and a bar is expensive: fills inside the confirming bar are
    14.3% of trades and $4,209 of $16,409 over 2024-2026. If this test starts
    failing at 09:57 and passing at 09:58, one of those three has regressed.
    """
    eng = engine(day)
    eng.tick(et("09:56"))
    assert eng.broker.sent == [], "the 09:56 bar has not closed at 09:56"

    eng.tick(et("09:57"))
    assert len(eng.broker.sent) == 1, "and it must go out the moment it has"

    order = eng.broker.sent[0]
    assert order["limitPrice"] == KNOWN_LIMIT


# --------------------------------------------------------------------------
# the entry deadline, the flat, and finishing

#: A deadline early enough that the known 09:57 setup is placed before it.
EARLY = 10 * 60


def to_deadline(eng, first="09:30", last="10:05"):
    for minute in pd.date_range(et(first), et(last), freq="1min"):
        eng.tick(minute)


@needs_data
def test_the_deadline_cancels_what_has_not_filled(day):
    """An order left resting when the process exits can fill hours later,
    unattended, against a stop and target priced for a different market."""
    eng = engine(day, cutoff_minute=EARLY)
    to_deadline(eng, last="09:59")
    assert eng.outstanding, "expected a resting order before the deadline"

    eng.tick(et("10:00"))

    assert eng.past_deadline
    assert eng.broker.cancelled, "the resting order was not cancelled"
    assert eng.outstanding == {}


@needs_data
def test_no_new_orders_after_the_deadline(day):
    eng = engine(day, cutoff_minute=9 * 60 + 45)
    to_deadline(eng, last="10:55")
    assert eng.broker.sent == [], "the setup confirms at 09:57, after this deadline"


@needs_data
def test_an_order_that_already_filled_is_not_cancelled(day, tmp_path):
    """A filled entry has a live position behind it; its id is not ours to cancel.

    Cancelling blind would make every filled trade log an error at the
    deadline, and once errors there are routine, a cancel that really did fail
    -- leaving an order resting overnight -- stops being visible.
    """
    journal = Journal(tmp_path / "j.jsonl")
    eng = engine(day, cutoff_minute=EARLY)
    eng.journal = journal
    to_deadline(eng, last="09:59")
    (order_id,) = eng.outstanding.values()

    eng.broker.filled.add(order_id)          # the entry got hit
    eng.tick(et("10:00"))

    assert eng.broker.cancelled == [], "a filled order must not be cancelled"
    assert eng.outstanding == {}
    events = [row["event"] for row in journal.read()]
    assert "no_longer_resting" in events and "cancel_failed" not in events


@needs_data
def test_an_unreadable_order_book_cancels_everything_sent(day, tmp_path):
    """When the engine cannot see what is resting, it errs towards cancelling."""
    from bridge.topstepx import BrokerError

    journal = Journal(tmp_path / "j.jsonl")
    eng = engine(day, cutoff_minute=EARLY)
    eng.journal = journal
    to_deadline(eng, last="09:59")

    def boom():
        raise BrokerError("searchOpen is unavailable")

    eng.broker.open_orders = boom
    eng.tick(et("10:00"))

    assert eng.broker.cancelled, "an unreadable book must not mean doing nothing"
    assert "open_orders_failed" in [row["event"] for row in journal.read()]


@needs_data
def test_a_failed_cancel_is_recorded_rather_than_swallowed(day, tmp_path):
    """An order still live past the deadline is the thing to shout about."""
    from bridge.topstepx import BrokerError

    journal = Journal(tmp_path / "j.jsonl")
    eng = engine(day, cutoff_minute=EARLY)
    eng.journal = journal
    to_deadline(eng, last="09:59")

    def boom(order_id):
        raise BrokerError("no")

    eng.broker.cancel = boom
    eng.tick(et("10:00"))

    assert "cancel_failed" in [row["event"] for row in journal.read()]
    assert eng.outstanding, "a cancel that failed must not be forgotten"
    assert not eng.finished_clean, "and the exit code must not say all is well"


# --------------------------------------------------------------------------
# finishing: a statement about the account, not about the clock

@needs_data
def test_the_day_ends_when_nothing_is_left_open(day):
    """The whole point: stop on done, not at an hour someone chose."""
    eng = engine(day, cutoff_minute=EARLY)
    to_deadline(eng, last="09:59")
    assert not eng.closed, "a resting order is not a finished day"

    eng.tick(et("10:00"))          # deadline cancels it, and that is clean look 1
    assert not eng.closed, "one clean look is not enough"

    eng.tick(et("10:01"))          # clean look 2
    assert eng.closed and eng.finished_clean


@needs_data
def test_an_open_position_keeps_the_engine_up(day):
    """The bracket is the broker's, but the day is not over while it is live."""
    eng = engine(day, cutoff_minute=EARLY)
    to_deadline(eng, last="09:59")
    eng.broker.position_size = 4          # the entry filled

    for minute in pd.date_range(et("10:00"), et("10:10"), freq="1min"):
        eng.tick(minute)
    assert not eng.closed, "a live position must keep the process alive"

    eng.broker.position_size = 0          # the bracket took it out
    eng.tick(et("10:11"))
    eng.tick(et("10:12"))
    assert eng.closed and eng.finished_clean


def test_a_query_that_fails_is_never_a_finished_day():
    """Not knowing is not the same as nothing being there."""
    from bridge.topstepx import BrokerError

    conf = cfg(cutoff_minute=9 * 60)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")      # 09:30 ET, past it
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=Journal(None), risk_usd=1000.0)

    def boom():
        raise BrokerError("searchOpen is unavailable")

    broker.open_positions = boom
    for _ in range(5):
        eng.tick(now)
    assert not eng.closed, "an unanswered question must keep the machine awake"


def test_a_clean_run_of_checks_must_be_consecutive():
    """A position reappearing resets the count rather than topping it up."""
    conf = cfg(cutoff_minute=9 * 60)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=Journal(None), risk_usd=1000.0)

    eng.tick(now)                                   # clean: 1
    broker.position_size = 2
    eng.tick(now)                                   # not clean: back to 0
    assert not eng.closed
    broker.position_size = 0
    eng.tick(now)                                   # clean: 1 again
    assert not eng.closed, "the earlier clean check must not still count"
    eng.tick(now)                                   # clean: 2
    assert eng.closed


def test_the_flat_time_closes_an_open_position(tmp_path):
    """Five of 550 out-of-sample trades reach 16:00 still open, and those are
    the ones with nobody watching."""
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(cutoff_minute=9 * 60, flat_minute=9 * 60 + 30)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")      # 09:30 ET
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    broker.position_size = 3
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)

    eng.tick(now)

    assert broker.closed_positions == 1
    assert broker.position_size == 0
    assert "flattened" in [row["event"] for row in journal.read()]


def test_the_flat_time_sends_nothing_when_flat(tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(cutoff_minute=9 * 60, flat_minute=9 * 60 + 30)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)

    eng.tick(now)

    assert broker.closed_positions == 0
    assert "flattened" not in [row["event"] for row in journal.read()]


def test_the_journal_says_which_account_it_ran_on(tmp_path):
    """Practice and Combine are the same program writing the same file.

    The go-live sequence is "prove it on Practice, then point it at the
    Combine", so a journal that cannot say which side produced it is unreadable
    exactly when it matters -- when a reconciliation looks wrong.
    """
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(account_id=778899, live=True)
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal,
                     risk_usd=250.0)

    eng.announce()

    (row,) = journal.read()
    assert row["event"] == "session_start"
    assert row["account_id"] == 778899
    assert row["preset"] == "Topstep 50K"
    assert row["risk_usd"] == 250.0
    assert row["live"] is True
    assert row["contract_id"] == "CON.F.US.MNQ.Z26"


def test_a_dry_run_says_so(tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(live=False)
    LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal,
               risk_usd=1000.0).announce()
    assert journal.read()[0]["live"] is False


def test_the_session_header_carries_no_credentials(tmp_path):
    """A journal is a file that gets copied into issues and screenshots.

    Asserted rather than left to a reading of the code: the obvious way to write
    this line is ``asdict(cfg)``, which would put the API key and the webhook
    secret in every run.
    """
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(api_key="SUPERSECRETKEY123", webhook_secret="hunter2-and-friends",
               username="alice")
    LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal,
               risk_usd=1000.0).announce()

    blob = (tmp_path / "j.jsonl").read_text()
    for secret in ("SUPERSECRETKEY123", "hunter2-and-friends", "alice"):
        assert secret not in blob, f"{secret} reached the journal"


def test_the_bridge_clock_matches_the_strategy(monkeypatch):
    """Two statements of one schedule are only safe while they agree."""
    for name in ("TOPSTEPX_USERNAME", "TOPSTEPX_API_KEY"):
        monkeypatch.setenv(name, "x")
    conf = Config.from_env()
    assert conf.cutoff_minute == LTFSweepConfig().entry_deadline
    assert conf.flat_minute == LTFSweepConfig().exit_minute


# --------------------------------------------------------------------------
# stale bars

def frame(last_ts: pd.Timestamp, n: int = 5) -> pd.DataFrame:
    ts = pd.date_range(end=last_ts, periods=n, freq="1min", tz="UTC")
    return pd.DataFrame({"ts": ts, "open": 100.0, "high": 101.0, "low": 99.0,
                         "close": 100.5, "volume": 10.0})


def test_fresh_bars_are_accepted():
    now = pd.Timestamp("2026-09-01 14:00", tz="UTC")
    eng = LiveEngine(cfg=cfg(), broker=DryRunBroker(cfg()), journal=Journal(None),
                     risk_usd=1000.0)
    assert eng.stale_reason(frame(now - pd.Timedelta(minutes=1)), now) is None


def test_a_delayed_feed_stops_the_engine():
    """A ten-minute-delayed feed produces signals that all look normal."""
    now = pd.Timestamp("2026-09-01 14:00", tz="UTC")
    eng = LiveEngine(cfg=cfg(), broker=DryRunBroker(cfg()), journal=Journal(None),
                     risk_usd=1000.0)
    why = eng.stale_reason(frame(now - pd.Timedelta(minutes=10)), now)
    assert why and "old" in why


def test_bars_stamped_at_the_close_are_refused():
    """A closed 1-minute bar stamped at its open cannot be under a minute old.

    If it is, the feed stamps at the close and every signal sits one bar out of
    place. Guessing which convention is in use would be a silent one-bar shift
    in both directions.
    """
    now = pd.Timestamp("2026-09-01 14:00", tz="UTC")
    eng = LiveEngine(cfg=cfg(), broker=DryRunBroker(cfg()), journal=Journal(None),
                     risk_usd=1000.0)
    why = eng.stale_reason(frame(now), now)
    assert why and "close" in why


def test_a_dead_feed_still_ends_the_session():
    """The cutoff has to outrank the feed check, not queue behind it.

    A feed that stops publishing is precisely when an order must not be left
    resting with nobody watching. If staleness returned first, a broken feed
    would postpone the very step that cancels -- and the process would sit there
    holding a live limit order until someone noticed.
    """
    from bridge.topstepx import Order

    conf = cfg(cutoff_minute=9 * 60 + 30)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")           # 09:30 ET
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(hours=2)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=Journal(None), risk_usd=1000.0)

    # A real resting order, so the broker's book agrees it exists.
    placed = broker.place(Order(side="sell", size=1, entry=100.0, stop=110.0,
                                target=90.0))
    eng.outstanding["stuck"] = placed["orderId"]

    eng.tick(now)
    assert broker.cancelled == [placed["orderId"]], "stale bars must not block the deadline"

    eng.tick(now)
    assert eng.closed, "a stale feed must not hold the session open"


def test_no_bars_at_all_is_not_silence():
    now = pd.Timestamp("2026-09-01 14:00", tz="UTC")
    eng = LiveEngine(cfg=cfg(), broker=DryRunBroker(cfg()), journal=Journal(None),
                     risk_usd=1000.0)
    assert eng.stale_reason(pd.DataFrame(), now) == "no bars returned"


def test_a_stale_tick_places_nothing_and_says_why(tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg()
    now = pd.Timestamp("2026-09-01 14:00", tz="UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=30)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)

    assert eng.tick(now) == []
    assert broker.sent == []
    assert [row["event"] for row in journal.read()] == ["stale_feed"]


# --------------------------------------------------------------------------
# the request the bar feed actually sends

def test_partial_bars_are_never_requested():
    """``confirmed_at`` at the API boundary: a bar with no close has no signal."""
    body = bars_payload(cfg(), pd.Timestamp("2026-09-01 13:30", tz="UTC"),
                        pd.Timestamp("2026-09-01 15:00", tz="UTC"))
    assert body["includePartialBar"] is False
    assert body["unit"] == 2 and body["unitNumber"] == 1
    assert body["startTime"] == "2026-09-01T13:30:00Z"


def test_the_data_subscription_follows_the_account():
    """A practice account on the live feed gets an empty array, not an error."""
    now = pd.Timestamp.now(tz="UTC")
    assert bars_payload(cfg(live_data=False), now, now)["live"] is False
    assert bars_payload(cfg(live_data=True), now, now)["live"] is True


def test_bars_come_back_oldest_first_whatever_the_order_sent():
    out = parse_bars({"bars": [
        {"t": "2026-09-01T14:02:00Z", "o": 3, "h": 3, "l": 3, "c": 3, "v": 1},
        {"t": "2026-09-01T14:00:00Z", "o": 1, "h": 1, "l": 1, "c": 1, "v": 1},
        {"t": "2026-09-01T14:01:00Z", "o": 2, "h": 2, "l": 2, "c": 2, "v": 1},
    ]})
    assert list(out["open"]) == [1.0, 2.0, 3.0]
    assert out["ts"].is_monotonic_increasing


def test_an_empty_response_is_an_empty_frame_not_a_crash():
    out = parse_bars({"bars": [], "success": True})
    assert out.empty and list(out.columns) == ["ts", "open", "high", "low", "close", "volume"]


# --------------------------------------------------------------------------
# small pieces

def test_the_trading_day_starts_at_the_previous_evening_roll():
    """The 15m pools are built before the open, so the fetch must reach back."""
    morning = pd.Timestamp("2026-09-01 09:35", tz=NY).tz_convert("UTC")
    assert day_start(morning).tz_convert(NY) == pd.Timestamp("2026-08-31 18:00", tz=NY)

    evening = pd.Timestamp("2026-09-01 19:10", tz=NY).tz_convert("UTC")
    assert day_start(evening).tz_convert(NY) == pd.Timestamp("2026-09-01 18:00", tz=NY)


def test_et_minute_reads_new_york_not_utc():
    assert et_minute(pd.Timestamp("2026-09-01 13:30", tz="UTC")) == 9 * 60 + 30


def test_size_comes_from_the_stop_distance():
    conf = cfg()
    assert position_size(100.0, 90.0, conf, 1000.0) == 50   # 10 pts x $2 = $20
    assert position_size(100.0, 100.0, conf, 1000.0) == 0   # no stop, no size


def test_the_loop_stops_once_the_session_closes():
    """The runner must exit at the cutoff rather than spin until killed."""
    conf = cfg(cutoff_minute=9 * 60 + 31)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    eng = LiveEngine(cfg=conf, broker=broker, journal=Journal(None), risk_usd=1000.0)

    minutes = itertools.count()

    def clock():
        return now + pd.Timedelta(minutes=next(minutes))

    run(eng, sleep=lambda _s: None, now=clock)
    assert eng.closed


# --- an empty answer has to be proven before it is believed ---------------

def test_an_unproven_empty_book_never_ends_the_day_clean(tmp_path):
    """ARTIFACT_CLASSES class 3: empty may be a wrong request, not a flat account."""
    conf = cfg(cutoff_minute=EARLY, flat_minute=10 * 60 + 5)
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf),
                     journal=Journal(tmp_path / "j.jsonl"), risk_usd=900.0,
                     empty_proven=False)
    eng.past_deadline = True
    for minute in pd.date_range(et("10:00"), et("10:06"), freq="1min"):
        eng.tick(minute)
    assert eng.closed and not eng.finished_clean, "stop at the flat time, exit non-zero"
    events = [row["event"] for row in eng.journal.read()]
    assert "empty_unproven" in events and "session_end_unproven" in events


def test_an_unproven_empty_book_at_the_deadline_cancels_everything(tmp_path):
    conf = cfg(cutoff_minute=EARLY)
    broker = DryRunBroker(conf)
    eng = LiveEngine(cfg=conf, broker=broker, journal=Journal(tmp_path / "j.jsonl"),
                     risk_usd=900.0, empty_proven=False)
    eng.outstanding = {"k": 77}
    broker.open_orders = lambda: []          # looks flat; is it?
    eng.close_out(et("10:00"))
    assert broker.cancelled == [77]
    assert "open_orders_unproven" in [r["event"] for r in eng.journal.read()]


def _probe_setup(tmp_path):
    from bridge.roundtrip import proof_holds, prove
    conf = cfg()
    ts = pd.date_range("2026-11-02 14:00", periods=5, freq="1min", tz="UTC")
    bars = pd.DataFrame({"ts": ts, "open": 25000.0, "high": 25001.0,
                         "low": 24999.0, "close": 25000.0, "volume": 10})
    broker = DryRunBroker(conf, bars=bars)
    now = lambda: ts[-1] + pd.Timedelta(minutes=2)   # noqa: E731
    return conf, broker, prove, proof_holds, now


def test_the_roundtrip_writes_a_proof_when_the_book_answers(tmp_path):
    cfg, broker, prove, proof_holds, now = _probe_setup(tmp_path)
    path = tmp_path / "proof.json"
    assert prove(cfg, broker, Journal(tmp_path / "j.jsonl"), path=path,
                 sleep=lambda s: None, now=now)
    assert proof_holds(cfg, path)
    assert broker.sent[0]["limitPrice"] == 17500.0 and broker.cancelled
    import dataclasses
    assert not proof_holds(dataclasses.replace(cfg, contract_id="CON.F.US.MNQ.H27"), path)
    assert not proof_holds(dataclasses.replace(cfg, account_id=2), path)


def test_the_roundtrip_refuses_when_our_order_never_shows(tmp_path):
    """The failure it exists for: success, empty list, order really resting."""
    cfg, broker, prove, proof_holds, now = _probe_setup(tmp_path)
    broker.open_orders = lambda: [{"id": -1, "contractId": "CON.F.US.MNQ.Z26 "}]
    path = tmp_path / "proof.json"
    assert not prove(cfg, broker, Journal(tmp_path / "j.jsonl"), path=path,
                     sleep=lambda s: None, now=now)
    assert not path.exists() and broker.cancelled, "probe cancelled, no proof"


def test_the_flat_time_flattens_blind_when_positions_cannot_be_read(tmp_path):
    """2026-11-30: CrossTrade reset every positions read while a short was open. Unreadable is not flat."""
    from bridge.topstepx import BrokerError

    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg(cutoff_minute=9 * 60, flat_minute=9 * 60 + 30)
    now = pd.Timestamp("2026-09-01 13:30", tz="UTC")
    broker = DryRunBroker(conf, bars=frame(now - pd.Timedelta(minutes=1)))
    broker.position_size = 2

    def boom():
        raise BrokerError("GET /positions -> [WinError 10054] connection reset")

    broker.open_positions = boom
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)
    eng.tick(now)

    assert broker.closed_positions == 1
    rows = journal.read()
    assert [r["blind"] for r in rows if r["event"] == "flattened"] == [True]
    assert any(r["event"] == "flatten_check_failed" for r in rows)


@needs_data
def test_a_placed_order_records_its_timing(day, tmp_path):
    """Order timing is the risk that matters most (docs/PREREG_FILL_BOUND_20261127.md): every order gets a row."""
    journal = Journal(tmp_path / "j.jsonl")
    conf = cfg()
    broker = DryRunBroker(conf, bars=day[["ts", "open", "high", "low", "close", "volume"]])
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)
    eng.tick(et(KNOWN_CONFIRM_ET) + pd.Timedelta(minutes=1))
    rows = [r for r in journal.read() if r["event"] == "order_timing"]
    assert len(rows) == 1
    r = rows[0]
    assert r["key"].startswith(r["valid_from"]) and isinstance(r["latency_s"], float)


# --------------------------------------------------------------------------
# restart in the middle of a session (bridge/live.py LiveEngine.recover)

def _restart(day, journal, **over):
    eng = engine(day, **over)
    eng.journal = journal
    eng.announce()
    return eng


@needs_data
def test_a_restart_after_the_entry_never_sends_it_twice(day, tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    first = _restart(day, journal)
    for minute in pd.date_range(et("09:30"), et("09:58"), freq="1min"):
        first.tick(minute)
    assert len(first.broker.sent) == 1
    (key, oid), = first.outstanding.items()

    second = _restart(day, journal)                 # the process died and came back
    row = second.recover(et("09:59"))
    assert row["handled"] == [key]
    assert second.outstanding == {key: oid}
    for minute in pd.date_range(et("09:59"), et("10:30"), freq="1min"):
        second.tick(minute)
    assert second.broker.sent == [], "the recovered setup was sent a second time"
    assert "recovered" in [r["event"] for r in journal.read()]


@needs_data
def test_a_restart_still_cancels_the_first_runs_order_at_the_deadline(day, tmp_path):
    journal = Journal(tmp_path / "j.jsonl")
    first = _restart(day, journal, cutoff_minute=EARLY)
    for minute in pd.date_range(et("09:30"), et("09:58"), freq="1min"):
        first.tick(minute)
    (oid,) = first.outstanding.values()

    second = _restart(day, journal, cutoff_minute=EARLY)
    second.broker.sent = list(first.broker.sent)     # same account: the order is still resting there
    second.recover(et("09:59"))
    second.tick(et("10:00"))
    assert oid in second.broker.cancelled


def test_rows_from_another_account_or_yesterday_are_ignored(tmp_path):
    import json
    conf = cfg()
    journal = Journal(tmp_path / "j.jsonl")
    rows = [
        {"ts": "2026-08-31T13:00:00+00:00", "event": "session_start", "account_id": 1, "account_name": conf.account_name,
         "contract_id": conf.contract_id, "live": False},
        {"ts": "2026-08-31T14:00:00+00:00", "event": "placed", "key": "yesterday|sell", "broker": {"orderId": -1}},
        {"ts": "2026-09-01T13:00:00+00:00", "event": "session_start", "account_id": 2, "account_name": conf.account_name,
         "contract_id": conf.contract_id, "live": False},
        {"ts": "2026-09-01T14:00:00+00:00", "event": "placed", "key": "other-account|sell", "broker": {"orderId": -1}},
    ]
    journal.path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal, risk_usd=1000.0)
    row = eng.recover(et("09:59"))
    assert row["handled"] == [] and eng.handled == set() and not eng.entries_blocked


def test_an_unknown_open_position_at_start_blocks_new_entries(tmp_path):
    conf = cfg()
    broker = DryRunBroker(conf)
    broker.position_size = 2
    journal = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=broker, journal=journal, risk_usd=1000.0)
    eng.recover(et("09:40"))
    assert eng.entries_blocked
    assert "startup_found_open" in [r["event"] for r in journal.read()]


def test_a_clean_start_changes_nothing(tmp_path):
    conf = cfg()
    journal = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal, risk_usd=1000.0)
    eng.recover(et("09:40"))
    assert not eng.entries_blocked and eng.handled == set() and journal.read() == []


def test_an_unexpected_error_in_one_tick_does_not_end_the_session(tmp_path):
    conf = cfg()
    journal = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal, risk_usd=1000.0)
    calls = {"n": 0}

    def tick(now):
        calls["n"] += 1
        if calls["n"] <= 2:
            raise KeyError("odd bar payload")
        eng.closed = True
        return []
    eng.tick = tick
    t = [et("09:40")]
    run(eng, sleep=lambda s: t.__setitem__(0, t[0] + pd.Timedelta(seconds=max(s, 1))), now=lambda: t[0])
    assert calls["n"] == 3
    assert [r["event"] for r in journal.read()].count("tick_crash") == 2


def test_repeated_errors_cancel_what_is_resting_and_stop(tmp_path):
    import bridge.live as L
    conf = cfg()
    journal = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf), journal=journal, risk_usd=1000.0)
    eng.outstanding = {"k|sell": -1}
    eng.broker.sent = [{}]

    def tick(now):
        raise RuntimeError("boom")
    eng.tick = tick
    t = [et("09:40")]
    run(eng, sleep=lambda s: t.__setitem__(0, t[0] + pd.Timedelta(seconds=max(s, 1))), now=lambda: t[0])
    events = [r["event"] for r in journal.read()]
    assert events.count("tick_crash") == L.MAX_TICK_CRASHES and "gave_up" in events
    assert -1 in eng.broker.cancelled and not eng.finished_clean


class _FlakyPlace(DryRunBroker):
    """place() raises after (optionally) the order reached the broker."""
    reached: bool = True
    fail_reads: bool = False

    def place(self, order):
        from bridge.topstepx import BrokerError
        if self.reached:
            super().place(order)
        raise BrokerError("Order/place -> timed out")

    def open_orders(self):
        from bridge.topstepx import BrokerError
        if self.fail_reads:
            raise BrokerError("unreadable")
        return super().open_orders()


def _flaky_engine(day, tmp_path, **flags):
    conf = cfg()
    b = _FlakyPlace(conf, bars=day[["ts", "open", "high", "low", "close", "volume"]])
    for k, v in flags.items():
        setattr(b, k, v)
    return LiveEngine(cfg=conf, broker=b, journal=Journal(tmp_path / "j.jsonl"), risk_usd=1000.0)


@needs_data
def test_a_timed_out_order_that_reached_the_broker_is_not_sent_again(day, tmp_path):
    eng = _flaky_engine(day, tmp_path, reached=True)
    for minute in pd.date_range(et("09:30"), et("10:10"), freq="1min"):
        eng.tick(minute)
    assert len(eng.broker.sent) == 1, "the order reached the broker once; a retry would double it"
    assert eng.outstanding, "the found order must still be cancelled at the deadline"
    assert "placed_unconfirmed" in [r["event"] for r in eng.journal.read()]


@needs_data
def test_a_refused_order_is_retried_when_the_account_is_clean(day, tmp_path):
    eng = _flaky_engine(day, tmp_path, reached=False)
    for minute in pd.date_range(et("09:30"), et("09:59"), freq="1min"):
        eng.tick(minute)
    assert eng.broker.sent == [] and not eng.handled, "nothing reached the broker, so the setup stays open for a retry"


@needs_data
def test_an_unreadable_account_after_a_failed_order_means_no_retry(day, tmp_path):
    eng = _flaky_engine(day, tmp_path, reached=False, fail_reads=True)
    for minute in pd.date_range(et("09:30"), et("09:59"), freq="1min"):
        eng.tick(minute)
    assert eng.handled
    assert "place_outcome_unknown" in [r["event"] for r in eng.journal.read()]


# --------------------------------------------------------------------------
# inactivity warning (#848: Lucid deletes an account after 30 idle days, TTP breaches after 21)

def _idle_engine(tmp_path, rows):
    import json as _json
    path = tmp_path / "j.jsonl"
    path.write_text("".join(_json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    conf = cfg()
    empty = pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])
    return LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=empty), journal=Journal(path), risk_usd=1000.0), path


def test_an_account_idle_for_18_days_raises_an_inactivity_warning(tmp_path):
    now = pd.Timestamp("2026-12-20 14:00", tz="UTC")
    rows = [{"ts": "2026-11-20T14:00:00+00:00", "event": "session_start", "account_id": 1, "account_name": None},
            {"ts": "2026-11-25T15:00:00+00:00", "event": "position_seen", "account_id": 1, "account_name": None},
            {"ts": "2026-12-20T14:00:00+00:00", "event": "session_start", "account_id": 1, "account_name": None}]
    eng, path = _idle_engine(tmp_path, rows)
    assert round(eng.inactivity_check(now)) == 25
    assert any(r["event"] == "inactivity_warning" for r in Journal(path).read())


def test_a_recent_position_means_no_warning(tmp_path):
    now = pd.Timestamp("2026-12-20 14:00", tz="UTC")
    rows = [{"ts": "2026-11-01T14:00:00+00:00", "event": "session_start", "account_id": 1, "account_name": None},
            {"ts": "2026-12-15T15:00:00+00:00", "event": "position_seen", "account_id": 1, "account_name": None}]
    eng, path = _idle_engine(tmp_path, rows)
    assert eng.inactivity_check(now) < 18
    assert not any(r["event"] == "inactivity_warning" for r in Journal(path).read())


def test_another_accounts_position_does_not_count(tmp_path):
    now = pd.Timestamp("2026-12-20 14:00", tz="UTC")
    rows = [{"ts": "2026-11-01T14:00:00+00:00", "event": "session_start", "account_id": 1, "account_name": None},
            {"ts": "2026-12-15T15:00:00+00:00", "event": "position_seen", "account_id": 2, "account_name": None}]
    eng, path = _idle_engine(tmp_path, rows)
    assert eng.inactivity_check(now) > 40


# --------------------------------------------------------------------------
# orphan exits (2026-12-10): a position closed outside the bot (Lucid DLL liquidation, hand close) leaves the NT8
# OCO stop/target working; a later touch would open a new, unprotected position.

class _OrphanBroker:
    def __init__(self, orders, positions):
        self.orders, self.positions, self.flattens = orders, positions, 0

    def open_orders(self):
        return list(self.orders)

    def open_positions(self):
        return list(self.positions)

    def close_position(self):
        self.flattens += 1
        self.orders = []
        return {"success": True}


def _orphan_engine(broker_name, orders, positions, outstanding=None):
    conf = cfg(broker=broker_name)
    b = _OrphanBroker(orders, positions)
    eng = LiveEngine(cfg=conf, broker=b, journal=Journal(None), risk_usd=1300.0)
    eng.handled = {"k"}
    eng.outstanding = dict(outstanding or {})
    return eng, b


EXIT_ROWS = [{"id": "oco-stop", "contractId": "CON.F.US.MNQ.Z26"}, {"id": "oco-tgt", "contractId": "CON.F.US.MNQ.Z26"}]


def test_leftover_exit_orders_on_a_flat_account_are_swept_after_three_checks():
    eng, b = _orphan_engine("crosstrade", EXIT_ROWS, [])
    for i in range(2):
        assert not eng.day_done(et("11:00") + pd.Timedelta(minutes=i)) and b.flattens == 0
    eng.day_done(et("11:02"))
    assert b.flattens == 1 and b.orders == []


def test_a_resting_entry_on_a_flat_account_is_not_an_orphan():
    eng, b = _orphan_engine("crosstrade", [{"id": "e1", "contractId": "CON.F.US.MNQ.Z26"}], [], {"k|sell": "e1"})
    for i in range(5):
        eng.day_done(et("10:00") + pd.Timedelta(minutes=i))
    assert b.flattens == 0


def test_exit_orders_with_a_position_open_are_left_alone():
    eng, b = _orphan_engine("crosstrade", EXIT_ROWS, [{"contractId": "CON.F.US.MNQ.Z26", "size": 4}])
    for i in range(5):
        eng.day_done(et("10:00") + pd.Timedelta(minutes=i))
    assert b.flattens == 0


def test_one_flat_reading_between_two_held_readings_does_not_sweep():
    eng, b = _orphan_engine("crosstrade", EXIT_ROWS, [])
    eng.day_done(et("10:00"))
    eng.day_done(et("10:01"))
    b.positions = [{"contractId": "CON.F.US.MNQ.Z26", "size": 4}]
    eng.day_done(et("10:02"))
    b.positions = []
    eng.day_done(et("10:03"))
    assert b.flattens == 0 and eng.orphan_checks == 1


def test_topstepx_brackets_are_not_swept():
    eng, b = _orphan_engine("topstepx", EXIT_ROWS, [])
    for i in range(5):
        eng.day_done(et("10:00") + pd.Timedelta(minutes=i))
    assert b.flattens == 0


def test_flat_at_the_close_with_leftover_exits_sweeps_them():
    eng, b = _orphan_engine("crosstrade", EXIT_ROWS, [])
    eng.flatten(et("16:00"))
    assert b.flattens == 1 and b.orders == []
