from scripts.fundingpips_money import status

R = lambda *x: [{"type": t, "usd": str(u)} for t, u in x]


def test_status():
    assert status([]).startswith("NOT STARTED")
    assert status(R(("fee", 77), ("fee", 77))).startswith("BEFORE")
    assert status(R(("fee", 77), ("fee", 77), ("payout", 461))).startswith("AFTER")
    assert status(R(("fee", 77), ("fee", 77), ("payout", 462))).startswith("REMIND")
    assert status(R(("fee", 77), ("payout", 400), ("fee", 77))).startswith("AFTER")


def test_buy_next_account_at_nine_fees():
    r = lambda t, v: {"type": t, "usd": str(v)}
    assert "Buy one more" not in status([r("fee", 77), r("payout", 769)])
    assert "Buy one more" in status([r("fee", 77), r("payout", 770)])


def test_grow_only_after_a_year():
    import datetime as dt
    r = [{"type": "fee", "usd": "77", "date": "2027-01-08"}, {"type": "payout", "usd": "3300", "date": "2027-06-01"}]
    assert "GROW" not in status(r, dt.date(2028, 1, 7))
    assert "Audacity's 2-Step $50K" in status(r, dt.date(2028, 1, 8))
    r[1]["usd"] = "1832"
    assert "Audacity's 2-Step $25K" in status(r, dt.date(2028, 2, 1))
    r[1]["usd"] = "1831"
    assert "GROW" not in status(r, dt.date(2028, 2, 1))


def test_stop_at_the_154_budget():
    assert "STOP" not in status(R(("fee", 77)))
    assert "STOP" in status(R(("fee", 77), ("fee", 68)))
