"""bridge/journal_upload.py: redacted journal pushed from a temporary worktree; the bot's checkout is never touched."""
from __future__ import annotations

import json
import subprocess
from types import SimpleNamespace

from bridge.journal import Journal
from bridge.journal_upload import redact, upload, upload_label


def git(*a, cwd):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


def make_repo(tmp_path, branch="work"):
    origin = tmp_path / "origin.git"
    git("init", "-q", "--bare", str(origin), cwd=tmp_path)
    clone = tmp_path / "clone"
    git("clone", "-q", str(origin), str(clone), cwd=tmp_path)
    git("checkout", "-q", "-b", branch, cwd=clone)
    (clone / "README").write_text("x\n")
    git("-c", "user.name=t", "-c", "user.email=t@t", "add", "README", cwd=clone)
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "init", cwd=clone)
    git("push", "-q", "origin", branch, cwd=clone)
    return origin, clone


def test_redact_hides_account_and_email_but_keeps_the_order_key():
    r = redact({"key": "2026-12-10|buy", "account_name": "LFE123", "accountId": 7, "note": "mail jx@example.com",
                "broker": {"account": "LFE123", "orderId": 5}})
    assert r["key"] == "2026-12-10|buy" and r["account_name"] == "redacted" and r["accountId"] == "redacted"
    assert r["note"] == "mail redacted" and r["broker"] == {"account": "redacted", "orderId": 5}


def test_label_does_not_carry_the_account():
    cfg = SimpleNamespace(engine_id="crosstrade:LFE123:NQ", market="NQ", strategy="ltf_sweep")
    lab = upload_label(cfg)
    assert "LFE123" not in lab and lab.startswith("NQ_ltf_sweep_")


def test_upload_pushes_a_redacted_copy_and_leaves_the_checkout_alone(tmp_path, monkeypatch):
    monkeypatch.setenv("BRIDGE_JOURNAL_PUSH", "1")
    origin, clone = make_repo(tmp_path)
    jpath = clone / "data" / "bridge_journal.jsonl"
    j = Journal(jpath)
    j.write("placed", key="2026-12-14T15:00:00+00:00|buy", side="buy", entry=1.0, account_name="LFE123")
    status_before = git("status", "--porcelain", cwd=clone)
    head_before = git("rev-parse", "HEAD", cwd=clone)
    assert upload(jpath, engine_id="NQ_ltf_sweep_ab", repo=clone, branch="work", journal=j) == "pushed"
    assert git("rev-parse", "HEAD", cwd=clone) == head_before, "the bot's checkout must not get a commit"
    assert git("status", "--porcelain", cwd=clone) == status_before
    body = git("show", "work:data/live/journal_NQ_ltf_sweep_ab.jsonl", cwd=origin)
    rows = [json.loads(x) for x in body.splitlines()]
    assert rows[0]["event"] == "placed" and rows[0]["account_name"] == "redacted"
    assert "LFE123" not in body
    assert git("worktree", "list", cwd=clone).count("\n") == 1, "temporary worktree removed"
    # The first upload logged "journal_uploaded" into the journal, so the next one carries that row; after it,
    # an unchanged journal pushes nothing.
    assert upload(jpath, engine_id="NQ_ltf_sweep_ab", repo=clone, branch="work") == "pushed"
    assert upload(jpath, engine_id="NQ_ltf_sweep_ab", repo=clone, branch="work") == "unchanged"


def test_upload_never_raises(tmp_path, monkeypatch):
    monkeypatch.setenv("BRIDGE_JOURNAL_PUSH", "1")
    j = Journal(tmp_path / "j.jsonl")
    j.write("placed", key="k")
    assert upload(tmp_path / "j.jsonl", repo=tmp_path, branch="work").startswith(("not a git", "failed"))
    monkeypatch.setenv("BRIDGE_JOURNAL_PUSH", "0")
    assert upload(tmp_path / "j.jsonl", repo=tmp_path) == "off"
