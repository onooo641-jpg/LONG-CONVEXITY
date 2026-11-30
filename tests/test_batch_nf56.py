import math

import scripts.batch_nf56_20261130 as N


def test_straddle_pnl():
    rt = math.sqrt(7 / 365)
    s0 = 100.0
    # no move: keep the premium minus costs
    p = N.straddle_pnl(s0, s0, 0.8, 1.0)
    assert math.isclose(p, 0.798 * 0.8 * rt - 2 * 0.0003 - 0.4 * 0.01 * rt, rel_tol=1e-9)
    # a 20% move loses more than the premium
    assert N.straddle_pnl(s0, 80.0, 0.8, 1.0) < 0
