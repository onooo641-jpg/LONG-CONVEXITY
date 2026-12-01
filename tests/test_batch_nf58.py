"""NF58 #804 parsers: offer terms and final price from filing text."""
from scripts.batch_nf58_20261201 import final_price, offer_terms


def test_dutch_range_both_orders():
    assert offer_terms(["at a price not greater than $25.50 nor less than $22.00 per share, net to the seller"]) == (22.0, 25.5, "dutch")
    assert offer_terms(["at a price not less than $8.00 and not more than $9.25 per Share"]) == (8.0, 9.25, "dutch")


def test_fixed_price_takes_the_most_common_value():
    s = ["purchase price of $12.00 per share", "at a purchase price of $12.00 per share in cash", "a price of $1.00 per share fee"]
    assert offer_terms(s) == (12.0, 12.0, "fixed")


def test_unparsed_when_no_price():
    assert offer_terms(["at a price equal to 98% of net asset value per share"]) == (None, None, "unparsed")


def test_final_price_from_results():
    assert final_price(["the Company accepted for purchase 1,234,567 shares at a final purchase price of $24.10 per share"]) == 24.10
    assert final_price(["the final purchase price was $1,005.00 per share"]) == 1005.0
    assert final_price(["no results yet"]) is None


def test_cashout_terms():
    from scripts.batch_nf58b_20261201 import cash_terms
    s = ["stockholders holding fewer than 1,000 shares will receive $4.25 in cash per pre-split share",
         "each holder of fewer than 1,000 shares immediately prior to the reverse stock split will receive $4.25 per pre-split share"]
    assert cash_terms(s) == (4.25, 1000)
    assert cash_terms(["no terms here"]) == (None, None)


def test_peak_capital_counts_overlaps_only():
    import pandas as pd

    from scripts.batch_nf58_20261201 import peak_capital
    d = pd.to_datetime(["2025-01-01", "2025-01-10", "2025-02-01"])
    e = pd.to_datetime(["2025-01-20", "2025-01-25", "2025-02-10"])
    assert peak_capital(d, e, [100.0, 200.0, 500.0]) == 500.0
    assert peak_capital(d[:2], e[:2], [100.0, 200.0]) == 300.0


def test_us_dollar_prefixes_and_ads():
    assert offer_terms(["at a Cash Purchase Price Not Less than US$8.75 per Share and Not More than US$10.25 per Share"]) == (8.75, 10.25, "dutch")
    assert offer_terms(["Purchase Price Not Greater Than U.S.$9.30 Nor Less Than U.S.$8.88 Per Class A Common Share"]) == (8.88, 9.30, "dutch")
    assert offer_terms(["At a Purchase Price of $3.00 per American Depositary Share"]) == (3.0, 3.0, "fixed")


def test_loose_final_price_only_inside_the_range():
    s = ["announced the final results of its tender offer ... at a purchase price of $31.50 per share"]
    assert final_price(s, 30.0, 33.0) == 31.5
    assert final_price(s, 10.0, 12.0) is None


def test_merger_price():
    from scripts.batch_nf58b_20261201 import merger_price
    assert merger_price(["each share will be converted into the right to receive $12.50 per share in cash, without interest"]) == 12.5
    assert merger_price(["nothing"]) is None


def test_cashout_terms_ignore_par_value():
    from scripts.batch_nf58b_20261201 import cash_terms
    s = ["Common Stock, par value $0.001 per share", "holders of fewer than 500 shares will receive $1.25 per pre-split share",
         "common stock, par value $0.001 per share (the Common Stock)"]
    assert cash_terms(s) == (1.25, 500)


def test_merger_price_ads_and_spacing():
    from scripts.batch_nf58b_20261201 import merger_price
    assert merger_price(["converted into the right to receive US $ 120 . 00 per Share in cash without interest"]) == 120.0
    assert merger_price(["for US$2.88 per ADS or US$0.144 per Share in cash"]) == 2.88
    assert merger_price(["for a purchase price of US$14.00 per Share in cash without interest"]) == 14.0
