"""Which signal model an engine trades, and the bars it needs.

"ltf_sweep" is the friend's model (strategies/ltf_sweep.py with the live config), unchanged. The other names are the repo's own
pre-registered NQ models (strategies/registry.py, frozen defaults) used by #822 (docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md):
one strategy per account. They sign on 5-minute bars built from the 1-minute feed exactly as the research data was
(``ict.data.resample``, epoch-aligned), using only 5-minute bars that have closed.
"""
from __future__ import annotations

import pandas as pd

from ict import data as D
from strategies import registry
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

#: The live ltf_sweep config (bridge/live.py explains the 0-bar session floor).
#: #866: the take-profit multiple is an opt-in setting. BRIDGE_TARGET_R unset (or 1.0) is the friend's frozen 1:1 rule;
#: 0.75 is the #866 result (passed every registered check, but a change to his rule: Jx's decision).
LIVE_CONFIG = LTFSweepConfig(min_session_bars=0, target_r=float(__import__("os").environ.get("BRIDGE_TARGET_R") or 1.0))
#: #868 addendum E: forward-only paper variants of the friend's model (the top 3 vetted combinations). Never traded live
#: unless Jx chooses one; "ltf_sweep#868W" is the registered pass W.
FRIEND_VARIANTS = {
    "ltf_sweep#868W": dict(lookback_candles=6, min_penetration=2.0, confirm_within_bars=45, min_fvg_size=0.5, entry_at="mid",
                           stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0),
    "ltf_sweep#868a": dict(lookback_candles=3, min_penetration=0.5, confirm_within_bars=20, min_fvg_size=1.0, entry_at="mid",
                           stop_buffer_points=2.0, target_r=0.5, max_risk_points=60.0),
    "ltf_sweep#868c": dict(lookback_candles=3, min_penetration=1.0, confirm_within_bars=45, min_fvg_size=1.0, entry_at="mid",
                           stop_buffer_points=2.0, target_r=0.5, max_risk_points=60.0),
    # #872 information only (never a pass): Jx's list #1, robust to a 1-minute-late entry; forward data decides
    "ltf_sweep#872i": dict(lookback_candles=5, min_penetration=0.5, confirm_within_bars=40, min_fvg_size=0.75, entry_at="mid",
                           stop_buffer_points=0.0, target_r=0.45, max_risk_points=30.0, min_risk_points=5.0, session_end=840,
                           require_choch=False),
}
OWN = ("silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal")   # ote_retracement repaints (#822 replay gate)
#: #825 forward-only variants: the same setups with a 1.0R target ("name@1.0"). Entries and stops are unchanged.
VARIANTS = tuple(f"{n}@{r}" for r in ("1.0", "1.25") for n in OWN)   # 1.25R: #827 (shape from #826)
#: #828: session opening-range retest at the Lucid shape (1.25R), name -> (session, range minutes).
SESSION_ORB = {"session_orb_ASIA_30": ("ASIA", 30), "session_orb_LONDON_30": ("LONDON", 30), "session_orb_NY_15": ("NY", 15),
               # #829: ES (MES) engines, range 8-60 points; run with BRIDGE_MARKET=ES
               "session_orb_ES_NY_15": ("NY", 15), "session_orb_ES_LONDON_30": ("LONDON", 30)}
SESSION_ORB_RANGE = {"session_orb_ES_NY_15": (8.0, 60.0), "session_orb_ES_LONDON_30": (8.0, 60.0)}
#: #835: the same five streams at 1.5R for LucidDaily accounts ("<name>@1.5").
SESSION_ORB_DAILY = tuple(f"{n}@1.5" for n in SESSION_ORB)
#: #886 forward-only paper model (observation, not a pass): NQ RTH opening-gap fade, gap >= 0.25%, target and stop half
#: the gap (strategies/gap_overnight.py). Never traded live unless Jx chooses it after forward data.
GAP = {"gap_nq_886": (0.25, 0.5, 0.5)}


def _orb_base(strategy: str) -> tuple[str, float]:
    base, _, r = strategy.partition("@")
    return base, float(r) if r else 1.25
STRATEGY_NAMES = frozenset({"ltf_sweep", *FRIEND_VARIANTS, *OWN, *VARIANTS, *SESSION_ORB, *SESSION_ORB_DAILY, *GAP})
#: Calendar days of history before today's session that each model reads (turtle_soup needs the prior day's range;
#: 5 days matches the #822 replay gate).
LOOKBACK_DAYS = {"ltf_sweep": 0, **{n: 0 for n in FRIEND_VARIANTS}, **{n: 0 for n in SESSION_ORB}, **{n: 0 for n in SESSION_ORB_DAILY}, **{n: 5 for n in OWN}, **{n: 5 for n in VARIANTS}, **{n: 5 for n in GAP}}
OHLCV = ["ts", "open", "high", "low", "close", "volume"]
CONFIG_CLASS = {"silver_bullet": "SilverBulletConfig", "turtle_soup": "TurtleSoupConfig", "ob_retest": "OBRetestConfig",
                "breaker_retest": "BreakerConfig", "sfp_reversal": "SFPConfig"}
STEP_5M = pd.Timedelta("5min")


def closed_5m(bars1m: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    """5-minute bars whose five minutes have all closed by ``now``, with time columns."""
    if bars1m.empty:
        return bars1m
    five = D.resample(bars1m[OHLCV], "5min")
    five = five[five["ts"] + STEP_5M <= now].reset_index(drop=True)
    return D.add_time_columns(five) if not five.empty else five


def orders(strategy: str, bars1m: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    """The model's orders from the bars known at ``now`` (1-minute bars with time columns)."""
    if strategy == "ltf_sweep":
        return generate_orders(bars1m, LIVE_CONFIG)
    if strategy in FRIEND_VARIANTS:
        import dataclasses
        o = generate_orders(bars1m, dataclasses.replace(LTFSweepConfig(min_session_bars=0), **FRIEND_VARIANTS[strategy]))
        if not o.empty:
            o["strategy"] = strategy
        return o
    if strategy in GAP:
        from strategies.gap_overnight import GapConfig, gap_orders
        o = gap_orders(bars1m, GapConfig(*GAP[strategy]))
        if not o.empty:
            o["strategy"] = strategy
        return o
    if _orb_base(strategy)[0] in SESSION_ORB:
        from strategies import session_orb
        base, r = _orb_base(strategy)
        sess, length = SESSION_ORB[base]
        lo, hi = SESSION_ORB_RANGE.get(base, (20.0, 150.0))
        return session_orb.generate_orders(bars1m, session_orb.SessionORBConfig(session=sess, range_minutes=length, target_r=r,
                                                                                min_range=lo, max_range=hi))
    five = closed_5m(bars1m, now)
    if five.empty:
        return pd.DataFrame()
    if "@" in strategy:
        base, r = strategy.split("@")
        module, _ = registry.STRATEGIES[base]
        cls = getattr(module, CONFIG_CLASS[base])
        extra = {"target_mode": "fixed_r"} if base == "turtle_soup" else {}
        o = module.generate_orders(five, cls(target_r=float(r), **extra))
        if not o.empty:
            o["strategy"] = strategy
        return o
    return registry.generate(strategy, five)


def session_minutes(strategy: str) -> tuple[int, int] | None:
    """(entry cutoff, flat) minutes for a #828 session engine, from strategies/session_orb.SESSIONS; None otherwise."""
    base = _orb_base(strategy)[0]
    if base not in SESSION_ORB:
        return None
    from strategies.session_orb import SESSIONS
    _, deadline, flat = SESSIONS[SESSION_ORB[base][0]]
    return deadline, flat
