from scripts.radar import substantive


def test_navigation_lines_are_not_rule_changes():
    assert substantive("Topstep Payout Policy\nUpdated this week\nEOD Payouts") == []


def test_rule_text_is_kept():
    lines = "Max per payout request $2,000\nThe minimum payout request is now $500 across BluSky trading plans."
    assert len(substantive(lines)) == 2


def test_question_titles_are_navigation_but_rules_with_figures_stay():
    assert substantive("What is the Maximum Loss Limit?\nNew to Topstep? Start here.") == []
    assert substantive("Can I hold 2 accounts? Yes, up to 5 funded accounts.") != []
