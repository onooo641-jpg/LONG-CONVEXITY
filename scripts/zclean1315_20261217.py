"""PREREG ZCLEAN1315: Z on one LucidFlex 50K, clean NQ 2013-01-01..2016-01-01 (same path as fwdswitch_score.replay).

Mechanical fixes: C875._bars() starts at 2015-12-01 (widened to lo-10d); M._filled() keeps only entries in M.LO..M.HI (widened).
Env ZW = comma list of windows lo:hi (default all four).
"""
import os
import sys

import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
from backtest.recycle import Policy
from ict import data as D

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
ALL = D.load("1m")
M.LO, M.HI = "2010-01-01", "2027-01-01"  # mechanical: helper _filled() hard-filters entries to its own LO..HI


def z(lo, hi):
    L.live_phase = P879._orig_live
    M.WIN["JUDGE"] = (lo, hi)
    bars = ALL[(ALL.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=10)) & (ALL.ts < pd.Timestamp(hi, tz="UTC") + pd.Timedelta(days=3))].reset_index(drop=True)
    rth = bars[(bars.ts.dt.tz_convert("America/New_York").dt.hour == 10)].ts.dt.tz_convert("America/New_York").dt.date.nunique()
    v = []
    for late in (False, True):
        dll = P879.set_size(50, "base")
        L.POLICY = Policy.LOCK_FIRST
        t = M.capped(M.window(C850.recost(C875._book(bars, {}, 1300.0, late), "A"), "JUDGE"), dll)
        rows, _, _ = L.plan([t] if len(t) else [], False, True, True)
        _, yr, _ = M.pstats(L.series(rows, "JUDGE"), "JUDGE")
        v.append(P877.fx(yr) - P877.CROSSTRADE)
        print(f"  {lo}..{hi} late={late} trades={len(t)} $/yr={v[-1]:,.0f}", flush=True)
    print(f"Z {lo}..{hi}: days with 10:00 NY bar={rth}  worse of on-time/late $/yr = {min(v):,.0f}", flush=True)


wins = os.environ.get("ZW", "2013-01-01:2016-01-01,2016-01-01:2021-01-01,2021-01-01:2024-01-01,2024-01-01:2026-10-29")
for w in wins.split(","):
    z(*w.split(":"))
sys.exit(0)
