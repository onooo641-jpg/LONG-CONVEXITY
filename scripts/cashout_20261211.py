# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""CASHOUT: at Lucid's 5th payout, move live or cash out (docs/PREREG_CASHOUT_20261211.md).

    uv run python -m scripts.cashout_20261211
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
CASH = 900.0
CELLS = {"LIVE": (True, 14), "CASH14": (False, 14), "CASH0": (False, 0)}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    c, late, w = args
    live, cd = CELLS[c]
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    L.COOLDOWN = pd.Timedelta(days=cd)
    st = [t for t in [M.capped(M.window(C850.recost(_B[late], "A"), w), dll)] if len(t)]
    try:
        rows, n, _ = L.plan(st, False, True, live)
        if not live:
            ev = rows[rows["event"] == "xfa_complete"][["ts"]].assign(event="cashout", delta=CASH)
            rows = pd.concat([rows, ev], ignore_index=True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0)
    return args, (P877.fx(yr) - CT, cash, n)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): (min(R[(c, False, w)][0], R[(c, True, w)][0]), max(R[(c, False, w)][1], R[(c, True, w)][1]))
         for c in CELLS for w in WINS}
    print("CASHOUT: Z $1,300, ONE LucidFlex 50K, at the 5th payout: live vs cash-out $900 net; $/yr after FX and "
          "CrossTrade (worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'cell':<8}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}  events (on-time)")
    for c in CELLS:
        print(f"  {c:<8}" + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}  " + " / ".join(str(R[(c, False, w)][2]) for w in WINS))
    lv = {w: V[("LIVE", w)][0] for w in WINS}
    c14 = {w: V[("CASH14", w)][0] for w in WINS}
    base_ok = [round(lv[w]) for w in WINS] == [1325, 2981, 5794] and round(max(V[("LIVE", w)][1] for w in WINS)) == 2402
    print(f"\n  LIVE reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    rec = base_ok and c14["HOLDOUT"] >= lv["HOLDOUT"] and (c14["SEARCH"] >= lv["SEARCH"] or c14["VALIDATE"] >= lv["VALIDATE"])
    print(f"\nVERDICT CASHOUT: {'CASH OUT at the 5th payout' if rec else 'go live (as modelled)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
