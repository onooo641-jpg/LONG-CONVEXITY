"""The two errors the outside audit of 2 Jan 2027 found in scripts/handcheck_20270102.py stay fixed."""
import numpy as np

from scripts.handcheck_20270102 import workdays, year


def test_workdays_match_numpy():
    """day 0 of the made-up calendar is a Monday, like 4 January 2027"""
    base = np.datetime64("2027-01-04")
    for day in range(400):
        if (day % 7) < 5:
            for n in (1, 2, 3, 4, 5):
                assert base + np.timedelta64(workdays(day, n), "D") == np.busday_offset(base + np.timedelta64(day, "D"), n)


def table(points):
    n = len(points)
    return dict(clean=np.ones(n, bool), S=np.full(n, 60.), px=np.full(n, 25000.), pts=np.array(points, float),
                mfe=np.maximum(points, 0.), mae=np.maximum(-np.array(points, float), 0.), cost=7.5e-5)


def test_only_losses_cost_at_most_154():
    T = table([-60.] * 260)
    money, first, fees, paid = year([(7 * (i // 5) + i % 5, i) for i in range(260)], T, 2)
    assert first is None and paid == 0 and 140 < fees <= 154.5 and money == -fees


def test_own_money_stays_under_154_after_a_payout():
    """wins until the first payout, then only losses: own money never goes above $154"""
    for wins in range(3, 9):
        T = table([480.] * wins + [-60.] * 600)
        money, first, fees, paid = year([(7 * (i // 5) + i % 5, i) for i in range(260)], T, 2)
        assert money >= -154.5
