# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""DAILYZ Stage 1: Z on one LucidDaily 50K vs one LucidFlex 50K, news rule not modelled (docs/PREREG_DAILYZ_20261211.md).

    uv run python -m scripts.dailyz_20261211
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
PAY = dict(funded_ladder=None, funded_scaling=False, winning_days_required=0, winning_day_min=0.0, payout_buffer=2100.0,
           payout_cap=float("inf"), payout_min=500.0, max_payouts_per_xfa=None, consistency_target=None)
# cell: (price, DLL, intraday funded)
CELLS = {"FLEX $80.50": (None, 1200.0, False), "DAILY-ID $85.40": (85.40, 1200.0, True),
         "DAILY-ID $128": (128.0, 1200.0, True), "DAILY-EOD $165.20": (165.20, None, False),
         "DAILY-EOD $248": (248.0, None, False)}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    cell, late, w = args
    P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    price, dll, intraday = CELLS[cell]
    if price is not None:
        L.RULES = dc.replace(L.RULES, one_time_price=price, reset=price, combine_consistency=0.40, realtime_mll=intraday,
                             realtime_eval=False)
        L.FUNDED = dc.replace(L.FUNDED, **PAY, realtime_mll=intraday, intraday_trail_funded=intraday)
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
    print("DAILYZ Stage 1: Z $1,300, ONE Lucid 50K, LucidDaily vs LucidFlex; news rule NOT modelled (upper bound);\n"
          "$/yr after FX and CrossTrade (worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'cell':<18}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}")
    for c in CELLS:
        print(f"  {c:<18}" + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}")
    print("\n  events, on-time entries, HOLDOUT (count, $ sum):")
    for c in CELLS:
        ev = R[(c, False, "HOLDOUT")][2]
        print(f"    {c:<18}" + ", ".join(f"{e} {n} (${s:,.0f})" for e, (n, s) in sorted(ev.items())))
    f = {w: V[("FLEX $80.50", w)][0] for w in WINS}
    base_ok = [round(f[w]) for w in WINS] == [1325, 2981, 5794] and round(max(V[("FLEX $80.50", w)][1] for w in WINS)) == 2402
    print(f"\n  FLEX reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    killed = []
    for c in ("DAILY-ID $85.40", "DAILY-EOD $165.20"):
        d = {w: V[(c, w)][0] for w in WINS}
        k = d["HOLDOUT"] < 1.10 * f["HOLDOUT"] or (d["SEARCH"] < f["SEARCH"] and d["VALIDATE"] < f["VALIDATE"])
        killed.append(k)
        print(f"  {c}: HOLDOUT {d['HOLDOUT'] / f['HOLDOUT'] - 1:+.0%} vs Flex; SEARCH {d['SEARCH'] - f['SEARCH']:+,.0f}, "
              f"VALIDATE {d['VALIDATE'] - f['VALIDATE']:+,.0f} -> {'kill' if k else 'survives'}")
    v = "void" if not base_ok else ("KILL (keep Flex)" if all(killed) else "NOT KILLED: go to Stage 2 (news rule) before any pass")
    print(f"\nVERDICT DAILYZ Stage 1: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
