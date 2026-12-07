"""AUDITW C1: every ltf_sweep order (his original and W) must be reproducible, prices included, from the bars that had
CLOSED by its valid_from -- what the live engine sees. Catches look-ahead anywhere in the strategy, not only per detector.
"""
import dataclasses as dc

import pandas as pd
import pytest

from bridge.signals import FRIEND_VARIANTS
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

pytestmark = pytest.mark.skipif(not (D.PROCESSED_DIR / "nq_1m.parquet").exists(), reason="needs the 1-minute data")


def _slice():
    # contains 2024-04-02 10:00 ET, where the pre-audit stop used the still-open 10:00 bar (10 points off)
    b = D.load("1m")
    return b[(b["ts"] >= "2024-03-18") & (b["ts"] < "2024-04-13")].reset_index(drop=True)


def _check(cfg, closed_only=True):
    bars = _slice()
    cfg = dc.replace(cfg, stop_leg_closed_only=closed_only)
    full = generate_orders(bars, cfg)
    assert len(full) > 5
    bad = 0
    for _, o in full.iterrows():
        seen = bars[bars["ts"] + pd.Timedelta(minutes=1) <= o["valid_from"]]
        t = generate_orders(seen, cfg)
        m = t[(t["valid_from"] == o["valid_from"]) & (t["direction"] == o["direction"])]
        if m.empty or any(abs(float(m.iloc[0][c]) - float(o[c])) > 1e-9 for c in ("entry_price", "stop_price", "target_price")):
            bad += 1
    return bad, len(full)


@pytest.mark.parametrize("kw", [{}, FRIEND_VARIANTS["ltf_sweep#868W"]], ids=["original", "W"])
def test_orders_reproducible_from_closed_bars(kw):
    bad, n = _check(dc.replace(LTFSweepConfig(min_session_bars=0), **kw))
    assert bad == 0, f"{bad} of {n} orders differ when only closed bars are visible"
