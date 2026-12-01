from bridge.journal import Journal
from bridge.notify import Notifier


def make(topic="t-abc"):
    sent = []
    clock = [0.0]
    n = Notifier(topic, post=lambda url, title, body, prio: sent.append((url, title, prio)), clock=lambda: clock[0])
    return n, sent, clock


def wait(n_threads=0.2):
    import time
    time.sleep(n_threads)


def test_off_without_topic(monkeypatch):
    monkeypatch.delenv("BRIDGE_NTFY_TOPIC", raising=False)
    assert Notifier()({"event": "flatten_failed"}) is False


def test_alerts_wanted_events_only():
    n, sent, _ = make()
    assert n({"event": "flatten_failed", "error": "x"})
    assert n({"event": "roundtrip_failed"})          # any *_failed
    assert not n({"event": "order_timing"})
    wait()
    assert [s[1] for s in sent] == ["FLATTEN FAILED: check the account now", "roundtrip failed"]
    assert sent[0][0] == "https://ntfy.sh/t-abc" and sent[0][2] == 5


def test_repeat_suppressed_but_orders_always_sent():
    n, sent, clock = make()
    assert n({"event": "stale_feed"})
    assert not n({"event": "stale_feed"})
    clock[0] = 601
    assert n({"event": "stale_feed"})
    assert n({"event": "placed"}) and n({"event": "placed"})


def test_post_error_never_raises(tmp_path):
    def boom(*a):
        raise OSError("no network")
    j = Journal(tmp_path / "j.jsonl", notify=Notifier("t", post=boom))
    j.write("flatten_failed", error="x")
    wait()
    assert j.read()[0]["event"] == "flatten_failed"


def test_notify_exception_never_breaks_journal(tmp_path):
    def bad(row):
        raise RuntimeError("bug")
    j = Journal(tmp_path / "j.jsonl", notify=bad)
    assert j.write("placed")["event"] == "placed"
