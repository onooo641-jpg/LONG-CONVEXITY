"""Shared positions folder: Z (futures, this bridge) and the CFD bots (MT5 EA) never hold opposite positions.

docs/PREREG_HEDGE2_20261217.md, rule C (CFD side first). Lucid bans opposite positions across a trader's accounts and
firms, whatever the reason for them. Every engine on the computer writes ONE small file describing what it holds, and
reads everyone else's before acting:

* a CFD bot does not enter if another engine holds the opposite side ("open"), or another CFD bot has claimed it
  ("claim"); Z's resting orders ("resting") do not stop it -- the CFD side goes first;
* Z does not place an order opposite a CFD position or claim, cancels its resting order when one appears, and closes
  its own position if an opposite fill slipped through in the seconds between two checks.

One file per engine (no shared lock: MT5 cannot take this bridge's O_EXCL lock). Folder: MT5's common files folder,
``%APPDATA%\\MetaQuotes\\Terminal\\Common\\Files\\lc_positions`` on Windows, which every MT5 terminal on the machine
reads with FILE_COMMON. Each file holds one line:

    engine,direction,state,since_epoch,until_epoch,updated_epoch

``direction`` is +1/-1 (0 when flat); ``state`` is flat | resting | claim | open; times are UTC epoch seconds. A state
counts only until ``until`` (the engine's flat time), so a crashed engine cannot block the next day. Writes go to a
temporary file and are renamed into place, so a reader never sees half a line.
"""

from __future__ import annotations

import os
import pathlib
import time
from dataclasses import dataclass

import pandas as pd

BLOCKING_FOR_Z = frozenset({"open", "claim"})


@dataclass(frozen=True)
class Row:
    engine: str
    direction: int
    state: str
    since: int
    until: int
    updated: int


def _epoch(ts: pd.Timestamp) -> int:
    return int(pd.Timestamp(ts).tz_convert("UTC").timestamp())


class PosLinkError(RuntimeError):
    """A file in the folder could not be read; callers treat that as 'do not enter'."""


class PosLink:
    def __init__(self, folder: str | pathlib.Path, engine: str) -> None:
        self.folder = pathlib.Path(folder)
        self.engine = engine
        self.folder.mkdir(parents=True, exist_ok=True)

    def _file(self, engine: str) -> pathlib.Path:
        safe = "".join(ch if ch.isalnum() or ch in "-_." else "_" for ch in engine)
        return self.folder / f"{safe}.csv"

    def publish(self, direction: int, state: str, since: pd.Timestamp, until: pd.Timestamp, now: pd.Timestamp) -> None:
        line = f"{self.engine},{int(direction)},{state},{_epoch(since)},{_epoch(until)},{_epoch(now)}\n"
        path = self._file(self.engine)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(line, encoding="ascii")
        os.replace(tmp, path)

    def read(self, now: pd.Timestamp) -> list[Row]:
        """Every OTHER engine's live row (until > now). Raises PosLinkError on an unreadable file."""
        out, t = [], _epoch(now)
        for p in sorted(self.folder.glob("*.csv")):
            if p == self._file(self.engine):
                continue
            text = None
            for attempt in range(5):               # Windows: a file the EA is renaming can refuse for a moment
                try:
                    text = p.read_text(encoding="ascii").strip()
                    break
                except FileNotFoundError:
                    text = ""                      # renamed away between the listing and the read
                    break
                except OSError as exc:
                    if attempt == 4:
                        raise PosLinkError(f"{p.name}: {exc}") from exc
                    time.sleep(0.1)
            if not text:
                continue
            parts = text.splitlines()[0].split(",")
            try:
                r = Row(parts[0], int(parts[1]), parts[2], int(parts[3]), int(parts[4]), int(parts[5]))
            except (IndexError, ValueError) as exc:
                raise PosLinkError(f"{p.name}: unreadable line {text!r}") from exc
            if r.engine != self.engine and r.until > t:
                out.append(r)
        return out

    def opposite(self, direction: int, now: pd.Timestamp, states=BLOCKING_FOR_Z) -> list[Row]:
        """Other engines holding (or claiming) the side opposite ``direction``."""
        return [r for r in self.read(now) if r.state in states and r.direction == -int(direction)]
