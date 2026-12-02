"""News blackout: no new entry from a few minutes before to a minute after a scheduled major release.

Topstep bans "trading your full Maximum Position Size directly into a scheduled major news event" (help article
10305426). The only release inside the friend's 09:30-15:30 window that Topstep's own list names is the FOMC decision
(14:00 ET); the calendar comes from the Federal Reserve's page (fetch job `ufomc` -> data/public/fomc_calendar.json).
Open positions are left alone: the rule is about entering into the release.

2026-12-02: Finotive's funded accounts bar opening, closing or triggering orders 2 minutes either side of every
high-impact release (help article 28). `load_events` therefore also reads the general calendar written by fetch job
`unewscal` (data/public/news_calendar.json: {"events": [{"time_utc", "title", "country", "impact"}]}, high-impact USD
releases), and takes several files separated by commas. The window is set per firm (config news_before_min/after_min).
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

NY = "America/New_York"


def load_events(path: str | Path) -> list[pd.Timestamp]:
    """Scheduled releases as sorted UTC timestamps. FOMC file: 14:00 ET on each meeting's last day. General calendar:
    every high-impact USD event with a clock time. ``path`` may list several files separated by commas."""
    out = []
    for one in str(path).split(","):
        one = one.strip()
        if not one:
            continue
        d = json.loads(Path(one).read_text())
        for m in d.get("meetings", []):
            day = pd.Timestamp(f"{m['day_end']} {m['month_end']} {m['year']} 14:00")
            out.append(day.tz_localize(NY).tz_convert("UTC"))
        for e in d.get("events", []):
            if str(e.get("impact", "")).lower() == "high" and e.get("country", "USD") == "USD" and e.get("time_utc"):
                out.append(pd.Timestamp(e["time_utc"]).tz_convert("UTC") if pd.Timestamp(e["time_utc"]).tzinfo
                           else pd.Timestamp(e["time_utc"]).tz_localize("UTC"))
    return sorted(set(out))


def in_blackout(now: pd.Timestamp, events: list[pd.Timestamp], before_min: int = 5, after_min: int = 1):
    """The event whose window [event - before, event + after] contains ``now``, else None."""
    for ev in events:
        if ev - pd.Timedelta(minutes=before_min) <= now <= ev + pd.Timedelta(minutes=after_min):
            return ev
    return None
