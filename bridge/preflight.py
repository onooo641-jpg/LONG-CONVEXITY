"""Everything that can fail on the way to a live order, checked without one.

The failure this exists to prevent is the expensive kind: a contract id left
on last quarter's month, an account id that belongs to a different account, a
bracket distance computed in dollars instead of ticks. All of them produce a
request the API accepts and a position nobody intended.

Nothing here sends an order, and nothing here prints a credential.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

import pandas as pd

from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

from .config import FIRM_PRESETS, PRESETS, Config
from .guards import scaling_cap
from .live import day_start
from .topstepx import Order, TopstepXBroker, order_payload


@dataclass
class Check:
    name: str
    ok: bool
    detail: str
    warn: bool = False   # passes, but worth reading: a rule that moves a goalpost rather than failing the account


def _mask(value: str) -> str:
    """Enough to tell two keys apart, not enough to use one."""
    return f"{len(value)} chars ending {value[-4:]}" if len(value) > 8 else "(too short)"


def run(cfg: Config, reach_broker: bool = True, need_webhook: bool = True,
        risk_usd: float = 1000.0) -> list[Check]:
    """Every check, in the order they would bite. Never raises.

    ``need_webhook`` is false for the local signal engine, which has no inbound
    surface: demanding a secret it never reads would only teach people to set a
    dummy one, and a dummy is what you get on the day it matters.
    """
    out: list[Check] = []

    ct = cfg.broker == "crosstrade"
    out.append(Check("api key present", bool(cfg.api_key),
                     _mask(cfg.api_key) if cfg.api_key
                     else ("CROSSTRADE_API_KEY" if ct else "TOPSTEPX_API_KEY") + " is empty"))
    if ct:
        out.append(Check("NinjaTrader account", bool(cfg.account_name), cfg.account_name or "CROSSTRADE_ACCOUNT empty"))
        out.append(Check("NinjaTrader instrument", bool(cfg.instrument) and " " in (cfg.instrument or ""),
                         f"{cfg.instrument!r} -- must be the dated NT8 name, e.g. 'MNQ 12-26' (no continuous "
                         "symbols such as MNQ1!); update it at every roll"))
        from .config import nt_roll_status
        st, why = nt_roll_status(cfg.instrument)
        out.append(Check("contract roll", st != "fail", why, warn=st == "warn"))
    else:
        out.append(Check("username present", bool(cfg.username), cfg.username or "empty"))

    if need_webhook:
        weak = {"", "changeme", "secret", "password"}
        out.append(Check("webhook secret set", cfg.webhook_secret.lower() not in weak
                         and len(cfg.webhook_secret) >= 12,
                         f"{len(cfg.webhook_secret)} chars"
                         if cfg.webhook_secret else "BRIDGE_WEBHOOK_SECRET is empty"))

    out.append(Check("preset known", cfg.preset in PRESETS or cfg.preset in FIRM_PRESETS,
                     f"{cfg.preset}: target ${cfg.profit_target:,.0f}, "
                     f"loss limit ${cfg.max_loss_limit:,.0f}, "
                     f"daily ${cfg.daily_loss_limit:,.0f}, "
                     f"{cfg.max_contracts} micros"
                     + (f", floor {cfg.floor_mode}" + (f", locks at start + ${cfg.lock_level:,.0f} after "
                                                       f"+${cfg.lock_at:,.0f}" if cfg.lock_at else "")
                        if cfg.preset in FIRM_PRESETS else "")))

    prof = getattr(cfg, "account_profit", 0.0)
    cap = scaling_cap(prof, cfg)
    out.append(Check("contract ceiling", cap >= 1,
                     f"{cap} micros at ${prof:,.0f} account profit (BRIDGE_ACCOUNT_PROFIT)"
                     + (" (Express Funded scaling ON)" if cfg.scaling_plan
                        else " (flat evaluation cap)")))

    cap = cfg.best_day_cap()
    if cap is None:
        out.append(Check("consistency target", True,
                         f"not checked for {cfg.preset} -- confirm it on the firm's own "
                         "dashboard before relying on this"))
    else:
        # One trade a day at a 1:1 target means a winning day is about one unit
        # of risk, so the rule binds only once risk approaches the cap. Worth
        # showing rather than assuming: exceeding it does not fail the account,
        # it raises the profit target, which is the kind of thing you notice
        # weeks later while wondering why you have not passed.
        biggest = risk_usd
        # Over the cap is a WARN, not a FAIL (config.CONSISTENCY: "Not a failure -- it moves the goalposts").
        # The research model prices the rising target already (rules_register eval_consistency, #851), so a
        # FAIL here would block a launch the figures assume.
        out.append(Check("consistency target", True,
                         f"best day may not exceed ${cap:,.0f} "
                         f"({cfg.consistency:.0%} of the ${cfg.profit_target:,.0f} target). "
                         f"One trade a day at ${biggest:,.0f} risk tops out near "
                         f"${biggest:,.0f}"
                         + ("" if biggest <= cap else
                            f" -- over the cap, so the target would rise to "
                            f"${biggest / cfg.consistency:,.0f}"), warn=biggest > cap))

    out.append(Check("session window", 0 < cfg.cutoff_minute <= 16 * 60,
                     f"places orders until {cfg.cutoff_minute // 60:02d}:"
                     f"{cfg.cutoff_minute % 60:02d} ET, then cancels what has not "
                     "filled"))
    if not ct:
        out.append(Check("data subscription", True,
                         ("live -- correct for a funded account" if cfg.live_data
                          else "sim -- correct for a Practice Account. A funded account "
                               "on this setting gets an empty bar array, not an error")))

    out.append(Check("guard posture", True,
                     ("ON -- blocks near the loss limit" if cfg.use_guard
                      else "OFF -- will trade into the loss limit; correct only for "
                           "an evaluation you would re-buy")))
    if cfg.use_guard:
        # 2026-12-10: at LucidFlex 50K with --risk 1300 the guard blocks nearly every signal (a full stop is over the
        # $1,200 daily limit, and 1.5x the risk is over the $2,000 loss limit after any small loss). The research
        # figures (backtest/recycle.py combine_guard/funded_guard default False) take every trade and let the firm's
        # soft daily limit cut the loss, so a guard that blocks every trade is a different strategy, not a safety net.
        dll_block = risk_usd >= cfg.daily_loss_limit
        mll_block = risk_usd * cfg.safety_mult >= cfg.max_loss_limit
        out.append(Check("guard vs risk", not (dll_block or mll_block),
                         (f"${risk_usd:,.0f} risk fits under the daily ${cfg.daily_loss_limit:,.0f} and "
                          f"{cfg.safety_mult:g}x under the loss limit ${cfg.max_loss_limit:,.0f}")
                         if not (dll_block or mll_block) else
                         (f"guard ON would block nearly every trade at ${risk_usd:,.0f} risk ("
                          + ("full stop >= daily limit" if dll_block else "")
                          + (", " if dll_block and mll_block else "")
                          + (f"{cfg.safety_mult:g}x risk >= loss limit" if mll_block else "")
                          + "); the figures assume every trade is taken: set BRIDGE_USE_GUARD=0")))

    # The bracket arithmetic, shown rather than trusted. A stop 20 points from
    # a 100.00 entry on a 0.25 tick is 80 ticks; anything else here is wrong.
    if ct:
        out.extend(_crosstrade_payload_checks(cfg))
    try:
        sample = Order(side="sell", size=2, entry=100.0, stop=120.0, target=80.0)
        payload = order_payload(sample, cfg) if cfg.account_id and not ct else None
        if payload:
            sl = payload["stopLossBracket"]["ticks"]
            tp = payload["takeProfitBracket"]["ticks"]
            expected = int(round(20.0 / cfg.tick_size))
            out.append(Check("bracket ticks", sl == expected and tp == expected,
                             f"20.00 points at tick {cfg.tick_size} -> {sl} ticks "
                             f"(expected {expected})"))
            out.append(Check("sample order payload", True,
                             json.dumps(payload, sort_keys=True)))
        elif not ct:
            out.append(Check("bracket ticks", False,
                             "cannot build a payload without TOPSTEPX_ACCOUNT_ID"))
    except Exception as exc:                       # noqa: BLE001 - report, never raise
        out.append(Check("bracket ticks", False, f"{type(exc).__name__}: {exc}"))

    if not reach_broker:
        return out
    if ct:
        return out + _crosstrade_connected_checks(cfg)

    broker = TopstepXBroker(cfg)
    try:
        broker.authenticate()
        out.append(Check("authenticate", True, "session token obtained"))
    except Exception as exc:                       # noqa: BLE001
        out.append(Check("authenticate", False, f"{type(exc).__name__}: {exc}"))
        return out

    try:
        accounts = broker.accounts()
        ids = {int(a.get("id")): a for a in accounts if a.get("id") is not None}
        if cfg.account_id is None:
            out.append(Check("account id", False,
                             "TOPSTEPX_ACCOUNT_ID is not set. Visible accounts: "
                             + ", ".join(str(i) for i in ids) or "none"))
        elif cfg.account_id in ids:
            a = ids[cfg.account_id]
            out.append(Check("account id", True,
                             f"{a.get('name', cfg.account_id)} "
                             f"balance ${float(a.get('balance', 0)):,.2f} "
                             f"canTrade={a.get('canTrade')}"))
        else:
            out.append(Check("account id", False,
                             f"{cfg.account_id} is not among {sorted(ids)}"))
    except Exception as exc:                       # noqa: BLE001
        # Account/search was never verified against the published docs, so a
        # failure here is as likely to be this client as the configuration.
        out.append(Check("account id", False,
                         f"could not list accounts ({type(exc).__name__}: {exc}). "
                         "This endpoint is unverified -- confirm the id by hand."))

    out.extend(bar_feed_checks(cfg, broker))
    return out


def _crosstrade_payload_checks(cfg: Config) -> list[Check]:
    """The entry and the bracket CrossTrade would get, shown rather than trusted."""
    from .crosstrade import bracket_payload, entry_payload
    try:
        sample = Order(side="sell", size=2, entry=100.0, stop=120.0, target=80.0)
        entry = entry_payload(sample, cfg, "lc-preflight")
        bracket = bracket_payload(sample, cfg)
        ok = (entry["limitPrice"] == 100.0 and bracket["stopLoss"] == 120.0 and bracket["takeProfit"] == 80.0
              and entry["action"] == "SELL" and bracket["action"] == "Sell")
        return [Check("bracket prices", ok, "sell 100.00, stop 120.00, target 80.00 -> "
                      f"limit {entry['limitPrice']}, stop {bracket['stopLoss']}, target {bracket['takeProfit']}"),
                Check("sample entry payload", True, json.dumps(entry, sort_keys=True)),
                Check("sample bracket payload", True, json.dumps(bracket, sort_keys=True)
                      + " (sent by cancel_and_bracket once the entry fills)")]
    except Exception as exc:                       # noqa: BLE001
        return [Check("bracket prices", False, f"{type(exc).__name__}: {exc}")]


def _crosstrade_connected_checks(cfg: Config) -> list[Check]:
    from .crosstrade import CrossTradeBroker
    out: list[Check] = []
    broker = CrossTradeBroker(cfg, dry_run=True)
    try:
        names = [a.get("name") for a in broker.accounts()]
        out.append(Check("CrossTrade answers", True, f"NT8 accounts visible: {', '.join(map(str, names)) or 'none'}"))
    except Exception as exc:                       # noqa: BLE001
        return [Check("CrossTrade answers", False,
                      f"{type(exc).__name__}: {exc}. HTTP 408 = NinjaTrader closed or the Add-On disconnected; "
                      "401/403 = wrong key or a plan without API access (Pro or above)")]
    try:
        acct = broker.account()
        item = acct.get("item") or {}
        out.append(Check("account connected", acct.get("connectionStatus") == "Connected",
                         f"{acct.get('name')} via {acct.get('connectionName')} ({acct.get('connectionStatus')}), "
                         f"net liquidation ${float(item.get('netLiquidation') or 0):,.2f}"))
    except Exception as exc:                       # noqa: BLE001
        out.append(Check("account connected", False, f"{cfg.account_name}: {type(exc).__name__}: {exc}"))
    out.extend(bar_feed_checks(cfg, broker))
    return out


def bar_feed_checks(cfg: Config, broker) -> list[Check]:
    """Prove the bar half of the round trip before an order depends on it.

    A wrong ``contractId`` and a wrong ``live`` flag both come back as an empty
    bar array rather than an error, and a feed stamped at the close rather than
    the open shifts every signal by one bar while looking perfectly healthy. All
    three are invisible until they have cost money, and all three are visible
    here in one request.
    """
    out: list[Check] = []
    now = pd.Timestamp.now(tz="UTC")
    try:
        bars = broker.retrieve_bars(day_start(now), now)
    except Exception as exc:                       # noqa: BLE001
        return [Check("bar feed", False, f"{type(exc).__name__}: {exc}")]

    if bars.empty:
        return [Check("bar feed", False,
                      f"no bars for {cfg.contract_id} on the "
                      f"{'live' if cfg.live_data else 'sim'} feed. An empty array is "
                      "what a wrong contract id or a wrong BRIDGE_LIVE_DATA looks "
                      "like -- neither returns an error")]

    out.append(Check("bar feed", True,
                     f"{len(bars)} 1-minute bars for {cfg.contract_id}"))
    out.append(Check("newest bar (compare by hand)", True, newest_bar_line(bars, cfg.broker)))

    age = (now - bars["ts"].iloc[-1]).total_seconds()
    if age < 60:
        out.append(Check("bar timestamps", False,
                         f"newest closed bar is {age:.0f}s old. A bar stamped at its "
                         "open cannot be under a minute old, so this feed stamps at "
                         "the close -- every signal would sit one bar out of place"))
    else:
        out.append(Check("bar timestamps", age <= cfg.max_bar_age_s,
                         f"newest closed bar is {age / 60:.1f} min old "
                         f"(limit {cfg.max_bar_age_s / 60:.1f}); stamped at the open, "
                         "as the engine expects"))

    try:
        frame = D.add_time_columns(bars)
        orders = generate_orders(frame, LTFSweepConfig(min_session_bars=0))
        out.append(Check("signals so far today", True,
                         f"{len(orders)} setup(s) confirmed on this session's bars"))
    except Exception as exc:                       # noqa: BLE001
        out.append(Check("signals so far today", False, f"{type(exc).__name__}: {exc}"))
    return out


def newest_bar_line(bars: pd.DataFrame, broker: str, local_tz=None) -> str:
    """The newest bar as a person compares it with a chart: times in this PC's zone and New York, and OHLCV.

    ``bars.ts`` is the bar OPEN (the engine's convention). NinjaTrader labels a bar by its CLOSE, so for the
    CrossTrade broker the line also says which label to find on the NT8 chart. If the chart's bar with that
    label has these prices, the connector's close-to-open shift is right; if the prices match the bar labelled
    one minute EARLIER, NT8 (through CrossTrade) stamps at the open and ``parse_bars`` must not shift.
    """
    from datetime import datetime

    tz = local_tz or datetime.now().astimezone().tzinfo
    row = bars.iloc[-1]
    start = pd.Timestamp(row["ts"])
    end = start + pd.Timedelta(minutes=1)
    loc = lambda t: t.tz_convert(tz).strftime("%H:%M")            # noqa: E731
    ny = lambda t: t.tz_convert("America/New_York").strftime("%H:%M")  # noqa: E731
    line = (f"{start.tz_convert(tz):%Y-%m-%d} {loc(start)}-{loc(end)} PC time ({ny(start)}-{ny(end)} New York): "
            f"O {row['open']:.10g} H {row['high']:.10g} L {row['low']:.10g} C {row['close']:.10g} V {row['volume']:.10g}")
    if broker == "crosstrade":
        line += f". On the NT8 1-minute chart find the bar labelled {loc(end)} (NT8 labels a bar by its close)"
    return line


def report(checks: list[Check]) -> bool:
    """Print the result; return True when everything passed."""
    width = max(len(c.name) for c in checks)
    for c in checks:
        print(f"  [{'FAIL' if not c.ok else 'WARN' if c.warn else 'PASS'}] {c.name:<{width}}  {c.detail}")
    passed = all(c.ok for c in checks)
    print(f"\n{'PREFLIGHT PASSED' if passed else 'PREFLIGHT FAILED'} -- "
          f"{sum(c.ok for c in checks)}/{len(checks)} checks")
    return passed
