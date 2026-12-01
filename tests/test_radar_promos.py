import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import radar_promos as P  # noqa: E402


def test_topstep_2b_club_terms():
    t = ("Last updated: November 25, 2026 For a limited time, get 25% off any Challenge or Trading Combines with Daily Loss "
         "Limit account when you use promo code “2BILLION25” at checkout. Offer valid for all traders and cannot be combined "
         "with other promotional offers. Offer valid from 11/25/2026 through 11/30/2026 only.")
    got = P.extract(t)
    assert got[0]["pct"] == 25 and got[0]["code"] == "2BILLION25"
    assert got[0]["dates"] == "11/25/2026 to 11/30/2026 (page)"


def test_referral_promo_with_month_end():
    t = ("Friendsgiving Promotion: Starting November 16, 2026, through the end of November, your Referral Code will offer "
         "50% off (up from the standard 15%)!")
    (o,) = P.extract(t)
    assert o["pct"] == 50 and o["dates"] == "until the end of November"


def test_boilerplate_is_ignored():
    t = ("Promo codes do not have any monetary value and cannot be redeemed. LIMITED TIME ONLY Get a FREE, 100% Off demo "
         "trading account! Take 50% off at the first target and let the rest run.")
    assert P.extract(t) == []


def test_run_writes_report_and_marks_new(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(P, "REPORT", tmp_path / "r.md")
    monkeypatch.setattr(P, "PAGES", {"Topstep": ["https://www.topstep.com/"], "Lucid": ["https://lucidtrading.com/"]})
    pages = {"https://www.topstep.com/": '<a href="/sale-terms-and-conditions">t</a> Save 40% off with code SAVE40 today.',
             "https://www.topstep.com/sale-terms-and-conditions": "Offer: 40% off with code SAVE40. Valid from 12/1/2026 through 12/3/2026."}

    def fetch(u):
        return (200, pages[u]) if u in pages else (403, "")
    lines = P.run(fetch, today="2026-12-01")
    assert any("NEW Topstep" in x for x in lines)
    rep = (tmp_path / "r.md").read_text()
    assert "SAVE40" in rep and "lucidtrading.com" in rep    # unreachable page listed
    lines2 = P.run(fetch, today="2026-12-02")
    assert not any("NEW" in x for x in lines2)               # same offer next day is not new
