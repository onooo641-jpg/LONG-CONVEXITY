"""LUCIDREPLAY: live bot with Jx's Lucid settings vs the research book the Lucid figures use
(docs/PREREG_LUCIDREPLAY_20261210.md).

    uv run python -m scripts.lucid_replay_20261210
"""
from __future__ import annotations

import dataclasses as dc
import json
import logging
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.prop_replay_20261201 as PR
from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.topstepx import DryRunBroker, snap_entry
from ict import data as D

NY = PR.NY
RISK = 1300.0


def cfg():
    return dc.replace(PR.cfg(), preset="LucidFlex 50K", max_contracts=40, daily_loss_limit=1200.0, consistency=0.40,
                      use_guard=False)


def replay(day: str) -> dict:
    logging.disable(logging.CRITICAL)
    bars = PR.day_bars(day)
    if bars.empty:
        return {"day": day, "placed": [], "empty": True, "events": {}}
    with tempfile.TemporaryDirectory() as tmp:
        j = Journal(Path(tmp) / "j.jsonl")
        conf = cfg()
        eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=bars[["ts", "open", "high", "low", "close",
                                                                                 "volume"]]),
                         journal=j, risk_usd=RISK)
        start = pd.Timestamp(f"{day} 09:30", tz=NY).tz_convert("UTC")
        end = pd.Timestamp(f"{day} 15:30", tz=NY).tz_convert("UTC")
        for minute in pd.date_range(start, end, freq="1min"):
            eng.tick(minute)
            if eng.closed:
                break
        rows = j.read()
    # Addendum A: score the entry the broker payload carries (bracket_levels snaps it), not the journal's raw midpoint.
    placed = [(1 if r["side"] == "buy" else -1, snap_entry(float(r["entry"]), r["side"], 0.25), float(r["stop"]),
               float(r["target"]), int(r["qty"])) for r in rows if r["event"] == "placed"]
    ev: dict[str, int] = {}
    for r in rows:
        ev[r["event"]] = ev.get(r["event"], 0) + 1
    return {"day": day, "placed": placed, "empty": False, "events": ev}


def main() -> int:
    import scripts.friend_combo_875_20261203 as C875
    days_all = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet", columns=["ts"])["ts"]
    days_all = pd.Series(days_all.dt.tz_convert(NY).dt.normalize().dt.date.unique())
    days_all = sorted(d for d in days_all if pd.Timestamp("2016-01-04").date() <= d <= pd.Timestamp("2026-10-27").date()
                      and pd.Timestamp(d).dayofweek < 5)
    rng = np.random.default_rng(PR.SEED)
    sample = sorted(str(d) for d in rng.choice(days_all, size=PR.N_DAYS, replace=False))
    book = C875._book(C875._bars(), {}, RISK, False)
    book["day"] = book["trading_date"].astype(str)
    with ProcessPoolExecutor(4) as pool:
        res = list(pool.map(replay, sample))
    cls = {"identical": [], "qty-only": [], "price-only": [], "logic": []}
    nodata, extra, no_trade = [], [], 0
    for r in res:
        if r["empty"]:
            nodata.append(r["day"])
            continue
        b = book[book["day"] == r["day"]]
        want = [(int(np.sign(x.direction)), float(x.entry_price), float(x.stop_price), float(x.target_price),
                 int(min(x.contracts, 40))) for x in b.itertuples()]
        got = r["placed"]
        if not want:
            no_trade += 1
            if got:
                extra.append(r["day"])
            continue
        kind = "identical"
        for w in want:
            same_px = [g for g in got if g[0] == w[0] and np.allclose(g[1:4], w[1:4], atol=1e-6)]
            same_dir = [g for g in got if g[0] == w[0]]
            if same_px and any(g[4] == w[4] for g in same_px):
                continue
            if same_px:
                kind = "qty-only" if kind == "identical" else kind
            elif same_dir:
                kind = "price-only" if kind in ("identical", "qty-only") else kind
            else:
                kind = "logic"
        cls[kind].append((r["day"], want, got, r["events"]))
    n = sum(len(v) for v in cls.values())
    print(f"LUCIDREPLAY: {len(res)} random days (seed {PR.SEED}), LucidFlex 50K, Z at ${RISK:,.0f}, guard off, 40-micro cap")
    print(f"   days without data {len(nodata)}; days with no book trade {no_trade} (bot placed an unfilled order on "
          f"{len(extra)})")
    print(f"   days with a book trade {n}: identical {len(cls['identical'])} ({len(cls['identical']) / max(n, 1):.1%}); "
          f"qty-only {len(cls['qty-only'])}; price-only {len(cls['price-only'])}; logic {len(cls['logic'])}")
    for k in ("qty-only", "price-only", "logic"):
        for day, want, got, ev in cls[k]:
            print(f"   {k}: {day} book {want} | bot {got} | journal {json.dumps(ev, sort_keys=True)}")
    ok = len(cls["identical"]) >= 0.98 * n and not cls["logic"]
    print(f"VERDICT {'PASS' if ok else 'NOT YET: explain or fix each listed day, then re-run'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
