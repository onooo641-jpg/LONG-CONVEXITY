"""LIVECHECK: does the live bot do what the forward log (the research engine on the same day) says it should?

    uv run python -m scripts.live_check                 # every data/live/journal_*.jsonl
    uv run python -m scripts.live_check --journal data/bridge_journal.jsonl --model ltf_sweep

Inputs: the bot's journal (uploaded after each session by bridge/journal_upload.py) and the forward log
data/forward/own822_log.csv (forward_822 workflow, Databento data, run each evening). One line per trading day:

  OK      the bot placed the same order (side, entry within one tick, stop and target within one tick) or both
          skipped the day for the same reason
  DATA    same side, prices within PRICE_TOL points: a feed difference (NinjaTrader/CQG vs Databento), not a fault
  CHECK   a difference with an explanation in the journal (stale feed, news blackout, broker error), or an order
          slower than LATE_S seconds
  STOP    an unexplained difference (an order one side has and the other does not, opposite side, wrong size
          class), or an error the bot could not handle (tick_crash, place_outcome_unknown, flatten_failed, gave_up)
  PENDING the forward log has no row for that day yet (it runs after the US close)

A STOP day means: stop trading and look at that day before the next session.
"""
from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

import pandas as pd

FORWARD = Path("data/forward/own822_log.csv")
TICK = 0.25
PRICE_TOL = 2.0                     # points; same tolerance as scripts/reconcile.py
LATE_S = 45.0                       # bridge.live.LATE_ORDER_S
FATAL = {"tick_crash", "place_outcome_unknown", "flatten_failed", "gave_up", "startup_failed",
         "orphan_sweep_failed", "flatten_sweep_failed"}
EXPLAINS = {"stale_feed": "stale feed", "blocked_news": "news blackout", "broker_error": "broker error",
            "tick_error": "tick error", "blocked_hedge": "hedge block"}


def broker_prices(side: str, entry, stop, target, tick: float = TICK):
    """Same as scripts/forward_822.broker_prices: entry snapped to the grid, brackets in whole ticks."""
    from bridge.topstepx import snap_entry
    e = snap_entry(float(entry), side, tick)
    sgn = 1 if side == "buy" else -1
    return e, e - sgn * round(abs(e - float(stop)) / tick) * tick, e + sgn * round(abs(e - float(target)) / tick) * tick


def load_journal(paths) -> pd.DataFrame:
    rows = []
    for p in paths:
        for line in Path(p).read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                r["_file"] = Path(p).name
                rows.append(r)
    d = pd.DataFrame(rows)
    if d.empty:
        return d
    d["ts"] = pd.to_datetime(d["ts"], utc=True, errors="coerce")
    d["et_date"] = d["ts"].dt.tz_convert("America/New_York").dt.date.astype(str)
    return d


def day_of(row) -> str:
    """The trading day of a journal row: the order key or 'day' field when present, else the ET date."""
    for f in ("day",):
        v = row.get(f)
        if isinstance(v, str) and len(v) >= 10:
            return v[:10]
    k = row.get("key")
    if isinstance(k, str) and len(k) >= 10 and k[:4].isdigit():
        return k[:10]
    a = row.get("at")
    if isinstance(a, str) and len(a) >= 10:
        try:
            return str(pd.Timestamp(a).tz_convert("America/New_York").date())
        except (ValueError, TypeError):
            pass
    return row["et_date"]


def judge_day(day: str, j: pd.DataFrame, fwd: pd.DataFrame | None) -> tuple[str, str, list[float]]:
    ev = j["event"].tolist()
    lat = [float(x) for x in j.loc[j["event"] == "order_timing", "latency_s"].dropna()] \
        if "latency_s" in j else []
    fatal = sorted(set(ev) & FATAL)
    placed = j[j["event"] == "placed"]
    skipped = j[j["event"] == "skipped"]
    why = [EXPLAINS[e] for e in sorted(set(ev) & set(EXPLAINS))]
    late = [x for x in lat if x > LATE_S]
    if fatal:
        return "STOP", f"bot error: {', '.join(fatal)}", lat
    if fwd is None:
        return "PENDING", f"no forward row yet; bot placed {len(placed)}, skipped {len(skipped)}", lat

    f_sent = bool(fwd.get("sent", 0) == 1 and isinstance(fwd.get("side"), str))
    f_premise = str(fwd.get("exit_reason")) == "premise_failed"
    b_premise = any(str(w).startswith("premise_failed") for w in skipped.get("why", []))
    if not f_sent and placed.empty:
        status, detail = "OK", "no setup on either side"
    elif f_sent and f_premise and placed.empty and b_premise:
        status, detail = "OK", "both skipped: market already through the entry"
    elif f_sent and placed.empty:
        status = "CHECK" if (why or not skipped.empty) else "STOP"
        detail = f"forward sent {fwd['side']} @ {fwd['entry']}, bot placed nothing" + \
                 (f" ({'; '.join(why + [str(w) for w in skipped.get('why', [])])})" if status == "CHECK" else "")
    elif not f_sent and not placed.empty:
        status, detail = "STOP", f"bot placed {placed.iloc[0]['side']} @ {placed.iloc[0]['entry']}, forward has no order"
    else:
        p = placed.iloc[0]
        same_side = str(p["side"]) == str(fwd["side"])
        # The forward log stores the prices the broker gets (forward_822.broker_prices); the journal stores the raw
        # model prices, so convert them the same way before comparing.
        pe, pst, ptg = broker_prices(str(p["side"]), p["entry"], p["stop"], p["target"])
        de = abs(pe - float(fwd["entry"]))
        ds = abs(pst - float(fwd["stop"]))
        dt = abs(ptg - float(fwd["target"]))
        if not same_side:
            status = "STOP"
        elif max(de, ds, dt) <= TICK + 1e-9:
            status = "OK"
        elif max(de, ds, dt) <= PRICE_TOL:
            status = "DATA"
        else:
            status = "STOP"
        detail = (f"bot {p['side']} {int(p.get('qty', 0) or 0)} @ {pe} stop {pst} tgt {ptg}"
                  f" | forward {fwd['side']} @ {fwd['entry']} stop {fwd['stop']} tgt {fwd['target']}"
                  f" | diff entry {de:.2f} stop {ds:.2f} target {dt:.2f}")
        if f_premise and status in ("OK", "DATA"):
            status, detail = "CHECK", detail + " | forward says premise failed (bot placed)"
        if len(placed) > 1:
            status, detail = "STOP", detail + f" | bot placed {len(placed)} orders"
    if late and status in ("OK", "DATA"):
        status = "CHECK"
    if late:
        detail += f" | late order {max(late):.0f}s (limit {LATE_S:.0f}s)"
    if "dry_run" in placed and len(placed) and bool(placed.iloc[0].get("dry_run")):
        detail += " | dry run"
    return status, detail, lat


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--journal", nargs="*", default=None, help="journal files (default data/live/journal_*.jsonl)")
    ap.add_argument("--model", default="ltf_sweep", help="forward-log model the bot trades (Z = ltf_sweep)")
    ap.add_argument("--since", default=None, help="first ET date to check")
    ap.add_argument("--forward", default=str(FORWARD), help="forward log CSV")
    a = ap.parse_args(argv)
    paths = a.journal if a.journal else sorted(glob.glob("data/live/journal_*.jsonl"))
    if not paths:
        print("LIVECHECK: no live journal uploaded yet (data/live/journal_*.jsonl).")
        return 0
    j = load_journal(paths)
    if j.empty:
        print("LIVECHECK: journal is empty.")
        return 0
    j["tday"] = j.apply(day_of, axis=1)
    fwd = pd.read_csv(a.forward) if Path(a.forward).exists() else pd.DataFrame(columns=["date", "model"])
    fwd["date"] = fwd["date"].astype(str)
    fwd = fwd[fwd["model"] == a.model].drop_duplicates("date", keep="last").set_index("date")
    # Only days the bot actually ran a session (it ticked: placed, skipped, timing, deadline or done).
    active = {"placed", "skipped", "order_timing", "entry_deadline", "session_done", "stale_feed", "blocked_news",
              "tick_crash", "tick_error", "flattened", "early_close_day"} | FATAL
    days = sorted(d for d in j.loc[j["event"].isin(active), "tday"].unique() if not a.since or d >= a.since)
    counts: dict[str, int] = {}
    all_lat: list[float] = []
    print(f"LIVECHECK: {len(paths)} journal file(s), model {a.model}, {len(days)} trading day(s)")
    for d in days:
        st, detail, lat = judge_day(d, j[j["tday"] == d], fwd.loc[d].to_dict() if d in fwd.index else None)
        counts[st] = counts.get(st, 0) + 1
        all_lat += lat
        print(f"  {d}  {st:<7} {detail}")
    if all_lat:
        s = pd.Series(all_lat)
        print(f"order latency: n={len(s)} median {s.median():.1f}s max {s.max():.1f}s, over {LATE_S:.0f}s: "
              f"{int((s > LATE_S).sum())}")
    summary = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
    verdict = "STOP: look at the STOP days before the next session" if counts.get("STOP") else \
        ("CHECK: explained differences or late orders; read them" if counts.get("CHECK") else "OK")
    print(f"VERDICT LIVECHECK: {verdict} ({summary})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
