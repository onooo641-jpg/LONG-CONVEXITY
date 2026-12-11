# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""PAYSIZE: Lucid payout request size, Z on one LucidFlex 50K (docs/PREREG_PAYSIZE_20261211.md).

    uv run python -m scripts.paysize_20261211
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
CELLS = {"MAX": (0.5, 2000.0), "HALF": (0.25, 1000.0), "MIN": (0.5, 500.0), "CAP1000": (0.5, 1000.0)}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    d, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    share, cap = CELLS[d]
    L.FUNDED = dc.replace(L.FUNDED, payout_share=share, payout_cap=cap)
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
    jobs = [(d, lt, w) for d in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(d, w): (min(R[(d, False, w)][0], R[(d, True, w)][0]), max(R[(d, False, w)][1], R[(d, True, w)][1]))
         for d in CELLS for w in WINS}
    print("PAYSIZE: Z $1,300, ONE LucidFlex 50K, payout request size; $/yr after FX and CrossTrade "
          "(worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'cell':<9}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}")
    for d in CELLS:
        print(f"  {d:<9}" + "".join(f"  ${V[(d, w)][0]:>8,.0f} (${V[(d, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(d, w)][1] for w in WINS):>12,.0f}")
    m = {w: V[("MAX", w)][0] for w in WINS}
    base_ok = [round(m[w]) for w in WINS] == [1325, 2981, 5794] and round(max(V[("MAX", w)][1] for w in WINS)) == 2402
    print(f"\n  MAX reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    win = [d for d in CELLS if d != "MAX" and V[(d, "HOLDOUT")][0] >= 1.15 * m["HOLDOUT"]
           and V[(d, "VALIDATE")][0] >= m["VALIDATE"] and V[(d, "SEARCH")][0] >= 0.9 * m["SEARCH"]]
    print(f"\nVERDICT PAYSIZE: {('CHANGE to ' + win[0]) if base_ok and win else 'keep requesting the maximum'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
