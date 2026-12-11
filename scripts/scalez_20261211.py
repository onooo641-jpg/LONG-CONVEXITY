# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""SCALEZ: Z $1,300 on 1-5 LucidFlex 50K accounts (docs/PREREG_SCALEZ_20261211.md).

    uv run python -m scripts.scalez_20261211
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
NS = (1, 2, 3, 4, 5)
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def job(args):
    n, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    t = M.capped(M.window(C850.recost(_B[late], "A"), w), dll)
    if not len(t):
        return args, (0.0, 0.0)
    try:
        rows, _, _ = L.plan([t] * n, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0)
    return args, (P877.fx(yr) - CT, cash)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(n, lt, w) for n in NS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(n, w): min(R[(n, False, w)][0], R[(n, True, w)][0]) for n in NS for w in WINS}
    C = {n: max(R[(n, lt, w)][1] for lt in (False, True) for w in WINS) for n in NS}
    print("SCALEZ: Z $1,300 on n LucidFlex 50K accounts (copies), $/yr after FX and one CrossTrade, worse of on-time / "
          "1 min late; cash = worst need 2016-26\n")
    print(f"  {'n':>2}" + "".join(f"{w:>11}" for w in WINS) + f"{'worst cash':>12}{'HOLDOUT/cash':>14}{'+ per acct':>12}")
    prev = 0.0
    for n in NS:
        h = V[(n, "HOLDOUT")]
        print(f"  {n:>2}" + "".join(f"{V[(n, w)]:>11,.0f}" for w in WINS) + f"{C[n]:>12,.0f}"
              f"{h / C[n] if C[n] else 0:>13.1f}x{h - prev:>+12,.0f}")
        prev = h
    ok = [round(V[(1, w)]) for w in WINS] == [1325, 2981, 5794] and round(C[1]) == 2402
    print(f"\n  n=1 reproduces ZLEVERS R1300: {'YES' if ok else 'NO (run void)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
