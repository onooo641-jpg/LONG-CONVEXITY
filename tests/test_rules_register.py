from backtest.rules_register import CATEGORIES, REGISTER


def test_every_product_lists_every_category_with_a_source_and_valid_status():
    for product, rows in REGISTER.items():
        assert set(rows) == set(CATEGORIES), f"{product}: {set(CATEGORIES) ^ set(rows)}"
        for cat, (st, src, note) in rows.items():
            assert st in ("modelled", "ok", "risk", "unknown", "restricted"), (product, cat)
            assert src and note, (product, cat)
