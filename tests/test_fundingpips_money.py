from scripts.fundingpips_money import status

R = lambda *x: [{"type": t, "usd": str(u)} for t, u in x]


def test_status():
    assert status([]).startswith("NOT STARTED")
    assert status(R(("fee", 77), ("fee", 77))).startswith("BEFORE")
    assert status(R(("fee", 77), ("fee", 77), ("payout", 461))).startswith("AFTER")
    assert status(R(("fee", 77), ("fee", 77), ("payout", 462))).startswith("REMIND")
    assert status(R(("fee", 77), ("payout", 400), ("fee", 77))).startswith("AFTER")
