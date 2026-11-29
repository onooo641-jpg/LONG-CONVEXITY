"""The #529 planner's bid levels must equal the backtest's levels (scripts.batch_r1_20261128._fills) on historical HL candles."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "data" / "public" / "uncharted_385_candles.parquet"


def _planner():
    spec = importlib.util.spec_from_file_location("planner", ROOT / "tools" / "wick529" / "planner.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@pytest.mark.skipif(not PUB.exists(), reason="HL candles not on disk")
def test_levels_match_backtest():
    import scripts.batch_r1_20261128 as R1
    import scripts.batch_wk_20261128 as WK

    P = _planner()
    hl = WK.load_hl("uncharted_385_candles", "coin")
    coins = sorted(hl["coin"].unique())[:25]
    sub = hl[hl["coin"].isin(coins)]
    f = R1._fills(sub, "522", (0.0, 0.0), 0.005, 1.0)
    f = f[f["day"] >= pd.Timestamp("2024-06-01", tz="UTC")].head(60)
    assert len(f) > 10
    low = sub.set_index(["coin", "day"])["l"]
    checked = 0
    for _, r in f.iterrows():
        g = sub[sub["coin"] == r["coin"]].sort_values("day")
        g = g[g["day"] < r["day"]]
        bars = [(0, o, h, l, c, v) for o, h, l, c, v in zip(g["o"], g["h"], g["l"], g["c"], g["v"].astype(float))]
        lv = P.levels(bars)
        bt_level = float(low[(r["coin"], r["day"])]) / (1 - r["depth"])
        assert lv is not None
        assert np.isclose(lv["level522"], bt_level, rtol=1e-6), (r["coin"], r["day"], lv["level522"], bt_level)
        checked += 1
    assert checked > 10


def test_order_set_rule():
    P = _planner()
    calm = [(0, 100, 101, 99, 100 + (i % 2) * 0.5, 1e6) for i in range(40)]
    orders = P.plan_for("X", calm)
    assert [o["rule"] for o in orders] == ["522"]  # 4 sigma clipped at 5% -> level522 above level389: one bid only
    wild = [(0, 100, 130, 70, 100 * (1.12 if i % 2 else 0.9), 1e6) for i in range(40)]
    orders = P.plan_for("Y", wild)
    assert sorted(o["rule"] for o in orders) == ["389", "522"]  # 4 sigma > 15% -> both bids


PX = ROOT / "data" / "public" / "batchr5_paradex_1h.parquet"


@pytest.mark.skipif(not PX.exists(), reason="Paradex hourly not on disk")
def test_636_levels_match_backtest():
    import scripts.batch_nf14_20261128 as B14

    P = _planner()
    h = pd.read_parquet(PX)
    h = h.assign(v_usd=h["v_usd"] / h["c"]).sort_values(["coin", "t"])
    h["day"] = pd.to_datetime(h["t"], unit="ms", utc=True).dt.normalize()
    d = h.groupby(["coin", "day"]).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v_usd=("v_usd", "sum")).reset_index()
    d = d[(d["c"] > 0) & (d["l"] > 0)].sort_values(["coin", "day"]).reset_index(drop=True).assign(venue="paradex")
    B14.MK, B14.TK = 0.0, 0.0
    f = B14.wick(d, "vol").head(40)
    assert len(f) > 10
    for _, r in f.iterrows():
        g = d[(d["coin"] == r["coin"]) & (d["day"] < r["day"])]
        bars = [(0, o, hh, lo, c, v / c) for o, hh, lo, c, v in zip(g["o"], g["h"], g["l"], g["c"], g["v_usd"])]
        lv = P.levels(bars)
        prev = float(g["c"].iloc[-1])
        sig = g["c"].pct_change().iloc[-30:].std()
        expect = prev * (1 - min(max(4 * sig, 0.05), 0.30))
        assert np.isclose(lv["level522"], expect, rtol=1e-6)
        assert r["ret"] == r["ret"]


def test_683_rule():
    P = _planner()
    now = 10 * 3_600_000
    hb = [(k * 3_600_000, 1.0, 1.1, 0.9, 1.0, 50_000.0) for k in range(5)]
    o = P.plan_683("NEW", hb, 0, now)
    assert len(o) == 1 and np.isclose(o[0]["limit_px"], 0.92)
    assert P.plan_683("OLD", hb, 0, 73 * 3_600_000) == []  # past 72 h
    thin = [(0, 1.0, 1.1, 0.9, 1.0, 100.0)]
    assert P.plan_683("THIN", thin, 0, now) == []  # < $20K hour volume


def test_cap_orders_keeps_whole_coins_by_volume():
    import tools.wick529.planner as P
    rows = [{"coin": "A", "size_usd": 50, "usdvol_prev": 1e6}, {"coin": "A", "size_usd": 50, "usdvol_prev": 1e6},
            {"coin": "B", "size_usd": 50, "usdvol_prev": 2e6}, {"coin": "C", "size_usd": 5, "usdvol_prev": 9e6},
            {"coin": "D", "size_usd": 50, "usdvol_prev": 5e5}]
    out = P.cap_orders(rows, 2)
    assert [r["coin"] for r in out] == ["B"]  # C dropped (< $10), A's two orders do not fit after B
    assert [r["coin"] for r in P.cap_orders(rows, 3)] == ["B", "A", "A"]
