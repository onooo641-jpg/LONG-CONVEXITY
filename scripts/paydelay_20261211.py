# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""PAYDELAY: cost of requesting Lucid payouts late, Z on one LucidFlex 50K (docs/PREREG_PAYDELAY_20261211.md).

    uv run python -m scripts.paydelay_20261211
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
DELAYS = (0, 1, 3, 7, 14)
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    d, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    if d:
        L.FUNDED = dc.replace(L.FUNDED, payout_delay_days=float(d))
        L.LIVE = dc.replace(L.LIVE, payout_delay_days=float(d))
    st = [t for t in [M.capped(M.window(C850.recost(_B[late], "A"), w), dll)] if len(t)]
    try:
        rows, _, _ = L.plan(st, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0)
    return args, (P877.fx(yr) - CT, cash)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(d, lt, w) for d in DELAYS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(d, w): (min(R[(d, False, w)][0], R[(d, True, w)][0]), max(R[(d, False, w)][1], R[(d, True, w)][1]))
         for d in DELAYS for w in WINS}
    print("PAYDELAY: Z $1,300, ONE LucidFlex 50K, payout requested N days after first eligible; $/yr after FX and "
          "CrossTrade (worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'delay':<9}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}{'HOLDOUT cost':>14}")
    h0 = V[(0, "HOLDOUT")][0]
    for d in DELAYS:
        print(f"  {d:>2} days " + "".join(f"  ${V[(d, w)][0]:>8,.0f} (${V[(d, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(d, w)][1] for w in WINS):>12,.0f}{h0 - V[(d, 'HOLDOUT')][0]:>14,.0f}")
    base_ok = [round(V[(0, w)][0]) for w in WINS] == [1325, 2981, 5794] and round(max(V[(0, w)][1] for w in WINS)) == 2402
    c3, c7 = h0 - V[(3, "HOLDOUT")][0], h0 - V[(7, "HOLDOUT")][0]
    ten = next((d for d in DELAYS[1:] if h0 - V[(d, "HOLDOUT")][0] >= 0.10 * h0), None)
    print(f"\n  delay 0 reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    print(f"  HOLDOUT cost: 3 days ${c3:,.0f}/yr, 7 days ${c7:,.0f}/yr; first delay costing >= 10%: {ten}")
    build_it = base_ok and (c3 >= 300 or c7 >= 500)
    print(f"\nVERDICT PAYDELAY: {'BUILD the payout alert' if build_it else 'alert not needed by the rule'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
