from scripts.country_watch import changes, facts


def test_topstep_and_lucid_changes_are_caught():
    a = {"t": facts("Countries ineligible: Kenya"), "l": facts("Payout methods: WorkMarket, PayPal, crypto USDT")}
    b = {"t": facts("Challenges only: Kenya Malaysia"), "l": facts("Payout methods: WorkMarket, PayPal")}
    out = changes(a, b)
    assert any("now named: t" in x for x in out) and any("gone ['crypto', 'usdt']" in x for x in out)
    assert changes(b, b) == [] and changes(b, {}) == []
