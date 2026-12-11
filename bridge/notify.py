"""Phone alerts for the live bot: post selected journal events to an ntfy.sh topic.

Off unless BRIDGE_NTFY_TOPIC is set. ntfy.sh is free and needs no account: install the ntfy app on the phone and subscribe
to the same topic. Anyone who knows the topic name can read the alerts, so use a long random one (e.g. from
``python -c "import secrets;print('jx-bot-'+secrets.token_hex(8))"``). Never put a password or key in the topic.

Alerts never block or break trading: they are sent on a background thread, errors are swallowed, and the same event is
sent at most once per ``REPEAT_S`` seconds.
"""
from __future__ import annotations

import os
import threading
import time
import urllib.request

URL = "https://ntfy.sh/"
REPEAT_S = 600

# event -> (priority 1-5, short title). Anything ending in "_failed" or "_error" is also alerted at priority 4.
EVENTS = {
    "session_start": (2, "bot started"),
    "recovered": (4, "restarted mid-session: today's orders recovered, not resent"),
    "startup_found_open": (5, "UNKNOWN open order/position at start: no entries today, check the platform"),
    "placed": (3, "order placed"),
    "placed_unconfirmed": (4, "order errored but is on the account: treated as placed"),
    "place_outcome_unknown": (5, "order outcome unknown: not resent, check the platform"),
    "flattened": (3, "position flattened"),
    "session_done": (2, "session done"),
    "broker_error": (5, "BROKER ERROR"),
    "tick_error": (4, "tick error"),
    "tick_crash": (5, "unexpected error in the bot (it carries on)"),
    "gave_up": (5, "BOT STOPPED after repeated errors: check the platform now"),
    "stale_feed": (4, "stale data feed: not trading"),
    "flatten_check_failed": (5, "positions unreadable: flattening blind"),
    "flatten_failed": (5, "FLATTEN FAILED: check the account now"),
    "blocked": (3, "order blocked by a guard"),
    "blocked_hedge": (4, "order blocked: would hedge"),
    "session_end_unproven": (4, "session end not proven flat"),
    "open_orders_unproven": (4, "open orders not proven empty"),
    "order_late": (4, "order sent 45+ s after its bar closed: check the PC's clock, feed and load"),
    "inactivity_warning": (4, "account idle for 18+ days: place one small trade by hand (Lucid deletes at 30)"),
    "payout_allowed": (5, "PAYOUT ALLOWED: request it on Lucid before the next session"),
    "payout_seen": (3, "payout seen on the account"),
}


def _wanted(event: str):
    if event in EVENTS:
        return EVENTS[event]
    if event.endswith("_failed") or event.endswith("_error"):
        return 4, event.replace("_", " ")
    return None


class Notifier:
    def __init__(self, topic: str | None = None, *, post=None, clock=time.monotonic):
        self.topic = topic if topic is not None else os.environ.get("BRIDGE_NTFY_TOPIC") or None
        self._post = post or _post
        self._clock = clock
        self._last: dict[str, float] = {}
        self._lock = threading.Lock()

    def __call__(self, row: dict) -> bool:
        """Send an alert for this journal row if wanted. Returns True if one was queued."""
        if not self.topic:
            return False
        w = _wanted(str(row.get("event", "")))
        if not w:
            return False
        ev = row["event"]
        now = self._clock()
        with self._lock:
            if now - self._last.get(ev, -1e18) < REPEAT_S and ev != "placed":
                return False
            self._last[ev] = now
        prio, title = w
        body = ", ".join(f"{k}={v}" for k, v in row.items() if k not in ("event",) and v is not None)[:900]
        t = threading.Thread(target=self._safe, args=(title, body, prio), daemon=True)
        t.start()
        return True

    def _safe(self, title, body, prio):
        try:
            self._post(URL + self.topic, title, body, prio)
        except Exception:  # noqa: BLE001  alerts must never break trading
            pass


def _post(url, title, body, prio):
    req = urllib.request.Request(url, data=body.encode("utf-8"), method="POST",
                                 headers={"Title": f"NQ bot: {title}", "Priority": str(prio)})
    urllib.request.urlopen(req, timeout=10).read()
