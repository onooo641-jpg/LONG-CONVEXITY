import math

import numpy as np
import pandas as pd

import scripts.batch_nf52_55_20261130 as N


def test_parse_and_implied():
    assert N.parse("Will Bitcoin be above $100,000 on December 31?") == ("BTC", "above", 100000.0)
    assert N.parse("Will ETH reach $5k by June?") == ("ETH", "touch", 5000.0)
    assert N.parse("Who will win the election?") is None
    p = N.implied("above", 100.0, 100.0, 0.5, 1.0)
    assert math.isclose(p, N.ncdf(-0.25), rel_tol=1e-9)  # d2 = -0.5*sigma*sqrt(T) at the money
    assert 0 < N.implied("touch", 100.0, 120.0, 0.6, 0.25) < 1


def test_nf53_momentum_and_reversal():
    d = N.DAY
    mk = pd.DataFrame([{"id": "x", "q": "", "category": "c", "final0": "1", "final1": "0", "vol": 1e6}])
    a = np.array([[0, 0.40], [d, 0.40], [2 * d, 0.60], [3 * d, 0.60], [4 * d, 0.60], [5 * d, 0.70], [20 * d, 0.99]])
    mom, rev = N.nf53_trades(mk, {"x": a}, 0.0)
    assert len(mom) == 1 and len(rev) == 1
    assert np.isclose(mom["ret"].iloc[0], (0.70 - 0.60 * 1.001) / (0.60 * 1.001))
    assert np.isclose(rev["ret"].iloc[0], (0.30 - 0.40 * 1.001) / (0.40 * 1.001))
