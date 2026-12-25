"""The $10K simulator's official rules on hand-made days (docs/PREREG_CFDRULES2_20261225.md)."""
import numpy as np
import pytest

import scripts.fp10k_20261225 as N

D0 = int(np.datetime64("2024-01-01", "D").astype("int64"))                  # a Monday


def play(monkeypatch, pts, arm, days=None, zone=(), stop=100.):
    """one trade per weekday from 1 Jan 2024: `pts` in index points; price 10,000, stop 100 points, no costs"""
    n = len(pts)
    ds = [D0]
    while len(ds) < n:
        ds.append(ds[-1] + (3 if (ds[-1] + 3) % 7 == 4 else 1))
    z = np.zeros(n, bool)
    z[list(zone)] = True
    t = dict(S=[stop] * n, px=[10_000.] * n, pts=list(map(float, pts)), mae=[max(0., -x) for x in pts], mfe=[max(0., x) for x in pts])
    N._P.clear()
    N._P.update(t={"66": t}, ent=[d * 1440 + 876 for d in ds], ex=[d * 1440 + 900 for d in ds], cap=15.84, FRAC=0., NEWS=np.zeros(n, bool), cal=z, zone=z, speech=z, nw={}, YRS=1.,
                LO="2024-01-01", HI="2024-12-31")
    ev, req, lo = N.run([(i, 0) for i in range(n)], arm, "66")
    N._P.clear()
    return [(m // 1440 - D0, round(v, 2)) for m, v in ev], [m // 1440 - D0 for m in req]


def test_wait_first_payout_and_money(monkeypatch):
    # day 0 (Mon) +800 pts at 1.5% (1.5 x 100/100 = 1.5 units... 12.05% target) passes; funded from working day 5 = next Monday (day 7)
    pts = [900] + [0] * 4 + [300] + [0] * 30
    ev, req = play(monkeypatch, pts, N.Arm())
    assert ev[0] == (0, -77.)
    assert req == [21]                                                      # first funded trade day 7, first possible request 14 days later
    # 0.9% of 10,000 / 100 points = 0.9 -> floored to 0.8 units (0.04 lots) x 300 = 240; 80% = 192, less 15
    assert ev[1] == (28, 177.)                                              # money 5 working days after Monday day 21


def test_minimum_and_open_date(monkeypatch):
    pts = [900] + [0] * 4 + [100] + [0] * 12 + [50] + [0] * 20              # $80 < $100 until the later +$40
    _, req = play(monkeypatch, pts, N.Arm())
    assert req == [24]                                                      # 18th weekday after day 0: requested the day the minimum is there
    _, grid = play(monkeypatch, pts, N.Arm(open=False))
    assert grid == [35]                                                     # lost date: 14 more days


def test_daily_limit_uses_the_days_balance(monkeypatch):
    # -1.5% five times leaves 9,250 (limit 2% = 185): a 1.9% loss is a breach on 9,250 but not on 10,000
    pts = [-100] * 5 + [-134]
    assert len(play(monkeypatch, pts, N.Arm())[0]) == 2                     # bought again
    assert len(play(monkeypatch, pts, N.Arm(daybal=False))[0]) == 1


def test_news_profit_is_deducted_only_when_funded(monkeypatch):
    pts = [900] + [0] * 4 + [300] + [0] * 15
    assert play(monkeypatch, pts, N.Arm(), zone=(5,))[1] == []
    assert play(monkeypatch, pts, N.Arm(), zone=(0,))[1] == [21]


def test_no_trading_while_processing(monkeypatch):
    pts = [900] + [0] * 4 + [300] + [0] * 10 + [300, 300, 300, 300] + [0] * 20   # request day 21 (Mon); Tue-Thu blocked; Friday counts
    ev, req = play(monkeypatch, pts, N.Arm())
    assert req[0] == 21 and req[1] == 38                                    # processed Thursday 24, next date 14 days later = Thursday 38
