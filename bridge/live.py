"""Local signal engine: bars in from TopstepX, orders out to TopstepX.

    uv run python -m bridge.live              # dry run, the default
    uv run python -m bridge.live --live       # actually send orders

Topstep's written answer of 2026-09-10 says every order must originate from the
personal device, and that VPS, VPNs and remote servers are prohibited from
placing, modifying, cancelling or routing them. That rules out running this on a
hosted box, and it also removes the reason to involve TradingView: a chart on
someone else's server pushing a webhook to a tunnel is a lot of moving parts to
end up back on this machine. The bars come from the same connection the orders
go out on, and ``strategies/ltf_sweep.py`` -- the code the backtest actually ran
-- decides. There is no second implementation to keep in step.

Once a minute:

    1. pull the trading day's 1-minute bars, closed ones only
    2. run the research engine over them
    3. send any order whose confirmation has passed and that is not already out
    4. at 15:30 stop placing and cancel what has not filled; at 16:00 flatten
    5. stop as soon as nothing of ours is open, whatever the clock says

**It stops when the day's work is finished, not at a chosen hour.** Every fixed
cutoff considered was a number picked by looking at its own P&L, and the two
halves of the history disagreed about which was best -- so the model runs its
full declared session, and the process simply exits once the setup is resolved
and no order or position is left. Measured over 697 days that is a median of
11:16 ET and an average of 2.8 hours awake against 6.6 for sitting until the
close. ``main`` returns 0 only on a clean finish, so a shutdown belongs in a
wrapper -- ``python -m bridge.live --live && shutdown /h`` -- and never in here:
a shutdown that fires from inside trading code takes the screen with it, and
you never find out why.

Four things here are load-bearing, and each fails silently if it is wrong:

**Closed bars only.** ``includePartialBar`` is false in ``bars_payload``. A bar
still forming has no close, and every detector in ``ict/`` keys off the close of
the last bar it depended on.

**The engine must be replay-stable.** Step 2 re-runs over a growing frame, so an
order that changed its entry after being sent would leave a live order at a
price nothing will ever cancel -- the orphan order that made trades appear at
identical prices hours outside the session in Pine v4. ``confirmed_at`` is what
makes this safe, and ``tests/test_live.py`` replays a real day minute by minute
to prove it rather than trusting the argument.

**Bars must be fresh.** A feed running ten minutes behind still draws, still
produces signals, and still fills orders -- at prices the market left. Stale
bars stop the engine instead.

**Unfilled orders must be cancelled at the deadline.** A resting limit left
behind when this process exits will sit at the broker until the session ends and
can fill hours later, against a stop and target computed for a market that no
longer exists.
"""

from __future__ import annotations

import argparse
import logging
import time
from dataclasses import dataclass, field

import pandas as pd

from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

from .config import Config
from .execute import BLOCKED, ERROR, Decision, clamp_note, place_sized
from .guards import AccountState
from .hedge import HedgeRegistry, HedgeRegistryError
from .poslink import PosLink, PosLinkError
from .journal import DEFAULT_PATH, Journal
from . import signals
from .notify import Notifier
from .cme_calendar import day_deadlines
from .topstepx import BrokerError, DryRunBroker, TopstepXBroker, bracket_ticks, snap_entry


def make_broker(cfg: Config, *, live: bool, journal=None):
    """The connector for ``cfg.broker``. ``live=False`` never sends an order.

    A TopstepX dry run is fully offline (``DryRunBroker``). A CrossTrade dry run reads real bars, orders and
    positions through CrossTrade and records its orders instead of sending them.
    """
    if cfg.broker == "crosstrade":
        from .crosstrade import CrossTradeBroker
        return CrossTradeBroker(cfg, dry_run=not live, journal=journal, poll_s=cfg.protect_poll_s)
    return TopstepXBroker(cfg) if live else DryRunBroker(cfg)

log = logging.getLogger("bridge.live")

NY = "America/New_York"

#: The session guard in LTFSweepConfig is a data sanity check for the backtest,
#: where it drops 1 of 3,625 days. Replayed minute by minute it means something
#: else: a real session has 30 bars at 10:00, and the default of 60 would hold
#: every signal until 10:29 -- 32 minutes late, measured on 2026-09-01.
#: #866: the take-profit multiple is an opt-in setting. BRIDGE_TARGET_R unset (or 1.0) is the friend's frozen 1:1 rule;
#: 0.75 is the #866 result (passed every registered check, but a change to his rule: Jx's decision).
LIVE_CONFIG = LTFSweepConfig(min_session_bars=0, target_r=float(__import__("os").environ.get("BRIDGE_TARGET_R") or 1.0))

#: How far back to ask for bars. The 15-minute liquidity pools are built from
#: candles before the open, so starting at 09:30 would price the first sweeps
#: against pools that do not exist yet. The CME day rolls at 18:00 ET.
SESSION_ROLL_HOUR = 18

#: Seconds past the minute to wake. The backtest opens its fill window at the
#: confirmation instant -- the close of one bar and the open of the next -- so
#: every second spent waiting is a second of that bar given away. Fills inside
#: the confirming bar are 14.3% of trades and $4,209 of $16,409 over 2024-2026,
#: which is what this offset is protecting. It used to be a whole bar, not a
#: couple of seconds, because three separate places read a deadline off the
#: bars in hand rather than off the session's schedule.
POLL_OFFSET_S = 2.0

#: If the bar that just closed has not been published yet, try again inside the
#: same minute rather than waiting for the next one -- which would be worse than
#: never having tightened the offset at all.
RETRY_AFTER_S = (3.0, 6.0)
#: Seconds between shared-positions checks while Z has an order or position out (docs/PREREG_HEDGE2_20261217.md).
#: The MT5 EA waits longer than this after its claim before it enters, so Z can answer the claim first.
LINK_EVERY_S = 5.0

#: Consecutive ticks that must agree the day is over before the engine believes
#: it. One is not enough: for a few seconds after an order is accepted, the
#: broker can report neither a resting order nor a position, and a single clean
#: look there would end the session on top of a live order. The costs are not
#: symmetric -- an extra hour awake is electricity, an hour short is an
#: unattended position.
CLEAN_CHECKS_REQUIRED = 2
#: Consecutive minute checks that must see "flat, but exit orders of ours still working" before they are swept
#: (CrossTrade only). NT8's OCO stop/target is a pair of plain orders: if the position is closed by something else --
#: the firm's daily-loss liquidation (Lucid's DLL is on open loss), or a hand close -- the pair stays live and a later
#: touch opens a NEW position with no stop. Three checks ride out the moment between a target fill and the OCO cancel
#: of its stop, and a single bad positions read (CrossTrade, 2026-11-30).
ORPHAN_CHECKS_REQUIRED = 3

#: Journal events that mean a setup was dealt with and must not be sent again after a restart. A broker error is not
#: one of them: that setup is retried, as it would be without a restart.
#: Unexpected errors in a row before the loop cancels what is resting and stops (exit 1, so nothing shuts down).
MAX_TICK_CRASHES = 10
#: Warn when this account's last open position is this many days old. Lucid deletes an account after 30 calendar days
#: without a trade (Active Status Policy 11404632); TTP breaches after 21 (#848). One small trade by hand resets it.
INACTIVITY_WARN_DAYS = 18
#: Alert when an order reaches the broker this long after its bar closed (#843 addendum B: 1 minute late ~ -30%).
LATE_ORDER_S = 45.0

RECOVER_EVENTS = frozenset({"placed", "skipped", "blocked", "blocked_hedge", "blocked_link", "placed_unconfirmed",
                            "place_outcome_unknown"})


def day_start(now: pd.Timestamp) -> pd.Timestamp:
    """18:00 ET on the evening this trading day began."""
    ny = now.tz_convert(NY)
    start = ny.normalize() + pd.Timedelta(hours=SESSION_ROLL_HOUR)
    if ny.hour < SESSION_ROLL_HOUR:
        start -= pd.Timedelta(days=1)
    return start.tz_convert("UTC")


def since_roll(minute: int) -> int:
    """Minutes since the 18:00 ET session roll (0..1439), so deadlines after midnight sort after the evening."""
    return (minute - SESSION_ROLL_HOUR * 60) % 1440


def et_minute(ts: pd.Timestamp) -> int:
    ny = ts.tz_convert(NY)
    return ny.hour * 60 + ny.minute


def premise_price(bars, valid_from):
    """The price the research book tests the entry against: the open of the first bar at or after valid_from
    (engine.simulate), or, while that bar is not in yet, the close of the last bar before it. None if unknown."""
    if bars is None or len(bars) == 0 or valid_from is None:
        return None
    vf = pd.Timestamp(valid_from)
    ts = pd.to_datetime(bars["ts"])
    at = bars[ts >= vf]
    if len(at):
        return float(at["open"].iloc[0]), "open"
    before = bars[ts < vf]
    if len(before):
        return float(before["close"].iloc[-1]), "close"
    return None


def order_key(row) -> str:
    """Stable identity for one setup, so a re-run never sends it twice."""
    return f"{row.valid_from.isoformat()}|{'buy' if row.direction > 0 else 'sell'}"


def position_size(entry: float, stop: float, cfg: Config, risk_usd: float) -> int:
    """Contracts, from a fixed dollar risk and the stop distance."""
    points = abs(entry - stop)
    if points <= 0:
        return 0
    return int(risk_usd / (points * cfg.point_value))


@dataclass
class LiveEngine:
    """One trading day's worth of state. Constructed fresh each session."""

    cfg: Config
    broker: object
    journal: Journal
    risk_usd: float
    state: AccountState = field(default_factory=AccountState)
    #: order key -> broker order id, for the cancel sweep at the cutoff.
    outstanding: dict[str, int] = field(default_factory=dict)
    handled: set[str] = field(default_factory=set)
    closed: bool = False
    #: True only when the day ended with nothing of ours left open. The exit
    #: code follows this, and a shutdown wrapper follows the exit code.
    finished_clean: bool = False
    past_deadline: bool = False
    flattened: bool = False
    _early_noted: bool = False
    _bars: object = None          # the bars of the current tick, for the premise check in send()
    clean_checks: int = 0
    orphan_checks: int = 0
    #: Newest bar seen on the last tick, for the late-publication retry.
    last_bar_ts: pd.Timestamp | None = None
    #: Whether an empty open_orders / open_positions from this account can be
    #: believed (bridge/roundtrip.py). main() sets it from the proof file for
    #: --live; a dry run's broker is our own code, so it is trusted.
    empty_proven: bool = True
    _unproven_noted: bool = False
    #: Shared anti-hedge check across markets (bridge/hedge.py). None = off.
    hedge: HedgeRegistry | None = None
    #: Set by ``recover`` when the account holds something of ours on this contract that today's journal cannot explain.
    #: No new entry is sent while it is set: a second entry on top of an unknown position could double the risk.
    entries_blocked: bool = False
    _history: pd.DataFrame | None = None
    _history_for: pd.Timestamp | None = None
    _position_noted: bool = False
    _news: list | None = None
    _news_noted: set = field(default_factory=set)
    #: Shared positions folder with the CFD bots (bridge/poslink.py, HEDGE2 rule C). None = off.
    poslink: PosLink | None = None
    #: Direction of today's Z order/position (+1/-1), 0 when none; the state last published.
    link_dir: int = 0
    link_state: str = ""

    def recover(self, now: pd.Timestamp) -> dict:
        """Rebuild today's memory after a restart, from the journal and the broker.

        The engine keeps ``handled`` and ``outstanding`` in memory. Without this, a crash and restart after the day's
        entry was placed would send the same entry again (two positions, double the risk), and the deadline sweep
        would not know the first order existed. Only rows from sessions on this account, contract and mode
        (live / dry run), since today's session began, count.
        """
        start = day_start(now)
        handled, outstanding, match = set(), {}, False
        for r in self.journal.read():
            ev = r.get("event")
            if ev == "session_start":
                match = (str(r.get("account_id")) == str(self.cfg.account_id)
                         and r.get("account_name") == self.cfg.account_name
                         and r.get("contract_id") == self.cfg.contract_id
                         and bool(r.get("live")) == bool(self.cfg.live))
                continue
            try:
                ts = pd.Timestamp(r.get("ts"))
                ts = ts.tz_localize("UTC") if ts.tzinfo is None else ts
            except (TypeError, ValueError):
                continue
            if not match or ts < start:
                continue
            key = r.get("key")
            if not key:
                continue
            if ev in RECOVER_EVENTS:
                handled.add(key)
            if ev == "placed" and r.get("side") in ("buy", "sell"):
                self.link_dir = 1 if r["side"] == "buy" else -1
            if ev == "placed":
                oid = (r.get("broker") or {}).get("orderId") if isinstance(r.get("broker"), dict) else None
                if oid is not None:
                    outstanding[key] = oid
            elif ev == "placed_unconfirmed" and r.get("order_id") is not None:
                outstanding[key] = r["order_id"]
            elif ev in ("cancelled", "no_longer_resting", "cancelled_link"):
                outstanding.pop(key, None)
        self.handled |= handled
        for k, v in outstanding.items():
            self.outstanding.setdefault(k, v)

        unknown = None
        if not self.handled:
            try:
                unknown = len(self.ours(self.broker.open_positions())) + len(self.ours(self.broker.open_orders()))
            except (BrokerError, KeyError, TypeError, ValueError) as exc:
                self.journal.write("startup_check_failed", error=str(exc),
                                   why="could not read positions/orders at start; trading continues as normal")
            if unknown:
                self.entries_blocked = True
        row = {"handled": sorted(handled), "outstanding": {k: str(v) for k, v in outstanding.items()},
               "unknown_open": unknown or 0, "entries_blocked": self.entries_blocked}
        if handled or self.entries_blocked:
            self.journal.write("recovered" if handled else "startup_found_open", at=now.isoformat(), **row)
            if self.entries_blocked:
                log.error("the account already holds %s order(s)/position(s) on %s that today's journal does not "
                          "explain; sending no new entries today. Check the platform.", unknown, self.cfg.contract_id)
            else:
                log.warning("restart: %d setup(s) already handled today, %d order(s) outstanding; not resending",
                            len(handled), len(outstanding))
        return row

    def announce(self) -> dict:
        """Open the journal with what this run is, so the file can say so later.

        Practice and Combine are the same program, the same contract and by
        default the same journal path, and the whole go-live sequence is "prove
        it on Practice, then point it at the Combine". Without this line a
        journal cannot answer which side it came from -- which is the one
        question you ask when a reconciliation looks wrong.

        Named fields only, never ``asdict(cfg)``: the config carries the API key
        and the webhook secret, and a journal is a file that gets copied around.
        """
        if getattr(self.cfg, "broker", "topstepx") == "crosstrade":
            from .config import nt_roll_status
            st, why = nt_roll_status(getattr(self.cfg, "instrument", None))
            if st != "ok":
                self.journal.write("contract_roll_" + st, detail=why)
                log.warning("contract roll: %s", why)
        return self.journal.write(
            "session_start",
            account_id=self.cfg.account_id,
            preset=self.cfg.preset,
            contract_id=self.cfg.contract_id,
            risk_usd=self.risk_usd,
            live=self.cfg.live,
            live_data=self.cfg.live_data,
            use_guard=self.cfg.use_guard,
            scaling_plan=self.cfg.scaling_plan,
            cutoff_minute=self.cfg.cutoff_minute,
            flat_minute=self.cfg.flat_minute,
            market=self.cfg.market,
            hedge_registry=self.cfg.hedge_registry,
            broker=self.cfg.broker,
            account_name=self.cfg.account_name,
            engine_id=self.cfg.engine_id,
        )

    def inactivity_check(self, now: pd.Timestamp) -> float | None:
        """Days since this account last held a position of ours (or since its first session here); warn at
        INACTIVITY_WARN_DAYS. Lucid deletes an idle account at 30 days and TTP breaches at 21, and a quiet stream can go
        that long (ES LONDON's longest gap since 2021 is 41 days). The bot never places a trade for this: a person does."""
        def same(r):
            return (str(r.get("account_id")) == str(self.cfg.account_id) and r.get("account_name") == self.cfg.account_name)
        last = None
        for r in self.journal.read():
            if r.get("event") in ("position_seen", "session_start") and same(r):
                if r.get("event") == "session_start" and last is not None:
                    continue
                try:
                    ts = pd.Timestamp(r.get("ts"))
                except (TypeError, ValueError):
                    continue
                ts = ts.tz_localize("UTC") if ts.tzinfo is None else ts
                if r.get("event") == "position_seen" or last is None:
                    last = ts
        if last is None:
            return None
        days = (now - last).total_seconds() / 86400
        if days >= INACTIVITY_WARN_DAYS:
            self.journal.write("inactivity_warning", days=round(days, 1),
                               why=f"no position on this account for {days:.0f} days: place one small trade by hand "
                                   "(Lucid deletes at 30 days, TTP breaches at 21)")
        return days

    def bars(self, now: pd.Timestamp) -> pd.DataFrame:
        start = day_start(now)
        raw = self.broker.retrieve_bars(start, now)
        days = signals.LOOKBACK_DAYS.get(self.cfg.strategy, 0)
        if days:
            # Earlier sessions do not change during the day: fetch them once, a day at a time (the bar endpoint caps
            # one request at 2,000 one-minute bars).
            if self._history is None or self._history_for != start:
                parts = []
                for k in range(days, 0, -1):
                    a = start - pd.Timedelta(days=k)
                    parts.append(self.broker.retrieve_bars(a, a + pd.Timedelta(days=1)))
                hist = pd.concat([x for x in parts if not x.empty]) if any(not x.empty for x in parts) else raw.iloc[0:0]
                self._history = hist[hist["ts"] < start] if not hist.empty else hist
                self._history_for = start
            if not self._history.empty:
                raw = pd.concat([self._history, raw]).drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
        return D.add_time_columns(raw) if not raw.empty else raw

    def stale_reason(self, bars: pd.DataFrame, now: pd.Timestamp) -> str | None:
        """Why these bars cannot be traded on, or None if they are fine."""
        if bars.empty:
            return "no bars returned"
        age = (now - bars["ts"].iloc[-1]).total_seconds()
        if age > self.cfg.max_bar_age_s:
            return f"last bar is {age / 60:.1f} min old (limit {self.cfg.max_bar_age_s / 60:.1f})"
        if age < 60:
            # A closed 1-minute bar stamped at its open can never be less than
            # 60s old. Younger means the feed stamps bars at the close, or a
            # partial bar came through -- either way every signal would be
            # judged one bar out of place, so stop rather than guess.
            return (f"last bar is only {age:.0f}s old; bars look stamped at the "
                    "close, not the open, which shifts every signal by a bar")
        return None

    def tick(self, now: pd.Timestamp) -> list[Decision]:
        """One minute's work. Returns whatever was decided, for the caller to log."""
        if self.closed:
            return []
        minute = et_minute(now)

        # Deadlines are handled before the feed is consulted. A dead or delayed
        # feed is exactly when an order must not be left resting unattended, so
        # a broken feed has to drive the session to its end rather than postpone
        # the steps that end it.
        # Compared as minutes since the 18:00 CME roll, so a session that crosses midnight (#828 ASIA: entries to 22:30,
        # flat 01:30) keeps its order of events. For the New York session this is the same comparison as before.
        # A holiday early close (13:00 ET) pulls both in to 12:55 (bridge/cme_calendar.py).
        cutoff_m, flat_m = day_deadlines(now, self.cfg.cutoff_minute, self.cfg.flat_minute)
        if (cutoff_m, flat_m) != (self.cfg.cutoff_minute, self.cfg.flat_minute) and not self._early_noted:
            self._early_noted = True
            self.journal.write("early_close_day", at=now.isoformat(), cutoff_minute=cutoff_m, flat_minute=flat_m)
        if since_roll(minute) >= since_roll(cutoff_m) and not self.past_deadline:
            self.close_out(now)
        if since_roll(minute) >= since_roll(flat_m) and not self.flattened:
            self.flatten(now)

        # Finishing is a statement about the account, not about the clock: the
        # day's setup is resolved and nothing of ours is left open. Most days
        # that is true well before noon -- median 11:16 ET over 2024-2026 --
        # which is why the engine can run the model's full session without
        # keeping the machine awake for all of it.
        if self.poslink is not None:
            self.link_sweep(now, refresh=True)
        if self.day_done(now):
            self.finish(now)
            return []
        if self.past_deadline:
            return []          # nothing left to place; only waiting to be done

        bars = self.bars(now)
        self.last_bar_ts = None if bars.empty else bars["ts"].iloc[-1]
        stale = self.stale_reason(bars, now)
        if stale:
            self.journal.write("stale_feed", why=stale, at=now.isoformat())
            log.warning("not trading: %s", stale)
            return []

        if self.entries_blocked:
            return []
        self._bars = bars
        orders = signals.orders(self.cfg.strategy, bars, now)
        if not self.cfg.strategy.startswith("ltf_sweep") and not orders.empty:
            # The own models see several days of history: only today's setups, and only ones still open.
            today = bars["trading_date"].iloc[-1]
            orders = orders[(pd.to_datetime(orders["trading_date"]).dt.date == pd.Timestamp(today).date())
                            & (orders["expires_at"] > now)]
            if self.handled:
                # One setup a day (every own model trades at most once a day). A model that re-dates a setup as bars
                # arrive would otherwise send it again under a new key.
                orders = orders.iloc[0:0]
        out = []
        for row in orders.itertuples():
            key = order_key(row)
            if key in self.handled or row.valid_from > now:
                continue
            out.append(self.send(row, key, now))
        return out

    def ours(self, rows) -> list:
        """Rows on the contract this engine trades."""
        return [r for r in rows if r.get("contractId") == self.cfg.contract_id]

    def day_done(self, now: pd.Timestamp) -> bool:
        """Is there anything left to do today?

        Every branch that cannot answer confidently answers "no". A wrong "yes"
        ends the process with a position nobody is watching; a wrong "no" costs
        an hour of electricity.
        """
        # One trade per day, so once the day's setup has been dealt with --
        # placed, or skipped for size -- no other can appear. Before that, only
        # the entry deadline settles it.
        if not self.handled and not self.past_deadline:
            return False

        try:
            resting = self.ours(self.broker.open_orders())
            holding = self.ours(self.broker.open_positions())
        except (BrokerError, KeyError, TypeError, ValueError) as exc:
            self.journal.write("done_check_failed", error=str(exc))
            log.warning("cannot tell whether the day is finished (%s); staying up", exc)
            self.clean_checks = 0
            return False

        if holding and not self._position_noted:
            # The account traded today: the inactivity clock restarts (inactivity_check reads this).
            self.journal.write("position_seen", account_id=self.cfg.account_id, account_name=self.cfg.account_name,
                               at=now.isoformat())
            self._position_noted = True
        if not holding and resting:
            self.orphan_sweep(resting, now)
        else:
            self.orphan_checks = 0
        if resting or holding:
            self.clean_checks = 0
            return False

        if not self.empty_proven:
            # ARTIFACT_CLASSES class 3: an empty book from an unproven account
            # may mean a wrong request, not a flat account. Staying up costs
            # electricity; believing it can cost an unattended position.
            if not self._unproven_noted:
                self.journal.write("empty_unproven", at=now.isoformat(),
                                   why="no round-trip proof for this account and "
                                       "contract; not ending the day on an empty "
                                       "answer. Run bridge.live --roundtrip")
                log.warning("empty order book is unproven for this account; "
                            "staying up (run --roundtrip)")
                self._unproven_noted = True
            self.clean_checks = 0
            if self.flattened:
                # Past the flat time there is nothing left for the engine to
                # do. Stop, but not clean: exit 1, so the wrapper does not
                # shut down and someone looks at the platform.
                self.closed = True
                self.journal.write("session_end_unproven", at=now.isoformat())
            return False

        self.clean_checks += 1
        return self.clean_checks >= CLEAN_CHECKS_REQUIRED

    def _exits(self, resting) -> list:
        """Resting orders of ours that are not a pending entry: the stop/target of a bracket."""
        entries = {str(v) for v in self.outstanding.values()}
        return [o for o in resting if str(o.get("id")) not in entries]

    def orphan_sweep(self, resting, now: pd.Timestamp) -> bool:
        """Flat, yet exit orders still work: count it, and on the third consecutive check cancel them by flattening
        the contract (on a flat account CrossTrade's flatten only cancels orders). If the 'flat' reading were wrong,
        flattening closes the position instead -- an early exit, never an unprotected one."""
        if getattr(self.cfg, "broker", "topstepx") != "crosstrade":
            return False
        exits = self._exits(resting)
        if not exits:
            self.orphan_checks = 0
            return False
        self.orphan_checks += 1
        if self.orphan_checks == 1:
            self.journal.write("orphan_exits_seen", at=now.isoformat(), n=len(exits),
                               ids=[str(o.get("id")) for o in exits])
        if self.orphan_checks < ORPHAN_CHECKS_REQUIRED or not self.empty_proven:
            return False
        try:
            result = self.broker.close_position()
        except BrokerError as exc:
            self.journal.write("orphan_sweep_failed", error=str(exc),
                               why="EXIT ORDERS LEFT WORKING ON A FLAT ACCOUNT -- cancel them in NinjaTrader now")
            log.error("could not cancel leftover exit orders: %s", exc)
            return False
        self.orphan_checks = 0
        self.journal.write("orphan_exits_swept", at=now.isoformat(), n=len(exits), broker=result)
        log.warning("position closed outside the bot; cancelled %d leftover exit order(s)", len(exits))
        return True

    def _payout_path(self):
        import pathlib
        base = self.journal.path.parent if getattr(self.journal, "path", None) else pathlib.Path("data")
        name = str(self.cfg.account_name or self.cfg.account_id or "account").replace(" ", "_").replace("/", "_")
        return base / f"payout_{name}.json"

    def _profit(self) -> float:
        item = (self.broker.account() or {}).get("item") or {}
        return float(item["netLiquidation"]) - float(self.cfg.account_start)

    def payout_open(self, now: pd.Timestamp) -> None:
        """Session start: detect a payout taken since the last close (bridge/payout.py). Never breaks trading."""
        if getattr(self.cfg, "payout_alert", None) != "lucidflex" or getattr(self.cfg, "broker", "") != "crosstrade":
            return
        from . import payout as PO
        try:
            path = self._payout_path()
            st = PO.load(path)
            profit = self._profit()
            taken = PO.on_open(st, profit, str(now.tz_convert("America/New_York").date()))
            PO.save(path, st)
            if self.cfg.scaling_plan and abs(profit - float(self.cfg.account_profit)) >= 1.0:
                # The funded ladder (20/30/40 micros) follows the account's profit; read it rather than rely on
                # BRIDGE_ACCOUNT_PROFIT being raised by hand at +$1,000 and +$2,000.
                import dataclasses
                self.journal.write("scaling_profit_read", typed=float(self.cfg.account_profit), read=round(profit, 2))
                self.cfg = dataclasses.replace(self.cfg, account_profit=round(profit, 2))
            if taken:
                self.journal.write("payout_seen", amount=taken, profit=round(profit, 2), payouts=st.payouts)
        except Exception as exc:  # noqa: BLE001
            self.journal.write("payout_check_failed", at="open", error=f"{type(exc).__name__}: {exc}")

    def payout_close(self, now: pd.Timestamp) -> None:
        """Session end, flat: count the day and alert if a payout can be requested."""
        if getattr(self.cfg, "payout_alert", None) != "lucidflex" or getattr(self.cfg, "broker", "") != "crosstrade":
            return
        from . import payout as PO
        try:
            path = self._payout_path()
            st = PO.load(path)
            profit = self._profit()
            PO.on_close(st, profit, str(now.tz_convert("America/New_York").date()))
            PO.save(path, st)
            amount, why = PO.allowed(st)
            if amount > 0:
                self.journal.write("payout_allowed", request_usd=amount, profit=round(profit, 2),
                                   winning_days=st.winning_days, payouts_so_far=st.payouts,
                                   how="Lucid dashboard -> request payout after today's close, before the next session")
            else:
                self.journal.write("payout_not_yet", profit=round(profit, 2), why=why)
        except Exception as exc:  # noqa: BLE001
            self.journal.write("payout_check_failed", at="close", error=f"{type(exc).__name__}: {exc}")

    def finish(self, now: pd.Timestamp) -> None:
        self.closed = True
        self.finished_clean = True
        if self.hedge is not None:
            self.hedge.release(self.cfg.market, engine=self.cfg.engine_id)
        if self.poslink is not None:
            self.link_publish("flat", now)
        self.payout_close(now)
        self.journal.write("session_done", at=now.isoformat(),
                           et_minute=et_minute(now),
                           nothing_outstanding=not self.outstanding)
        log.info("nothing left open; done for the day")

    def flatten(self, now: pd.Timestamp) -> None:
        """The model is flat at 16:00, and only the broker bracket enforces the
        rest. Five of 550 out-of-sample trades reach this; they are also the
        ones with nobody watching."""
        self.flattened = True
        try:
            holding = self.ours(self.broker.open_positions())
        except (BrokerError, KeyError, TypeError, ValueError) as exc:
            # Unreadable is not flat: on 2026-11-30 CrossTrade reset every positions read while a short was open.
            # Flatten blind; on a flat account the call only sweeps leftover exit orders for this contract.
            self.journal.write("flatten_check_failed", error=str(exc), action="flattening blind")
            log.error("cannot tell whether a position is open at the flat time (%s); flattening anyway", exc)
            holding = None
        if holding is not None and not holding:
            # Flat at the close, but a bracket left behind by an outside close would stay live overnight.
            if getattr(self.cfg, "broker", "topstepx") == "crosstrade":
                try:
                    left = self._exits(self.ours(self.broker.open_orders()))
                except (BrokerError, KeyError, TypeError, ValueError):
                    left = [None]          # unreadable: sweep anyway; on a flat account it only cancels orders
                if left:
                    try:
                        result = self.broker.close_position()
                        self.journal.write("flatten_swept_orders", at=now.isoformat(), broker=result)
                    except BrokerError as exc:
                        self.journal.write("flatten_sweep_failed", error=str(exc))
            return
        try:
            result = self.broker.close_position()
        except BrokerError as exc:
            self.journal.write("flatten_failed", error=str(exc), blind=holding is None)
            log.error("could not flatten at the close: %s", exc)
            return
        self.journal.write("flattened", at=now.isoformat(), broker=result, blind=holding is None,
                           size=None if holding is None else sum(int(p.get("size", 0)) for p in holding))
        log.info("flat at the close")

    def send(self, row, key: str, now: pd.Timestamp) -> Decision:
        side = "buy" if row.direction > 0 else "sell"
        # Size from the prices actually sent (entry on the tick grid, stop a whole number of ticks away), as the
        # research book does (audit_w snap_orders, C2). Sizing from the raw gap midpoint gave 34 micros where the
        # model trades 35 on 2018-04-27 (LUCIDREPLAY, 2026-12-10).
        e = snap_entry(float(row.entry_price), side, self.cfg.tick_size)
        try:
            st_pts = bracket_ticks(e, float(row.stop_price), self.cfg.tick_size) * self.cfg.tick_size
        except BrokerError:
            st_pts = 0.0                       # stop under one tick away: the book drops these orders too
        qty = position_size(e, e - st_pts, self.cfg, self.risk_usd) if st_pts > 0 else 0
        day = str(row.trading_date)
        if qty < 1:
            self.handled.add(key)
            self.journal.write("skipped", key=key, why="risk buys less than one contract",
                               entry=row.entry_price, stop=row.stop_price)
            return Decision("skipped", "risk buys less than one contract")

        ref = premise_price(self._bars, getattr(row, "valid_from", None))
        if ref is not None and (ref[0] < e if row.direction > 0 else ref[0] > e):
            # The research book skips a limit whose first price after the signal is already through the entry
            # (engine.skip_marketable_entries, on by default): the retracement it waits for never happened. Sending it
            # anyway fills at once at a worse premise. Before this check the live bot sent them: 150 such trades over
            # 2016-26 at $1,300 lost $29,570 (ZPORT-ORD); the NinjaTrader port already skips them.
            self.handled.add(key)
            self.journal.write("skipped", key=key, why="premise_failed: market already through the entry",
                               entry=e, ref_price=ref[0], ref=ref[1])
            return Decision("skipped", "market already through the entry")

        note = clamp_note(qty, min(qty, self.cfg.max_contracts), self.state, self.cfg)
        if note:
            log.warning("%s", note)

        ev = self.news_blackout(now)
        if ev is not None:
            # Not marked handled: the setup is tried again once the window has passed, if it is still valid.
            if key not in self._news_noted:
                self._news_noted.add(key)
                self.journal.write("blocked_news", key=key, event=ev.isoformat(),
                                   why=f"scheduled major news: no new entry from {self.cfg.news_before_min} min before "
                                       f"to {self.cfg.news_after_min} min after")
            return Decision(BLOCKED, f"news blackout around {ev.isoformat()}")

        if self.hedge is not None:
            blocked = self.hedge_check(row, key, now)
            if blocked is not None:
                return blocked
        if self.poslink is not None:
            blocked = self.link_check(row, key, now)
            if blocked is not None:
                return blocked

        decision = place_sized(
            broker=self.broker, journal=self.journal, state=self.state, cfg=self.cfg,
            side=side, qty=qty, entry=float(row.entry_price), stop=float(row.stop_price),
            target=float(row.target_price), day=day, key=key, tag=f"ltf_sweep {day}",
        )
        # Retried next minute only on a broker error: a guard block is a
        # decision, not a failure, and re-asking every minute would fill the
        # journal with the same refusal sixty times an hour.
        if decision.status != ERROR:
            self.handled.add(key)
        elif not self.retry_is_safe(key, now):
            self.handled.add(key)
        if self.hedge is not None and not decision.ok:
            # Nothing is resting, so the claim must not block other markets.
            self.hedge.release(self.cfg.market, key, engine=self.cfg.engine_id)
        if self.poslink is not None:
            if decision.ok:
                self.link_dir = 1 if row.direction > 0 else -1
                self.link_publish("resting", now)
            elif not self.link_dir:
                self.link_publish("flat", now)
        if decision.ok and decision.order_id is not None:
            self.outstanding[key] = decision.order_id
            # Order timing (the risk docs/PREREG_FILL_BOUND_20261127.md ranks first): seconds from the signal's
            # bar close to the broker's answer.
            try:
                sent, vf = pd.Timestamp.now(tz="UTC"), pd.Timestamp(row.valid_from)
                lat = round((sent - vf).total_seconds(), 3)
                self.journal.write("order_timing", key=key, valid_from=vf.isoformat(), tick_at=now.isoformat(),
                                   answered_at=sent.isoformat(), latency_s=lat)
                if lat > LATE_ORDER_S:
                    # #843 addendum B: each minute late costs about 30% of the own streams' income.
                    self.journal.write("order_late", key=key, latency_s=lat)
            except (AttributeError, TypeError, ValueError) as exc:   # a measurement must never stop trading
                log.warning("order timing not recorded: %s", exc)
        log.info("%s -> %s", key, decision.detail)
        return decision

    def retry_is_safe(self, key: str, now: pd.Timestamp) -> bool:
        """After a failed placement: may the same setup be sent again next minute?

        A timeout or dropped connection can hide an order that did reach the broker; sending again would double the
        position. So look first. Anything of ours on the contract that the engine did not place -> treat the entry as
        placed. The account unreadable, or an empty answer that cannot be trusted -> do not retry (missing one trade
        costs its expected value; doubling one can breach the loss limit).
        """
        try:
            resting = [o for o in self.ours(self.broker.open_orders())
                       if str(o.get("id")) not in {str(v) for v in self.outstanding.values()}]
            holding = self.ours(self.broker.open_positions())
        except (BrokerError, KeyError, TypeError, ValueError) as exc:
            self.journal.write("place_outcome_unknown", key=key, error=str(exc), at=now.isoformat(),
                               why="account unreadable after a failed placement; not sending this setup again")
            return False
        if resting or holding:
            if resting:
                self.outstanding[key] = resting[0].get("id")
            self.journal.write("placed_unconfirmed", key=key, at=now.isoformat(), resting=len(resting),
                               order_id=resting[0].get("id") if resting else None,
                               holding=len(holding),
                               why="the placement reported an error but the account shows an order or position; "
                                   "treating the entry as placed")
            return False
        if not self.empty_proven:
            self.journal.write("place_outcome_unknown", key=key, at=now.isoformat(),
                               why="empty answer without a round-trip proof; not sending this setup again")
            return False
        return True

    def news_blackout(self, now: pd.Timestamp):
        """The FOMC decision whose blackout window contains ``now`` (bridge/news.py), else None. Off without news_file."""
        if not self.cfg.news_file:
            return None
        if self._news is None:
            from .news import load_events
            try:
                self._news = load_events(self.cfg.news_file)
            except (OSError, ValueError, KeyError) as exc:
                self._news = []
                self.journal.write("news_file_error", error=str(exc), why="news blackout off for this run")
        from .news import in_blackout
        return in_blackout(now, self._news, self.cfg.news_before_min, self.cfg.news_after_min)

    def hedge_check(self, row, key: str, now: pd.Timestamp) -> Decision | None:
        """Claim this direction for our market, or refuse the entry.

        Refused when another market holds the opposite direction, and also when
        the registry cannot be read: an unknown book must not be read as flat.
        """
        flat = (now.tz_convert(NY).normalize()
                + pd.Timedelta(minutes=self.cfg.flat_minute)).tz_convert("UTC")
        if flat <= now:                       # a flat time after midnight (#828 ASIA) is tomorrow's calendar date
            flat += pd.Timedelta(days=1)
        try:
            conflict = self.hedge.claim(self.cfg.market, int(row.direction), key, now, flat, engine=self.cfg.engine_id)
        except (HedgeRegistryError, TimeoutError, OSError) as exc:
            self.handled.add(key)
            self.journal.write("blocked_hedge", key=key, why=f"registry unreadable: {exc}")
            log.error("hedge registry unreadable (%s); not entering %s", exc, key)
            return Decision(BLOCKED, "hedge registry unreadable")
        if conflict is None:
            return None
        self.handled.add(key)
        self.journal.write("blocked_hedge", key=key, market=self.cfg.market,
                           direction=int(row.direction), conflict=conflict,
                           why="opposite direction open in another market")
        log.warning("not entering %s: %s holds the opposite direction", key, conflict["market"])
        return Decision(BLOCKED, f"opposite direction open in {conflict['market']}")

    def _link_until(self, now: pd.Timestamp) -> pd.Timestamp:
        flat = (now.tz_convert(NY).normalize() + pd.Timedelta(minutes=self.cfg.flat_minute)).tz_convert("UTC")
        return flat + pd.Timedelta(days=1) if flat <= now else flat

    def link_publish(self, state: str, now: pd.Timestamp) -> None:
        """Tell the CFD bots what Z holds. A failed write is journalled, never fatal: the CFD side reads an old row
        that expires at the flat time, and Z's own sweep still closes any opposite overlap."""
        try:
            self.poslink.publish(self.link_dir if state != "flat" else 0, state, day_start(now),
                                 self._link_until(now), now)
        except OSError as exc:
            self.journal.write("link_write_failed", error=str(exc), state=state)
            return
        if state != self.link_state:
            self.link_state = state
            self.journal.write("link_state", state=state, direction=self.link_dir, at=now.isoformat())

    def link_check(self, row, key: str, now: pd.Timestamp) -> Decision | None:
        """HEDGE2 rule C, Z side: no Z order opposite a CFD position or claim. Unreadable folder = do not enter."""
        try:
            opp = self.poslink.opposite(int(row.direction), now)
        except (PosLinkError, OSError) as exc:
            self.handled.add(key)
            self.journal.write("blocked_link", key=key, why=f"positions folder unreadable: {exc}")
            return Decision(BLOCKED, "positions folder unreadable")
        if not opp:
            return None
        self.handled.add(key)
        self.journal.write("blocked_link", key=key, direction=int(row.direction),
                           holders=[r.engine for r in opp], why="a CFD account holds the opposite side")
        log.warning("not entering %s: %s holds the opposite side", key, opp[0].engine)
        return Decision(BLOCKED, f"opposite side held by {opp[0].engine}")

    def link_sweep(self, now: pd.Timestamp, refresh: bool = False) -> None:
        """Keep Z off the side opposite a CFD position (HEDGE2 rule C).

        Reads only the local folder unless something needs the broker: an opposite CFD claim/position while Z has an
        order out (cancel it, or, if it already filled, publish "open" and close it when the CFD side is open), or the
        once-a-minute ``refresh`` that turns "resting" into "open" after a fill.
        """
        if not self.link_dir or self.closed:
            return
        try:
            opp = self.poslink.opposite(self.link_dir, now)
        except (PosLinkError, OSError) as exc:
            self.journal.write("link_read_failed", error=str(exc), at=now.isoformat())
            opp = []
        if not opp and not (refresh and self.outstanding):
            return
        try:
            holding = self.ours(self.broker.open_positions())
        except (BrokerError, KeyError, TypeError, ValueError) as exc:
            self.journal.write("link_position_check_failed", error=str(exc))
            holding = None
        if holding:
            self.link_publish("open", now)
            if any(r.state == "open" for r in opp):
                # An opposite CFD position is already open: the overlap is closed from the Z side at once.
                try:
                    result = self.broker.close_position()
                    self.journal.write("flattened_link", at=now.isoformat(), broker=result,
                                       holders=[r.engine for r in opp if r.state == "open"])
                    log.warning("closed Z: a CFD account opened the opposite side")
                except BrokerError as exc:
                    self.journal.write("flatten_link_failed", error=str(exc))
            return
        if not opp:
            return
        try:
            resting = {str(o["id"]) for o in self.broker.open_orders()}
        except (BrokerError, KeyError, TypeError, ValueError):
            resting = None                      # unreadable: cancel everything sent; a filled order only refuses
        for key, order_id in list(self.outstanding.items()):
            if resting is not None and str(order_id) not in resting:
                continue
            try:
                result = self.broker.cancel(order_id)
            except BrokerError as exc:
                self.journal.write("cancel_link_failed", key=key, order_id=order_id, error=str(exc))
                continue
            self.outstanding.pop(key, None)
            self.journal.write("cancelled_link", key=key, order_id=order_id, broker=result,
                               holders=[r.engine for r in opp], why="a CFD account claimed the opposite side")
        if holding is not None and not self.outstanding:
            self.link_dir = 0
            self.link_publish("flat", now)

    def close_out(self, now: pd.Timestamp) -> None:
        """Entry deadline: cancel what has not filled. A position may still be
        open, and its bracket is still the broker's to manage, so this does not
        end the session -- ``day_done`` does."""
        self.past_deadline = True

        # Ask what is actually still resting rather than cancelling everything
        # sent. An entry that filled has a live position behind it, and its id
        # would refuse the cancel -- which is indistinguishable, from the error
        # alone, from a cancel that genuinely failed and left an order out
        # there. The first is routine, the second is the thing to shout about.
        # Ids compared as strings: TopstepX ids are integers, CrossTrade ids are strings.
        resting: set[str] | None
        try:
            resting = {str(o["id"]) for o in self.broker.open_orders()}
        except (BrokerError, KeyError, TypeError, ValueError) as exc:
            # Blind, then: a redundant cancel on a filled order is harmless, a
            # skipped one on a resting order is what this step exists to stop.
            self.journal.write("open_orders_failed", error=str(exc))
            log.warning("could not list open orders (%s); cancelling everything sent", exc)
            resting = None
        if resting is not None and not resting and self.outstanding and not self.empty_proven:
            # Empty, from an account never seen to answer non-empty: the same
            # as unreadable. Cancelling a filled order is harmless; skipping
            # a resting one leaves it live after the deadline.
            self.journal.write("open_orders_unproven",
                               why="empty answer without a round-trip proof; "
                                   "cancelling everything sent")
            resting = None

        for key, order_id in list(self.outstanding.items()):
            if resting is not None and str(order_id) not in resting:
                self.journal.write("no_longer_resting", key=key, order_id=order_id,
                                   why="filled or already gone")
                self.outstanding.pop(key, None)
                continue
            try:
                result = self.broker.cancel(order_id)
            except BrokerError as exc:
                self.journal.write("cancel_failed", key=key, order_id=order_id,
                                   error=str(exc))
                log.error("could not cancel %s (order %s): %s", key, order_id, exc)
                continue
            self.journal.write("cancelled", key=key, order_id=order_id,
                               why="cutoff", broker=result)
            log.info("cancelled %s at the cutoff", key)
            self.outstanding.pop(key, None)

        self.journal.write("entry_deadline", at=now.isoformat(),
                           cutoff_minute=self.cfg.cutoff_minute,
                           still_outstanding=len(self.outstanding))


def run(engine: LiveEngine, *, sleep=time.sleep, now=None) -> None:
    """Poll once a minute until the cutoff. Interruptible with Ctrl-C."""
    clock = now or (lambda: pd.Timestamp.now(tz="UTC"))
    retries = 0
    crashes = 0
    while not engine.closed:
        started = clock()
        try:
            engine.tick(started)
            crashes = 0
        except BrokerError as exc:
            engine.journal.write("tick_error", error=str(exc), at=started.isoformat())
            log.error("tick failed: %s", exc)
        except Exception as exc:  # noqa: BLE001
            # Anything else used to end the process mid-session, leaving an entry resting past the deadline and no
            # flatten at the close. Record it, re-read today's journal so nothing is sent twice, and carry on.
            crashes += 1
            engine.journal.write("tick_crash", error=f"{type(exc).__name__}: {exc}", at=started.isoformat(), n=crashes)
            log.exception("unexpected error in tick %d", crashes)
            try:
                engine.recover(started)
            except Exception:  # noqa: BLE001
                pass
            if crashes >= MAX_TICK_CRASHES:
                engine.journal.write("gave_up", at=started.isoformat(),
                                     why=f"{crashes} ticks in a row failed; cancelling what is resting and stopping")
                try:
                    engine.close_out(started)
                except Exception:  # noqa: BLE001
                    log.exception("cancel sweep failed while giving up")
                break
        if engine.closed:
            break

        # The bar that closed at the top of this minute is the one carrying any
        # new signal. If the feed has not published it yet, come back in a few
        # seconds; waiting a whole minute would give away the bar this offset
        # exists to catch.
        want = started.floor("min") - pd.Timedelta(minutes=1)
        late = engine.last_bar_ts is not None and engine.last_bar_ts < want
        if late and retries < len(RETRY_AFTER_S):
            sleep(RETRY_AFTER_S[retries])
            retries += 1
            continue

        retries = 0
        nxt = started.ceil("min") + pd.Timedelta(seconds=POLL_OFFSET_S)
        while engine.poslink is not None and engine.link_dir and not engine.closed:
            left = (nxt - clock()).total_seconds()
            if left <= LINK_EVERY_S:
                break
            sleep(LINK_EVERY_S)
            try:
                engine.link_sweep(clock())
            except Exception as exc:  # noqa: BLE001  the minute tick must still happen
                engine.journal.write("link_sweep_error", error=f"{type(exc).__name__}: {exc}")
        sleep(max(1.0, (nxt - clock()).total_seconds()))



def authenticate_or_journal(broker, journal, tries: int = 3, wait_s: float = 30.0, sleep=None) -> bool:
    """Log in to the broker; on failure retry, and journal every failure so a run that never starts still leaves a
    reason in the journal (2 Dec 2026: a dry run exited with 0 journal rows because authenticate() raised first)."""
    import time as _time
    sleep = sleep or _time.sleep
    for attempt in range(1, tries + 1):
        try:
            broker.authenticate()
            if attempt > 1:
                journal.write("startup_recovered", attempt=attempt)
            return True
        except Exception as exc:  # noqa: BLE001
            msg = str(exc)
            if "inactive" in msg.lower() and "subscription" in msg.lower():
                # 4 Dec 2026: CrossTrade answered 401 "account is inactive" after the trial ended; retrying cannot help
                journal.write("startup_failed", attempt=attempt, of=tries, error=msg[:300],
                              why="CrossTrade subscription inactive (trial ended): renew it at crosstrade.io; "
                                  "NinjaTrader and the network are fine")
                return False
            journal.write("startup_failed", attempt=attempt, of=tries, error=msg[:300],
                          why="broker login failed: is NinjaTrader open with the CrossTrade add-on running, "
                              "and is the network up?")
            if attempt < tries:
                sleep(wait_s)
    return False

def _upload_probe(args, cfg, journal) -> None:
    """Probe results (roundtrip_ok settles the NinjaTrader access question) reach the repo like a session's journal."""
    from bridge.journal_upload import upload, upload_label
    log.info("journal upload: %s", upload(args.journal, engine_id=upload_label(cfg), journal=journal))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--live", action="store_true",
                    help="actually send orders (default is a dry run)")
    ap.add_argument("--preflight", action="store_true",
                    help="check everything that can fail, send nothing, and exit")
    ap.add_argument("--roundtrip", action="store_true",
                    help="place one far-off 1-lot limit, see it listed, cancel it, "
                         "see it gone; writes the proof --live needs before it "
                         "will trust an empty order book (docs/ARTIFACT_CLASSES.md "
                         "class 3). Sends a real order to the configured account")
    ap.add_argument("--bracket-test", action="store_true",
                    help="CrossTrade sim or TopstepX PRACTICE accounts only: buy 1 contract, require the stop (as a real stop "
                         "order on TopstepX) and target at the intended prices, then flatten and require nothing left")
    ap.add_argument("--exit-test", action="store_true",
                    help="CrossTrade sim accounts only: sell 1 contract with a 3-point stop and target and require "
                         "the position to close by itself with the other order cancelled")
    ap.add_argument("--offline", action="store_true",
                    help="with --preflight, skip the checks that need the broker")
    ap.add_argument("--journal", default=None,
                    help="where to append the decision journal (default "
                         "data/bridge_journal.jsonl for NQ, data/bridge_journal_<market>.jsonl otherwise)")
    ap.add_argument("--find-contract", metavar="TEXT",
                    help="list contract ids matching TEXT (e.g. MES, MYM) and exit")
    ap.add_argument("--risk", type=float, default=900.0,
                    help="dollars risked per trade. 2%% of a 50K is 1000, but "
                         "commissions push a full stop past that -- the worst day "
                         "measured at 1000 was -1,060 against a 1,000 daily loss "
                         "limit, and 900 tops out at -963")
    args = ap.parse_args(argv)

    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    try:
        cfg = Config.from_env(live=args.live or args.roundtrip or args.bracket_test or args.exit_test)
    except RuntimeError as exc:
        # Reporting what is missing IS the job here; a traceback tells the
        # reader to go and read the code instead.
        print(f"  [FAIL] configuration  {exc}")
        print("\nPREFLIGHT FAILED -- configuration incomplete"
              if args.preflight else "\nnot starting -- configuration incomplete")
        return 1

    if args.journal is None:
        args.journal = (str(DEFAULT_PATH) if cfg.market == "NQ"
                        else str(DEFAULT_PATH.with_name(f"bridge_journal_{cfg.market}.jsonl")))

    if args.find_contract:
        if cfg.broker != "topstepx":
            print("CrossTrade takes the NinjaTrader instrument name itself (CROSSTRADE_INSTRUMENT, e.g. "
                  "'MNQ 12-26'); copy it from NinjaTrader's instrument list.")
            return 1
        broker = TopstepXBroker(cfg)
        broker.authenticate()
        for c in broker.search_contracts(args.find_contract, live=cfg.live_data):
            print(c.get("id"), "|", c.get("name"), "|", c.get("description"),
                  "| tick", c.get("tickSize"), "| tick value", c.get("tickValue"))
        return 0

    if args.preflight:
        from .preflight import report, run as preflight
        print(f"preflight: {cfg.preset} on {cfg.base_url}\n")
        return 0 if report(preflight(cfg, reach_broker=not args.offline,
                                     need_webhook=False,
                                     risk_usd=args.risk)) else 1

    if args.exit_test:
        from .roundtrip import exit_probe
        journal = Journal(args.journal, notify=Notifier())
        broker = make_broker(cfg, live=True, journal=journal)
        if not authenticate_or_journal(broker, journal):
            return 1
        ok = exit_probe(cfg, broker, journal)
        print(f"exit test {'OK' if ok else 'FAILED'} (account {cfg.account_name}, contract {cfg.contract_id}); "
              "details in the journal")
        _upload_probe(args, cfg, journal)
        return 0 if ok else 1

    if args.bracket_test:
        from .roundtrip import bracket_probe
        journal = Journal(args.journal, notify=Notifier())
        broker = make_broker(cfg, live=True, journal=journal)
        if not authenticate_or_journal(broker, journal):
            return 1
        if cfg.broker == "topstepx":
            from .roundtrip import topstepx_bracket_probe
            ok = topstepx_bracket_probe(cfg, broker, journal)
        else:
            ok = bracket_probe(cfg, broker, journal)
        print(f"bracket test {'OK' if ok else 'FAILED'} (account {cfg.account_id or cfg.account_name}, contract {cfg.contract_id}); "
              "details in the journal")
        _upload_probe(args, cfg, journal)
        return 0 if ok else 1

    if args.roundtrip:
        from .roundtrip import proof_path, prove
        journal = Journal(args.journal, notify=Notifier())
        broker = make_broker(cfg, live=True, journal=journal)
        if not authenticate_or_journal(broker, journal):
            return 1
        ok = prove(cfg, broker, journal, path=proof_path(cfg))
        print(f"roundtrip {'OK -- proof written to ' + str(proof_path(cfg)) if ok else 'FAILED'}"
              f" (account {cfg.account_id or cfg.account_name}, contract {cfg.contract_id}); "
              "details in the journal")
        _upload_probe(args, cfg, journal)
        return 0 if ok else 1

    journal = Journal(args.journal, notify=Notifier())
    broker = make_broker(cfg, live=args.live, journal=journal)
    if not authenticate_or_journal(broker, journal):
        print("broker login failed 3 times; reason in the journal (startup_failed)")
        return 1

    from .roundtrip import proof_holds, proof_path
    proven = proof_holds(cfg, proof_path(cfg)) if args.live else True
    if not proven:
        log.warning("no round-trip proof for account %s / %s: the engine will not "
                    "end the day on an empty order book, so it will not exit 0. "
                    "Run `python -m bridge.live --roundtrip` first.",
                    cfg.account_id or cfg.account_name, cfg.contract_id)
    engine = LiveEngine(cfg=cfg, broker=broker, journal=journal,
                        risk_usd=args.risk, empty_proven=proven,
                        hedge=HedgeRegistry(cfg.hedge_registry) if cfg.hedge_registry else None,
                        poslink=PosLink(cfg.poslink_dir, cfg.engine_id) if cfg.poslink_dir else None)
    engine.announce()
    engine.payout_open(pd.Timestamp.now(tz="UTC"))
    engine.recover(pd.Timestamp.now(tz="UTC"))
    engine.inactivity_check(pd.Timestamp.now(tz="UTC"))
    log.info("%s | %s | contract %s | risk $%.0f/trade | entries until %02d:%02d ET, "
             "flat %02d:%02d, exits when nothing is left open",
             "LIVE" if args.live else "dry run", cfg.preset, cfg.contract_id,
             args.risk, cfg.cutoff_minute // 60, cfg.cutoff_minute % 60,
             cfg.flat_minute // 60, cfg.flat_minute % 60)
    try:
        run(engine)
    except KeyboardInterrupt:
        log.info("interrupted; cancelling anything still resting")
        engine.close_out(pd.Timestamp.now(tz="UTC"))
    finally:
        # After the loop, never during it: a redacted copy of the journal goes to the repo for the daily
        # live-vs-forward check (scripts/live_check.py). Never raises; BRIDGE_JOURNAL_PUSH=0 turns it off.
        from bridge.journal_upload import upload, upload_label
        log.info("journal upload: %s", upload(args.journal, engine_id=upload_label(cfg), journal=journal))

    # The exit code is what a shutdown wrapper reads, so it has to mean exactly
    # one thing: nothing of ours is open. Anything else -- an error, an
    # interrupt, a cancel that failed -- must keep the machine awake.
    if engine.finished_clean:
        return 0
    log.error("finished with work outstanding; do NOT shut down unattended")
    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
