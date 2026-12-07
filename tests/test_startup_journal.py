from bridge.live import authenticate_or_journal


class J:
    def __init__(self):
        self.rows = []

    def write(self, event, **kw):
        self.rows.append((event, kw))


class Broker:
    def __init__(self, fail_times):
        self.fail_times, self.calls = fail_times, 0

    def authenticate(self):
        self.calls += 1
        if self.calls <= self.fail_times:
            raise RuntimeError("GET /v1/api/accounts/Sim101 -> connection refused")


def test_failure_is_journaled_and_returns_false():
    j, b = J(), Broker(fail_times=99)
    assert authenticate_or_journal(b, j, tries=3, sleep=lambda s: None) is False
    assert [r[0] for r in j.rows] == ["startup_failed"] * 3
    assert "connection refused" in j.rows[0][1]["error"]


def test_recovery_on_retry():
    j, b = J(), Broker(fail_times=1)
    assert authenticate_or_journal(b, j, tries=3, sleep=lambda s: None) is True
    assert [r[0] for r in j.rows] == ["startup_failed", "startup_recovered"]


def test_inactive_subscription_stops_at_once_with_clear_reason():
    class Inactive:
        def authenticate(self):
            raise RuntimeError("GET /v1/api/accounts/Sim101 -> HTTP 401: b'{\"error\": \"This account is inactive, "
                               "please purchase a subscription.\"}'")
    j = J()
    assert authenticate_or_journal(Inactive(), j, tries=3, sleep=lambda s: None) is False
    assert len(j.rows) == 1 and "subscription inactive" in j.rows[0][1]["why"]
