# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""EVALBUY: evaluations Z buys per year on one LucidFlex 50K, and the saving from cheaper ones (docs/PREREG_EVALBUY_20261211.md).

    uv run python -m scripts.evalbuy_20261211
"""
from __future__ import annotations

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
import pandas as pd

from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
PRICE = 80.50


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    book = C875._book(C875._bars(), {}, 1300.0, False)
    print("EVALBUY: Z, one LucidFlex 50K, risk $1,300, lock-first (ZLEVERS R1300, on-time)\n")
    for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
        dll = P879.set_size(50, "base")
        L.POLICY = Policy.LOCK_FIRST
        rows, _, _ = L.plan([M.capped(M.window(C850.recost(book, "A"), w), dll)], False, True, True)
        lo, hi = (pd.Timestamp(x) for x in M.WIN[w])
        yrs = (hi - lo).days / 365.25
        g = rows.groupby("event")["delta"].agg(["count", "sum"])
        n = sum(int(g.loc[e, "count"]) for e in ("combine_bust", "passed") if e in g.index)
        fee = -sum(float(g.loc[e, "sum"]) for e in ("combine_bust", "passed") if e in g.index)
        pay = float(g.loc["payout", "sum"]) if "payout" in g.index else 0.0
        print(f"  {w:<9}{lo.date()}..{hi.date()} ({yrs:.2f} yr): evals {n} ({n / yrs:.1f}/yr), fees ${fee / yrs:,.0f}/yr, "
              f"payouts ${pay / yrs:,.0f}/yr, funded busts {int(g.loc['funded_bust', 'count']) if 'funded_bust' in g.index else 0}")
        for p, lab in ((57.50, "50% off list"), (34.50, "70% off list")):
            print(f"      at ${p:.2f} ({lab}): saving ${n / yrs * (PRICE - p):,.0f}/yr")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
