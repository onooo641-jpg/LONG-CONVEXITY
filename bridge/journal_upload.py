"""Send the day's journal to the repo after each session, so the live run can be checked without anyone copying files.

After the trading loop ends, ``bridge.live`` calls :func:`upload`. It writes a redacted copy of the journal to
``data/live/journal_<engine>.jsonl`` and pushes it to the working branch **from a temporary git worktree**, so the
checkout the bot runs from is never touched (no commit, no merge, no changed files there). ``scripts/live_check.py``
then compares it with the forward log on the next scheduled check-in.

Rules:
- It never raises and never blocks trading: it runs after the loop, every git call has a timeout, and any failure is
  journaled as ``journal_upload_failed`` and logged.
- Account identifiers, tokens, passwords, keys and e-mail addresses are replaced with "redacted" before the copy
  leaves the machine. The order key field ("key", e.g. ``2026-12-10|buy``) is kept.
- Off with ``BRIDGE_JOURNAL_PUSH=0``. Only used for ``--live`` and dry runs started from a git checkout.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile

BRANCH = os.environ.get("BRIDGE_JOURNAL_BRANCH", "claude/ict-trading-resources-ugh07b")
DEST_DIR = pathlib.Path("data/live")
GIT_TIMEOUT_S = 120
PUSH_TRIES = 3

#: Field names whose values never leave the machine (compared lower-case, without "_").
SECRET_FIELDS = {"accountid", "accountname", "account", "accountspec", "token", "accesstoken", "secret", "password",
                 "apikey", "key_secret", "authorization", "email", "username", "user", "webhooksecret"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def _norm(name: str) -> str:
    return name.lower().replace("_", "").replace("-", "")


def redact(obj):
    """A copy of ``obj`` with secret fields and e-mail addresses replaced."""
    if isinstance(obj, dict):
        return {k: ("redacted" if _norm(str(k)) in SECRET_FIELDS else redact(v)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [redact(v) for v in obj]
    if isinstance(obj, str):
        return EMAIL.sub("redacted", obj)
    return obj


def redacted_lines(journal_path: pathlib.Path) -> list[str]:
    out = []
    for line in journal_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.dumps(redact(json.loads(line)), sort_keys=True, default=str))
        except json.JSONDecodeError:
            continue                     # a half-written last line; the next upload carries it
    return out


def _git(args, cwd, timeout=GIT_TIMEOUT_S):
    # No credential prompt may ever wait for a person: fail fast instead (the push then reports failed).
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env)


def upload_label(cfg) -> str:
    """File label without the account: market, strategy and a short hash of the engine id (which holds it)."""
    import hashlib
    h = hashlib.sha1(str(cfg.engine_id).encode()).hexdigest()[:8]
    return f"{cfg.market}_{cfg.strategy}_{h}"


def enabled() -> bool:
    return os.environ.get("BRIDGE_JOURNAL_PUSH", "1") != "0"


def upload(journal_path, engine_id: str = "NQ", repo=".", branch: str = BRANCH, journal=None) -> str:
    """Push a redacted copy of the journal. Returns a short status; never raises."""
    def note(event, **f):
        if journal is not None:
            try:
                journal.write(event, **f)
            except Exception:  # noqa: BLE001 -- reporting must not fail the caller
                pass

    tmp = None
    repo = pathlib.Path(repo)
    try:
        if not enabled():
            return "off"
        journal_path = pathlib.Path(journal_path)
        if not journal_path.exists():
            return "no journal"
        if _git(["rev-parse", "--is-inside-work-tree"], repo).returncode != 0:
            return "not a git checkout"
        lines = redacted_lines(journal_path)
        name = re.sub(r"[^A-Za-z0-9_-]", "_", str(engine_id or "NQ"))
        rel = DEST_DIR / f"journal_{name}.jsonl"
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="journal_upload_"))
        wt = tmp / "wt"
        for attempt in range(PUSH_TRIES):
            r = _git(["fetch", "-q", "origin", branch], repo)
            if r.returncode != 0:
                raise RuntimeError(f"fetch: {r.stderr.strip()[:200]}")
            if wt.exists():
                _git(["worktree", "remove", "--force", str(wt)], repo)
            r = _git(["worktree", "add", "-q", "--detach", str(wt), "FETCH_HEAD"], repo)
            if r.returncode != 0:
                raise RuntimeError(f"worktree: {r.stderr.strip()[:200]}")
            dest = wt / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
            _git(["add", str(rel)], wt)
            if _git(["diff", "--cached", "--quiet"], wt).returncode == 0:
                return "unchanged"
            r = _git(["-c", "user.name=bridge", "-c", "user.email=bridge@localhost", "commit", "-q", "-m",
                      f"live journal {name} ({len(lines)} rows)"], wt)
            if r.returncode != 0:
                raise RuntimeError(f"commit: {r.stderr.strip()[:200]}")
            r = _git(["push", "-q", "origin", f"HEAD:{branch}"], wt)
            if r.returncode == 0:
                note("journal_uploaded", path=str(rel), rows=len(lines))
                return "pushed"
            # Someone else pushed in between: start again from the new tip (never force).
        raise RuntimeError(f"push rejected {PUSH_TRIES} times: {r.stderr.strip()[:200]}")
    except Exception as exc:  # noqa: BLE001 -- an upload problem must never reach the trading code
        note("journal_upload_failed", error=str(exc)[:300])
        return f"failed: {exc}"
    finally:
        if tmp is not None:
            try:
                _git(["worktree", "remove", "--force", str(tmp / "wt")], repo, timeout=30)
                _git(["worktree", "prune"], repo, timeout=30)
            except Exception:  # noqa: BLE001
                pass
            shutil.rmtree(tmp, ignore_errors=True)
