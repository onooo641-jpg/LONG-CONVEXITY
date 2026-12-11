# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""LIVERISK: smaller risk only in Lucid's live account (docs/PREREG_LIVERISK_20261211.md).

    uv run python -m scripts.liverisk_20261211
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
LIVE = (600.0, 900.0, 1100.0, 1300.0)
_B: dict = {}
_LV: dict = {}
_live = P879._orig_live


def build(args):
    risk, late = args
    return args, C875._book(C875._bars(), {}, risk, late)


def _livep(t, start):
    return _live(_LV["t"], start)


def job(args):
    lr, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    t = M.capped(M.window(C850.recost(_B[(1300.0, late)], "A"), w), dll)
    _LV["t"] = M.capped(M.window(C850.recost(_B[(lr, late)], "A"), w), dll)
    L.live_phase = _livep
    try:
        rows, n, _ = L.plan([t] if len(t) else [], False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0)
    return args, (P877.fx(yr) - CT, cash, n)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    keys = [(r, lt) for r in LIVE for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, keys, chunksize=1))
    jobs = [(lr, lt, w) for lr in LIVE for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(lr, w): (min(R[(lr, False, w)][0], R[(lr, True, w)][0]), max(R[(lr, False, w)][1], R[(lr, True, w)][1]))
         for lr in LIVE for w in WINS}
    print("LIVERISK: Z $1,300 in evaluation and funded, ONE LucidFlex 50K, live-account risk L; $/yr after FX and "
          "CrossTrade (worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'L':>6}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}  live moves (on-time)")
    for lr in LIVE:
        print(f"  {lr:>6,.0f}" + "".join(f"  ${V[(lr, w)][0]:>8,.0f} (${V[(lr, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(lr, w)][1] for w in WINS):>12,.0f}  " + " / ".join(str(R[(lr, False, w)][2]) for w in WINS))
    base = {w: V[(1300.0, w)][0] for w in WINS}
    base_ok = [round(base[w]) for w in WINS] == [1325, 2981, 5794] and round(max(V[(1300.0, w)][1] for w in WINS)) == 2402
    print(f"\n  L = $1,300 reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    pick = max(LIVE, key=lambda lr: V[(lr, "VALIDATE")][0])
    pv = {w: V[(pick, w)][0] for w in WINS}
    print(f"  best VALIDATE: L ${pick:,.0f}: " + " / ".join(f"${pv[w]:,.0f}" for w in WINS))
    adopt = base_ok and pick != 1300.0 and pv["SEARCH"] >= base["SEARCH"] and pv["HOLDOUT"] >= base["HOLDOUT"]
    print(f"\nVERDICT LIVERISK: {'ADOPT live risk $%s' % f'{pick:,.0f}' if adopt else 'keep $1,300 in the live account'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
