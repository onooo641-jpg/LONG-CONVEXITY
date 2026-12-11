# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ROOMSIZE: size evaluation trades by the room left (docs/PREREG_ROOMSIZE_20261211.md).

    uv run python -m scripts.roomsize_20261211
"""
from __future__ import annotations

import functools
import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy, recycle

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
RISK = 1300.0
VARIANTS = ("Base", "T50", "T150", "T300", "H")
_B: dict = {}


def _need(a, r):
    return max(r.profit_target, a.best_day / r.combine_consistency if r.combine_consistency else 0.0) - a.balance


def _floor(a, r):
    return a.floor(r.loss_limit, None if r.static_dd else (r.loss_limit if r.combine_mll_locks else None),
                   r.lock_level, r.static_dd)


def size_fn(variant, funded, a, r):
    if funded or variant == "Base":
        return 1.0
    if variant == "H":
        return min(1.0, max(a.balance - _floor(a, r), 0.0) / 2.0 / RISK)
    b = float(variant[1:])
    return min(1.0, max(_need(a, r) + b, 0.0) / RISK)


def build(late):
    return late, C875._book(C875._bars(), {}, RISK, late)


def job(args):
    v, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    fn = functools.partial(size_fn, v)
    L.recycle = lambda t, rules, policy=Policy.LOCK_FIRST: recycle(
        t, rules, policy=policy, size_fn=fn if rules is L.RULES else None)
    t = M.capped(M.window(C850.recost(_B[late], "A"), w), dll)
    rows, n, _ = L.plan([t] if len(t) else [], False, True, True)
    _, yr, cash = M.pstats(L.series(rows, w), w)
    ev = int(rows["event"].isin(["combine_bust", "passed"]).sum())
    return args, (P877.fx(yr) - CT, cash, ev)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(v, w): (min(R[(v, False, w)][0], R[(v, True, w)][0]), max(R[(v, False, w)][1], R[(v, True, w)][1]))
         for v in VARIANTS for w in WINS}
    import pandas as pd
    yrs = {w: (pd.Timestamp(M.WIN[w][1]) - pd.Timestamp(M.WIN[w][0])).days / 365.25 for w in WINS}
    print("ROOMSIZE: Z on ONE LucidFlex 50K, evaluation trades sized by the room left (funded/live $1,300); $/yr after FX\n"
          "and CrossTrade (worse of on-time / 1 min late), (cash = worst need), evaluations ended per yr (on-time)\n")
    print(f"  {'variant':>8}" + "".join(f"{w:>30}" for w in WINS) + f"{'worst cash':>12}")
    for v in VARIANTS:
        cells = ""
        for w in WINS:
            ev = R[(v, False, w)][2]
            per = f"{ev / yrs[w]:4.1f}/yr"
            cells += f"  ${V[(v, w)][0]:>8,.0f} (${V[(v, w)][1]:>6,.0f}) {per}"
        print(f"  {v:>8}{cells}{max(V[(v, w)][1] for w in WINS):>12,.0f}")
    base = {w: V[("Base", w)][0] for w in WINS}
    bcash = max(V[("Base", w)][1] for w in WINS)
    base_ok = [round(base[w]) for w in WINS] == [1325, 2981, 5794] and round(bcash) == 2402
    print(f"\n  Base reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    cand = [v for v in VARIANTS if v != "Base"]
    pick = max(cand, key=lambda v: (V[(v, "VALIDATE")][0], -cand.index(v)))
    pv = {w: V[(pick, w)][0] for w in WINS}
    pcash = max(V[(pick, w)][1] for w in WINS)
    print(f"  best VALIDATE: {pick}: " + " / ".join(f"${pv[w]:,.0f}" for w in WINS) + f", cash ${pcash:,.0f}")
    adopt = (base_ok and pv["VALIDATE"] >= base["VALIDATE"] + 100 and pv["SEARCH"] >= base["SEARCH"]
             and pv["HOLDOUT"] >= base["HOLDOUT"] and pcash <= bcash + 500)
    print(f"\nVERDICT ROOMSIZE: {'ADOPT ' + pick if adopt else 'keep full-size evaluation trades'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
