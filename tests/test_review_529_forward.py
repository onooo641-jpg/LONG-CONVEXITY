import pandas as pd

import scripts.review_529_forward as R


def test_combined_rule():
    w389 = pd.DataFrame({"coin": ["A", "B", "C"], "day": ["2026-12-02", "2026-12-02", "2026-11-30"], "ret": [0.05, 0.10, 0.2], "size": [1, 1, 1]})
    w520 = pd.DataFrame({"coin": ["A", "D"], "day": ["2026-12-02", "2026-12-03"], "ret": [0.0, 0.0], "ret522": [0.02, None], "size": [1, 1]})
    f = R.combined(w389, w520)
    # A: #522 wins the coin-day (0.02); B: #389 (0.10); C: before the window; D: next close not known yet
    assert sorted(zip(f["coin"], f["rule"], f["r"])) == [("A", "522", 0.02), ("B", "389", 0.10)]
