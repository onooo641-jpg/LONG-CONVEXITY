"""The TradingView drawing script (00_JX_START_HERE/TRADINGVIEW_SCRIPT.txt), run here through a small translator, must show the same trade as the backtest's day builder."""
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = (ROOT / "00_JX_START_HERE/TRADINGVIEW_SCRIPT.txt").read_text()


def num(pattern):
    m = re.search(pattern, SRC)
    assert m, pattern
    return [float(x) for x in m.groups()]


def test_same_trade_as_backtest():
    f = ROOT / "data/raw/NQ_v_0_1m_2026-10-29_2026-11-29.parquet"
    old = ROOT / "data/raw/NQ_v_0_1m_2023_2026.parquet"
    if not (f.exists() and old.exists()):
        pytest.skip("no price files here")
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from newdays_20261229 import table
    b = pd.concat([pd.read_parquet(x)[["ts", "open", "high", "low", "close"]] for x in (old, f)]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= "2025-09-01"].reset_index(drop=True)
    _, want = table(b, "2025-11-15", "2027-01-01", float(b.close.iloc[-1]))
    want = want.set_index("day")
    # every number below is read out of the script itself
    lo, hi = num(r"m5 >= (\d+) and m5 < (\d+)")
    days, = num(r"array\.size\(ranges\) == (\d+)")
    start, = num(r"oneMinute and m == (\d+)\n")
    sig, = num(r"if m == (\d+)\n\s+signalClose := close")
    ent, late = num(r"m >= (\d+) and m <= (\d+) and state == 0")
    frac, = num(r"stopSize := ([\d.]+) \* med")
    k, = num(r"inFavour >= (\d+) \* stopSize")
    end, = num(r": m >= (\d+) and barstate.isconfirmed \?")
    assert end == 15 * 60 + 55                                                # the bot closes when the 15:55 bar ends
    end -= 1                                                                 # this comparison table ends one bar earlier, so compare there
    t = b.ts.dt.tz_convert("America/New_York")
    b["m"], b["day"] = t.dt.hour * 60 + t.dt.minute, t.dt.date
    b = b[(b.m >= 570) & (b.m < 960)]
    r = b[(b.m >= lo) & (b.m < hi)].groupby("day").agg(h=("high", "max"), l=("low", "min"))
    rng, got = [], {}
    for day, z in b.groupby("day"):
        med = np.median(rng[-int(days):]) if len(rng) >= days else np.nan
        rng.append(r.h[day] - r.l[day])
        z = z.set_index("m")
        if np.isnan(med) or start not in z.index or sig not in z.index:
            continue
        o, c = z.open[start], z.close[sig]
        w = z[(z.index >= start) & (z.index <= sig)]
        a = z[z.index >= ent]
        if c == o or a.index[0] > late:
            continue
        d, e, s, res = np.sign(c - o), a.open.iloc[0], frac * med, None
        for m, x in a.iterrows():
            against, fav = (e - x.low, x.high - e) if d > 0 else (x.high - e, e - x.low)
            res = -1. if against >= s else k if fav >= k * s else d * (x.close - e) / s if m >= end else None
            if res is not None:
                break
        got[day] = (e, s, d * (a.close.iloc[-1] - e) / s if res is None else res, abs(c - o) / (w.high.max() - w.low.min()))
    j = want.join(pd.DataFrame(got, index=["e", "s", "res", "cl"]).T, how="left")
    assert len(j) > 200 and j.e.notna().all()
    assert np.allclose(j.px, j.e) and np.allclose(j.eff, j.cl)
    assert np.allclose(j.S, j.s) and np.allclose(j.pts / j.S, j.res)
    assert {-1., 8.} <= set(j.res.round(6)) and ((j.res > -1) & (j.res < 8)).sum() > 20      # stops, targets and end-of-day closes all occur
    print(len(j), "days, all the same trade and result")
