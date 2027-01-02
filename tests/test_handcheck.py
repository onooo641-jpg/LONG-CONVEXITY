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


def own_cash(path, T, ver=2):
    """highest sum paid in at any purchase, minus only the payouts that had arrived by that day; counted from the cash book, not from the program's own limit"""
    book = []
    money, *_ = year(path, T, ver, book)
    buys = sorted(d for d, v in book if v < 0)
    return max(-sum(v for d, v in book if d < b or d == b) for b in buys), money, book


def test_highest_own_cash_stays_under_154():
    """at every purchase: after early wins followed by losses, and in 3,000 random histories with good and bad trades"""
    g, late = np.random.default_rng(3336), 0
    for n in range(3000):
        wins = n % 9 if n < 900 else 0
        r = np.where(g.random(260) < g.uniform(.1, .35), g.uniform(60, 480, 260), -60.)
        if wins:
            r = np.r_[np.full(wins, 480.), np.full(260 - wins, -60.)]
        top, money, book = own_cash([(7 * (i // 5) + i % 5, i) for i in range(260)], table(list(r)))
        assert top <= 154.5
        asked = [d for d, v in book if v > 0]
        late += bool(asked) and any(v < 0 and d > min(asked) for d, v in book)
    assert late > 300                                                       # enough histories buy again after a payout, otherwise nothing is tested
