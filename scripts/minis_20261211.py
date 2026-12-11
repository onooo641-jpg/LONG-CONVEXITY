# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""MINIS: NQ minis + MNQ remainder vs all micros for Z (docs/PREREG_MINIS_20261211.md).

    uv run python -m scripts.minis_20261211
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
CELLS = ("A", "B")
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    c, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    st = [t for t in [M.capped(M.window(C850.recost(_B[late], c), w), dll)] if len(t)]
    try:
        rows, n, _ = L.plan(st, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0, 0.0)
    raw = M.window(C850.recost(_B[late], c), w)
    cost = float((raw["gross_pnl"] - raw["net_pnl"]).sum())
    return args, (P877.fx(yr) - CT, cash, n, cost / max(len(raw), 1))


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    n = _B[False]["contracts"].astype(int)
    print("MINIS: Z $1,300, ONE LucidFlex 50K; A all MNQ ($1.00 rt) vs B NQ minis ($3.50 rt) + MNQ remainder;\n"
          "$/yr after FX and CrossTrade (worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  contracts/trade (on-time book): median {n.median():.0f}, mean {n.mean():.1f}, "
          f"share >= 10: {(n >= 10).mean():.0%}\n")
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): (min(R[(c, False, w)][0], R[(c, True, w)][0]), max(R[(c, False, w)][1], R[(c, True, w)][1]))
         for c in CELLS for w in WINS}
    print(f"  {'cell':<5}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}  cost/trade (on-time)")
    for c in CELLS:
        print(f"  {c:<5}" + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}  "
              + " / ".join(f"${R[(c, False, w)][3]:.2f}" for w in WINS))
    a = {w: V[("A", w)][0] for w in WINS}
    b = {w: V[("B", w)][0] for w in WINS}
    base_ok = [round(a[w]) for w in WINS] == [1325, 2981, 5794] and round(max(V[("A", w)][1] for w in WINS)) == 2402
    print(f"\n  A reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    print("  B - A: " + "  ".join(f"{w} ${b[w] - a[w]:+,.0f} ({(b[w] - a[w]) / abs(a[w]):+.1%})" for w in WINS))
    rec = base_ok and all(b[w] >= a[w] for w in WINS) and b["HOLDOUT"] >= 1.03 * a["HOLDOUT"]
    print(f"\nVERDICT MINIS: {'BUILD (NQ bracket + MNQ remainder bracket)' if rec else 'keep micros'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
