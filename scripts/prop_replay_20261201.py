"""Prop live engine, minute by minute, vs the backtest's cached orders (docs/PREREG_PROP_REPLAY_20261201.md).

    uv run python -m scripts.prop_replay_20261201 2>/dev/null | grep -E "^Prop|^   (identical|price-only|logic|no data)|^VERDICT" > docs/jx_runs/prop_replay_20261201.txt
"""
from __future__ import annotations

import json
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from bridge.config import Config
from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.topstepx import DryRunBroker
from ict import data as D

NY = "America/New_York"
N_DAYS, SEED = 150, 1


def cfg() -> Config:
    return Config(username="u", api_key="k", base_url="http://example.invalid", account_id=1, contract_id="CON.F.US.MNQ.Z26",
                  tick_size=0.25, point_value=2.0, webhook_secret="", live=False, live_data=False,
                  cutoff_minute=15 * 60 + 30, flat_minute=16 * 60, max_bar_age_s=150.0, preset="Topstep 50K",
                  account_start=50000.0, profit_target=3000.0, max_loss_limit=2000.0, daily_loss_limit=1000.0,
                  max_contracts=50, safety_mult=1.5, use_guard=False, scaling_plan=False, consistency=0.55)


def day_bars(day: str) -> pd.DataFrame:
    edge = pd.Timestamp(day, tz="UTC")
    f = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet",
                        filters=[("ts", ">=", edge - pd.Timedelta(days=1)), ("ts", "<", edge + pd.Timedelta(days=1))])
    f = D.add_time_columns(f)
    return f[f["trading_date"] == pd.Timestamp(day).date()].reset_index(drop=True)


def replay(day: str) -> dict:
    bars = day_bars(day)
    if bars.empty:
        return {"day": day, "placed": [], "events": {}, "empty": True}
    with tempfile.TemporaryDirectory() as tmp:
        j = Journal(Path(tmp) / "j.jsonl")
        conf = cfg()
        broker = DryRunBroker(conf, bars=bars[["ts", "open", "high", "low", "close", "volume"]])
        eng = LiveEngine(cfg=conf, broker=broker, journal=j, risk_usd=900.0)
        start = pd.Timestamp(f"{day} 09:30", tz=NY).tz_convert("UTC")
        end = pd.Timestamp(f"{day} 15:30", tz=NY).tz_convert("UTC")
        for minute in pd.date_range(start, end, freq="1min"):
            eng.tick(minute)
            if eng.closed:
                break
        rows = j.read()
    placed = [(r["key"].split("|")[0], 1 if r["side"] == "buy" else -1, r["entry"], r["stop"], r["target"])
              for r in rows if r["event"] == "placed"]
    ev: dict[str, int] = {}
    for r in rows:
        ev[r["event"]] = ev.get(r["event"], 0) + 1
    why = [r.get("why") for r in rows if r["event"] in ("stale_feed", "skipped", "blocked", "tick_error")][:3]
    return {"day": day, "placed": placed, "events": ev, "why": why, "empty": False}


def main():
    days_all = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet", columns=["ts"])["ts"]
    days_all = pd.Series(days_all.dt.tz_convert(NY).dt.normalize().dt.date.unique())
    days_all = sorted(d for d in days_all if pd.Timestamp("2016-01-04").date() <= d <= pd.Timestamp("2026-10-27").date()
                      and pd.Timestamp(d).dayofweek < 5)
    rng = np.random.default_rng(SEED)
    sample = sorted(str(d) for d in rng.choice(days_all, size=N_DAYS, replace=False))
    cached = pd.read_parquet(D.PROCESSED_DIR / "ideas_orders_NQ.parquet")
    cached["day"] = cached["trading_date"].astype(str)
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 4
    with ProcessPoolExecutor(workers) as pool:
        res = list(pool.map(replay, sample))
    cls = {"identical": [], "price-only": [], "logic": [], "no data": []}
    for r in res:
        c = cached[cached["day"] == r["day"]]
        want = sorted((pd.Timestamp(x.valid_from).isoformat(), int(x.direction), float(x.entry_price), float(x.stop_price),
                       float(x.target_price)) for x in c.itertuples())
        got = sorted(r["placed"])
        if r["empty"]:
            cls["no data"].append((r["day"], want, got, r))
        elif len(want) == len(got) and all(w[:2] == g[:2] and np.allclose(w[2:], g[2:], atol=1e-6) for w, g in zip(want, got)):
            cls["identical"].append(r["day"])
        elif len(want) == len(got) and all(w[:2] == g[:2] for w, g in zip(want, got)):
            cls["price-only"].append((r["day"], want, got, r))
        else:
            cls["logic"].append((r["day"], want, got, r))
    n = len(res) - len(cls["no data"])
    with_trade = sum(1 for r in res if r["placed"])
    print(f"Prop live engine replay: {len(res)} random days 2016-01..2026-10 (seed {SEED}); days with data {n}; "
          f"days where the engine placed an order {with_trade}")
    print(f"   identical {len(cls['identical'])} ({len(cls['identical']) / max(n, 1):.1%}); price-only {len(cls['price-only'])}; "
          f"logic {len(cls['logic'])}; no data {len(cls['no data'])}")
    for k in ("price-only", "logic", "no data"):
        for day, want, got, r in cls[k]:
            print(f"   {k}: {day} backtest {want} | live {got} | journal {json.dumps(r['events'])} {r.get('why') or ''}")
    ok = len(cls["identical"]) >= 0.98 * n and not cls["logic"]
    print(f"VERDICT {'PASS' if ok else 'NOT YET: explain or fix each logic day, then re-run'}")


if __name__ == "__main__":
    main()
