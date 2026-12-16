# ruff: noqa: I001  (zideas imports P879 first)
"""TSNOACT Addendum A: reconcile the friend's 3.5% chart (docs/PREREG_TSNOACT_20261215.md).

    uv run python -m scripts.tsnoact_recon_20261216 | tee docs/jx_runs/tsnoact_recon_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import pandas as pd

import scripts.zideas_20261215 as ZI
import scripts.compare_892_20261208 as C892
from backtest.recycle import Policy, recycle

C875 = ZI.C875
STD = C892.TS_RULES
PATHS = {"Standard": STD, "NoAct": dc.replace(STD, monthly=95.0, reset=95.0, activation=0.0)}
PCT = (1.0, 2.0, 2.5, 3.0, 3.5, 4.0)
LO, HI = pd.Timestamp("2016-01-01", tz="UTC"), pd.Timestamp("2026-10-30", tz="UTC")
API = 14.50 * round((HI - LO).days / 365.25 * 12)
CELLS = {"1 ours (late, open P&L)": (True, True), "2 on time, open P&L": (False, True),
         "3 late, closed P&L": (True, False), "4 on time, closed P&L": (False, False)}
_B: dict = {}


def build(k):
    pct, late = k
    t = C875._book(C875._bars(), {}, 500.0 * pct, late)
    return k, t[(t["entry_ts"] >= LO) & (t["entry_ts"] < HI)].sort_values("exit_ts").reset_index(drop=True)


def run(k):
    cell, path, pct = k
    late, rt = CELLS[cell]
    rules = PATHS[path] if rt else dc.replace(PATHS[path], realtime_mll=False, realtime_eval=False)
    t = _B[(pct, late)]
    r = recycle(t, rules, policy=Policy.LOCK_FIRST)
    return k, dict(net3=3 * (r["net"] - API), wr=(t["net_pnl"] > 0).mean(), passes=r["funded_earned"],
                   busts=r["combine_busts"], fbusts=r["funded_busts"], payouts=r["payouts"])


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, [(p, lt) for p in PCT for lt in (True, False)]))
    with mp.get_context("fork").Pool(4) as pool:   # fork again so workers see the books
        R = dict(pool.map(run, [(c, p, x) for c in CELLS for p in PATHS for x in PCT]))
    print("TSNOACT Addendum A: Z at Topstep 50K, 2016-01..2026-10, net for 3 accounts (3 x one account), API included\n")
    print(f"{'cell':<26}{'path':>9}" + "".join(f"{f'{x}%':>10}" for x in PCT))
    for c in CELLS:
        for p in PATHS:
            print(f"{c:<26}{p:>9}" + "".join(f"{R[(c, p, x)]['net3']:>+10,.0f}" for x in PCT))
    print("\nwin rate of the book (late / on time): " + ", ".join(
        f"{x}% {R[('1 ours (late, open P&L)', 'Standard', x)]['wr']:.1%}/{R[('2 on time, open P&L', 'Standard', x)]['wr']:.1%}"
        for x in PCT))
    print("\npasses / combine busts / funded busts / payouts, Standard:")
    for c in CELLS:
        print(f"  {c:<26}" + "  ".join(f"{x}%: {R[(c, 'Standard', x)]['passes']}/{R[(c, 'Standard', x)]['busts']}/"
                                       f"{R[(c, 'Standard', x)]['fbusts']}/{R[(c, 'Standard', x)]['payouts']}" for x in PCT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
