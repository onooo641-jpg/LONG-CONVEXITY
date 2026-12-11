# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""PROLUCID: Z on one LucidPro 50K vs one LucidFlex 50K (docs/PREREG_PROLUCID_20261211.md).

    uv run python -m scripts.prolucid_20261211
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
RISK = 1300
PRO = dict(combine_consistency=None, funded_ladder=None, funded_scaling=False, winning_days_required=0, winning_day_min=0.0,
           consistency_target=0.40, consistency_days=1, payout_goal=(500.0, 500.0), payout_buffer=2100.0, payout_cap=2500.0,
           early_payouts=(1, 2000.0, 0.90), payout_min=500.0)
CELLS = {"FLEX $80.50": None, "PRO $126": 126.0, "PRO $180": 180.0}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, float(RISK), late)


def job(args):
    cell, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    price = CELLS[cell]
    if price is not None:
        L.RULES = dc.replace(L.RULES, **PRO, one_time_price=price, reset=price)
        L.FUNDED = dc.replace(L.FUNDED, **PRO)
    st = [t for t in [M.capped(M.window(C850.recost(_B[late], "A"), w), dll)] if len(t)]
    try:
        rows, _, _ = L.plan(st, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, {})
    ev = rows.groupby("event")["delta"].agg(["count", "sum"])
    return args, (P877.fx(yr) - CT, cash, {e: (int(r["count"]), float(r["sum"])) for e, r in ev.iterrows()})


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): (min(R[(c, False, w)][0], R[(c, True, w)][0]), max(R[(c, False, w)][1], R[(c, True, w)][1]))
         for c in CELLS for w in WINS}
    print("PROLUCID: Z $1,300, ONE Lucid 50K account, $/yr after FX and CrossTrade (worse of on-time / 1 min late), "
          "(cash = worst need)\n")
    print(f"  {'cell':<13}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}")
    for c in CELLS:
        print(f"  {c:<13}" + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}")
    print("\n  events, on-time entries, HOLDOUT (count, $ sum):")
    for c in CELLS:
        ev = R[(c, False, "HOLDOUT")][2]
        print(f"    {c:<13}" + ", ".join(f"{e} {n} (${s:,.0f})" for e, (n, s) in sorted(ev.items())))
    f, p, p2 = ({w: V[(c, w)][0] for w in WINS} for c in CELLS)
    fc, pc = (max(V[(c, w)][1] for w in WINS) for c in ("FLEX $80.50", "PRO $126"))
    base_ok = [round(f[w]) for w in WINS] == [1325, 2981, 5794] and round(fc) == 2402
    checks = {"1 HOLDOUT >= 1.15 x Flex": p["HOLDOUT"] >= 1.15 * f["HOLDOUT"],
              "2 VALIDATE >= Flex, SEARCH >= 0.90 x Flex": p["VALIDATE"] >= f["VALIDATE"] and p["SEARCH"] >= 0.9 * f["SEARCH"],
              "3 cash <= Flex + $500": pc <= fc + 500,
              "4 Pro@$180 HOLDOUT >= Flex": p2["HOLDOUT"] >= f["HOLDOUT"]}
    print(f"\n  Flex baseline reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    for k, v in checks.items():
        print(f"  {k}: {'yes' if v else 'NO'}")
    print(f"\nVERDICT PROLUCID: {'PASS (switch to Pro)' if base_ok and all(checks.values()) else 'FAIL (keep Flex)'}"
          f"  HOLDOUT Pro/Flex {p['HOLDOUT'] / f['HOLDOUT'] - 1:+.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
