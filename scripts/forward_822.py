"""#822 forward paper log (docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md, addendum B).

Each weekday after the close: fetch the last 7 days of NQ 1-minute bars (Yahoo NQ=F, free, no key), run the LIVE engine
minute by minute through the latest complete session for the friend's model and each own strategy (DryRunBroker: nothing is
sent anywhere), compare what it sent with the generator given the whole day (live repaint check), and paper-fill the sent
orders with the backtest engine at $900 risk. Appends to data/forward/own822_log.csv; a date already logged is skipped.

    uv run python scripts/forward_822.py
"""
from __future__ import annotations

import dataclasses
import json
import logging
import sys
import tempfile
import urllib.request
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from bridge import signals  # noqa: E402
from bridge.journal import Journal  # noqa: E402
from bridge.live import LiveEngine  # noqa: E402
from bridge.topstepx import DryRunBroker  # noqa: E402
from ict import data as D  # noqa: E402
from bridge.config import Config  # noqa: E402

NY = "America/New_York"
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1m&range=7d"
LOG = Path(__file__).resolve().parent.parent / "data" / "forward" / "own822_log.csv"
OHLCV = ["ts", "open", "high", "low", "close", "volume"]
MODELS = ("ltf_sweep",) + tuple(signals.FRIEND_VARIANTS) + signals.OWN + signals.VARIANTS + tuple(signals.SESSION_ORB) + signals.SESSION_ORB_DAILY + tuple(signals.GAP)   # GAP: #886 paper; VARIANTS: #825/#827; SESSION_ORB: #828/#829; _DAILY: #835


def cfg() -> Config:
    """A dry-run Topstep-50K-shaped config (guards off), as scripts/prop_replay_20261201.py."""
    return Config(username="u", api_key="k", base_url="http://example.invalid", account_id=1, contract_id="CON.F.US.MNQ.Z26",
                  tick_size=0.25, point_value=2.0, webhook_secret="", live=False, live_data=False,
                  cutoff_minute=15 * 60 + 30, flat_minute=16 * 60, max_bar_age_s=150.0, preset="Topstep 50K",
                  account_start=50000.0, profit_target=3000.0, max_loss_limit=2000.0, daily_loss_limit=1000.0,
                  max_contracts=50, safety_mult=1.5, use_guard=False, scaling_plan=False, consistency=0.55)


def yahoo(sym: str = "NQ=F") -> pd.DataFrame:
    req = urllib.request.Request(URL.format(sym=sym), headers={"User-Agent": "Mozilla/5.0 (research script)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.loads(r.read().decode())["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    f = pd.DataFrame({c: q[c] for c in ("open", "high", "low", "close", "volume")})
    f["ts"] = pd.to_datetime(res["timestamp"], unit="s", utc=True)
    f = f.dropna(subset=["open", "high", "low", "close"])
    f["volume"] = f["volume"].fillna(0).astype("uint64")
    return f[OHLCV].sort_values("ts").drop_duplicates("ts").reset_index(drop=True)


def latest_session(bars: pd.DataFrame, now: pd.Timestamp) -> str | None:
    t = D.add_time_columns(bars)
    for d in sorted(t["trading_date"].unique(), reverse=True):
        close = pd.Timestamp(f"{d} 16:05", tz=NY)
        if now >= close and (t["trading_date"] == d).sum() > 600:
            return str(d)
    return None


def risk_for(name: str) -> float:
    """AUDITW (#18): W and the other friend variants are logged at their intended $1,300 risk; everything else at $900."""
    return 1300.0 if name.startswith("ltf_sweep#") else 900.0


def broker_prices(side: str, entry: float, stop: float, target: float, tick: float = 0.25) -> tuple[float, float, float]:
    """AUDITW (#21/#22): the prices the bot actually sends: entry snapped to the grid, brackets in whole ticks."""
    from bridge.topstepx import snap_entry
    e = snap_entry(float(entry), side, tick)
    sgn = 1 if side == "buy" else -1
    return e, e - sgn * round(abs(e - float(stop)) / tick) * tick, e + sgn * round(abs(e - float(target)) / tick) * tick


def run_model(name: str, bars: pd.DataFrame, day: str) -> list[dict]:
    conf = dataclasses.replace(cfg(), strategy=name)
    if "_ES_" in name:                    # #829 MES engines: $5 a point
        conf = dataclasses.replace(conf, point_value=5.0, market="ES", contract_id="CON.F.US.MES.Z26")
    with tempfile.TemporaryDirectory() as tmp:
        j = Journal(Path(tmp) / "j.jsonl")
        eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=bars), journal=j, risk_usd=risk_for(name))
        if signals.session_minutes(name):
            cutoff, flat = signals.session_minutes(name)
            conf = dataclasses.replace(conf, cutoff_minute=cutoff, flat_minute=flat)
            eng.cfg = conf
            sess = signals.SESSION_ORB[name.partition("@")[0]][0]
            t0 = {"ASIA": pd.Timestamp(f"{day} 19:55", tz=NY) - pd.Timedelta(days=1),
                  "LONDON": pd.Timestamp(f"{day} 02:55", tz=NY), "NY": pd.Timestamp(f"{day} 09:25", tz=NY)}[sess]
            span = pd.date_range(t0, t0 + pd.Timedelta(hours=3), freq="1min")
        else:
            start = "06:55" if not name.startswith("ltf_sweep") else "09:30"
            span = pd.date_range(pd.Timestamp(f"{day} {start}", tz=NY), pd.Timestamp(f"{day} 15:29", tz=NY), freq="1min")
        for m in span:
            eng.tick(m.tz_convert("UTC"))
            if eng.closed:
                break
        rows = j.read()
    return [r for r in rows if r["event"] == "placed"]


def whole_day(name: str, bars: pd.DataFrame, day: str) -> pd.DataFrame:
    t = D.add_time_columns(bars[bars["ts"] < pd.Timestamp(f"{day} 18:00", tz=NY).tz_convert("UTC")])
    o = signals.orders(name, t, t["ts"].iloc[-1] + pd.Timedelta(minutes=10))
    if o.empty:
        return o
    return o[pd.to_datetime(o["trading_date"]).dt.date == pd.Timestamp(day).date()]


def main() -> int:
    logging.disable(logging.WARNING)      # the engine's per-minute warnings (e.g. a half-day's stale feed) are not results
    now = pd.Timestamp.now(tz=NY)
    bars = yahoo()
    day = latest_session(bars, now)
    if day is None:
        print("no complete session in the data")
        return 0
    old = pd.read_csv(LOG) if LOG.exists() else pd.DataFrame(columns=["date"])
    if day in set(old["date"].astype(str)):
        print(f"{day} already logged")
        return 0
    out = []
    try:
        es_bars = yahoo("ES=F")
    except Exception as exc:  # noqa: BLE001  the NQ rows still get logged
        print(f"ES fetch failed: {exc}")
        es_bars = None
    feeds = {"NQ": (bars, D.add_time_columns(bars), BacktestConfig(risk_per_trade_usd=900))}
    if es_bars is not None and len(es_bars):
        from scripts.es_test import config_for
        feeds["ES"] = (es_bars, D.add_time_columns(es_bars), config_for("ES"))
    for name in MODELS:
        mk = "ES" if "_ES_" in name else "NQ"
        if mk not in feeds:
            continue
        bars_m, t1m, bcfg = feeds[mk]
        sent = run_model(name, bars_m, day)
        want = whole_day(name, bars_m, day)
        # AUDITW (#20): the repaint check compares the whole order (time, side, entry, stop, target), not just the time
        def _full(vf, side, e, st, tg):
            return (pd.Timestamp(vf).isoformat(), side, round(float(e), 6), round(float(st), 6), round(float(tg), 6))
        want_full = {_full(r.valid_from, "buy" if r.direction > 0 else "sell", r.entry_price, r.stop_price, r.target_price)
                     for r in want.itertuples()} if len(want) else set()
        sent_full = {_full(r["key"].split("|")[0], r["side"], r["entry"], r["stop"], r["target"]) for r in sent}
        risk = risk_for(name)
        if mk == "NQ" and risk != 900.0:
            bcfg = BacktestConfig(risk_per_trade_usd=risk)
        row = {"date": day, "model": name, "sent": len(sent), "generator": len(want),
               "repaint_check": "same" if sent_full == want_full else "DIFFERS", "side": "", "entry": "", "stop": "",
               "target": "", "filled": "", "exit_reason": "", "net_pnl": 0.0, "risk": risk, "net_pnl_strict": 0.0,
               "net_pnl_strict_certain": 0.0, "same_bar_exit": ""}
        if sent and len(want):
            # AUDITW (#21): P&L of the order the engine SENT, at the prices the broker would get (snapped), not of the
            # backtest's own order. "net_pnl" uses the repo's touch fills; "net_pnl_strict" needs a trade through.
            s0 = sent[0]
            o = want[want["valid_from"].map(lambda v: pd.Timestamp(v).isoformat()) == s0["key"].split("|")[0]].iloc[[0]].copy()
            e, st, tg = broker_prices(s0["side"], s0["entry"], s0["stop"], s0["target"])
            o["entry_price"], o["stop_price"], o["target_price"], o["risk_points"] = e, st, tg, abs(e - st)
            r0 = simulate(o, t1m, bcfg).iloc[0]
            rs = simulate(o, t1m, dataclasses.replace(bcfg, entry_fill_mode="through", exit_fill_mode="through")).iloc[0]
            # FILLBAR: strict fills, fill-bar target only when the fill is certain (the pessimistic end).
            rc = simulate(o, t1m, dataclasses.replace(bcfg, entry_fill_mode="through", exit_fill_mode="through",
                                                      fill_bar_target="certain_only")).iloc[0]
            row.update(valid_from=s0["key"].split("|")[0], side=s0["side"], entry=e, stop=st, target=tg, filled=bool(r0["filled"]),
                       exit_reason=str(r0.get("exit_reason", "")), net_pnl=round(float(r0["net_pnl"]) if r0["filled"] else 0.0, 2),
                       net_pnl_strict=round(float(rs["net_pnl"]) if rs["filled"] else 0.0, 2),
                       net_pnl_strict_certain=round(float(rc["net_pnl"]) if rc["filled"] else 0.0, 2),
                       same_bar_exit=bool(r0["filled"] and r0["exit_ts"] == r0["entry_ts"]))
        out.append(row)
        print(f"{day} {name:<16} sent {row['sent']} generator {row['generator']} {row['repaint_check']} "
              f"{row['side']} filled {row['filled']} {row['exit_reason']} ${row['net_pnl']:+,.0f}", flush=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    pd.concat([old, pd.DataFrame(out)], ignore_index=True).to_csv(LOG, index=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
