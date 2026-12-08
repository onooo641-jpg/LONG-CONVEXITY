"""#880: cancel a resting entry once price trades at the target before the entry fills."""
import pandas as pd
import pytest

from backtest.engine import BacktestConfig, simulate
from tests.test_fillbar import _bars, _order


def test_default_off_keeps_old_result():
    # bar 1 runs to 106 (target 105) without touching the 100 limit; bar 2 then fills.
    bars = _bars([(103, 103.5, 102.5, 103), (103, 106, 102, 105), (104, 104, 99.5, 101), (101, 106, 100.5, 105.5)])
    old = simulate(_order(bars), bars, BacktestConfig())
    assert bool(old["filled"].iloc[0])


def test_prior_bar_target_cancels():
    bars = _bars([(103, 103.5, 102.5, 103), (103, 106, 102, 105), (104, 104, 99.5, 101), (101, 106, 100.5, 105.5)])
    r = simulate(_order(bars), bars, BacktestConfig(cancel_if_target_first="prior_bars"))
    assert not bool(r["filled"].iloc[0]) and r["exit_reason"].iloc[0] == "target_first"


def test_fill_bar_target_cancels_only_when_uncertain():
    # same-bar case of tests/test_fillbar: opens above the limit, spikes to 106, dips to 99.5
    bars = _bars([(103, 103.5, 102.5, 103), (102, 106, 99.5, 101), (101, 102, 100.5, 101.5), (101.5, 101.75, 101, 101.25)])
    prior = simulate(_order(bars), bars, BacktestConfig(cancel_if_target_first="prior_bars"))
    both = simulate(_order(bars), bars, BacktestConfig(cancel_if_target_first="prior_and_fill_bar"))
    assert bool(prior["filled"].iloc[0])
    assert not bool(both["filled"].iloc[0])
    # filled at the open (certain): the fill bar's high came after the fill, so nothing is cancelled
    bars2 = _bars([(103, 103.5, 102.5, 103), (99.75, 106, 99.5, 101), (101, 102, 100.5, 101.5), (101.5, 101.75, 101, 101.25)])
    r = simulate(_order(bars2), bars2, BacktestConfig(cancel_if_target_first="prior_and_fill_bar", skip_marketable_entries=False))
    assert bool(r["filled"].iloc[0])


def test_bad_value_rejected():
    with pytest.raises(ValueError):
        BacktestConfig(cancel_if_target_first="sometimes")


def test_no_target_touch_unchanged():
    bars = _bars([(103, 103.5, 102.5, 103), (102, 102.5, 99.5, 101), (101, 106, 100.5, 105.5), (105, 105.5, 104, 105)])
    a = simulate(_order(bars), bars, BacktestConfig())
    b = simulate(_order(bars), bars, BacktestConfig(cancel_if_target_first="prior_and_fill_bar"))
    pd.testing.assert_frame_equal(a, b)
