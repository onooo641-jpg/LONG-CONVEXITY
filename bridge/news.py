"""News blackout: no new entry from a few minutes before to a minute after a scheduled major release.

Topstep bans "trading your full Maximum Position Size directly into a scheduled major news event" (help article
10305426). The only release inside the friend's 09:30-15:30 window that Topstep's own list names is the FOMC decision
(14:00 ET); the calendar comes from the Federal Reserve's page (fetch job `ufomc` -> data/public/fomc_calendar.json).
Open positions are left alone: the rule is about entering into the release.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

NY = "America/New_York"


def load_events(path: str | Path) -> list[pd.Timestamp]:
    """FOMC decisions: 14:00 ET on each meeting's last day (UTC timestamps, sorted)."""
    d = json.loads(Path(path).read_text())
    out = []
    for m in d.get("meetings", []):
        day = pd.Timestamp(f"{m['day_end']} {m['month_end']} {m['year']} 14:00")
        out.append(day.tz_localize(NY).tz_convert("UTC"))
    return sorted(set(out))


def in_blackout(now: pd.Timestamp, events: list[pd.Timestamp], before_min: int = 5, after_min: int = 1):
    """The event whose window [event - before, event + after] contains ``now``, else None."""
    for ev in events:
        if ev - pd.Timedelta(minutes=before_min) <= now <= ev + pd.Timedelta(minutes=after_min):
            return ev
    return None
