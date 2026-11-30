import numpy as np
import pandas as pd

import scripts.batch_nf51_20261130 as N


def test_entry_from_last_trade_and_side():
    day = 86_400
    mk = pd.DataFrame([{"id": "a", "q": "", "final0": "1", "final1": "0", "category": "x", "vol": 1e6},
                       {"id": "b", "q": "", "final0": "0", "final1": "1", "category": "x", "vol": 1e6},
                       {"id": "c", "q": "", "final0": "0.5", "final1": "0.5", "category": "x", "vol": 1e6}])
    hist = pd.DataFrame([{"id": "a", "t": t * day, "p": p} for t, p in [(0, 0.5), (10, 0.92), (17, 0.99)]]
                        + [{"id": "b", "t": t * day, "p": p} for t, p in [(0, 0.5), (10, 0.05), (17, 0.01)]]
                        + [{"id": "c", "t": t * day, "p": p} for t, p in [(0, 0.95), (17, 0.95)]])
    t = N.trades(mk, hist, 7, 0.90, 0.0)
    # a: entry at t=10 (17-7), YES at 0.92 wins; b: NO side at 0.95 wins; c: unresolved -> excluded
    assert sorted(t["id"]) == ["a", "b"]
    a = t[t["id"] == "a"].iloc[0]
    assert np.isclose(a["price"], 0.92) and a["win"] == 1
    assert np.isclose(a["ret"], (1 - 0.92 * 1.001) / (0.92 * 1.001))
    b = t[t["id"] == "b"].iloc[0]
    assert np.isclose(b["price"], 0.95) and b["win"] == 1


def test_category_fallback():
    assert N.category(None, "Will Bitcoin reach $100k?") == "crypto"
    assert N.category(None, "Lakers vs. Celtics") == "sports"
    assert N.category(None, "Will Trump win the election?") == "politics"
    assert N.category(None, "Fed decision in March?") == "macro"
    assert N.category("Politics", "anything") == "Politics"
