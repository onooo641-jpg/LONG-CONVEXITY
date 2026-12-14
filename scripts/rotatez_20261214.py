# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ROTATEZ: Z $1,300 rotated across 5 LucidFlex 50K accounts vs 5 copies vs 1 account
(docs/PREREG_ROTATEZ_20261214.md).

    uv run python -m scripts.rotatez_20261214 | tee docs/jx_runs/rotatez_20261214.txt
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
K = 5
VARIANTS = ("1 account", "5 copies", "5 rotated")
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def rotate(t, k=K):
    """Fill j (entry order) goes to account j mod k: known from the count of earlier fills when the order is sent."""
    t = t.sort_values("entry_ts", kind="stable").reset_index(drop=True)
    return [t.iloc[i::k].reset_index(drop=True) for i in range(k)]


def gaps(streams, w):
    lo, hi = (pd.Timestamp(x, tz="UTC") for x in M.WIN[w])
    out = []
    for s in streams:
        ts = [lo] + sorted(pd.to_datetime(s["entry_ts"])) + [hi]
        out.append(max((b - a).days for a, b in zip(ts, ts[1:])))
    return out


def job(args):
    v, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    t = M.capped(M.window(C850.recost(_B[late], "A"), w), dll)
    if not len(t):
        return args, (0.0, 0.0, 0, [])
    streams = {"1 account": [t], "5 copies": [t] * K, "5 rotated": rotate(t)}[v]
    try:
        rows, _, _ = L.plan(streams, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0, [])
    pays = int((rows["event"] == "payout").sum())
    return args, (P877.fx(yr) - CT, cash, pays, gaps(streams, w) if v == "5 rotated" else [])


def years(w):
    lo, hi = (pd.Timestamp(x) for x in M.WIN[w])
    return (hi - lo).days / 365.25


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(v, w): min(R[(v, False, w)][0], R[(v, True, w)][0]) for v in VARIANTS for w in WINS}
    C = {v: max(R[(v, lt, w)][1] for lt in (False, True) for w in WINS) for v in VARIANTS}
    P = {v: min(R[(v, False, "HOLDOUT")][2], R[(v, True, "HOLDOUT")][2]) / years("HOLDOUT") for v in VARIANTS}
    print("ROTATEZ: Z $1,300 on LucidFlex 50K, $/yr after FX and one CrossTrade, worse of on-time / 1 min late; "
          "cash = worst need 2016-26\n")
    print(f"  {'variant':<11}" + "".join(f"{w:>11}" for w in WINS)
          + f"{'worst cash':>12}{'HOLDOUT/cash':>14}{'payouts/yr':>12}")
    for v in VARIANTS:
        h = V[(v, "HOLDOUT")]
        print(f"  {v:<11}" + "".join(f"{V[(v, w)]:>11,.0f}" for w in WINS) + f"{C[v]:>12,.0f}"
              f"{h / C[v] if C[v] else 0:>13.1f}x{P[v]:>12.1f}")
    print("\n  Rotated, longest gap between an account's trades (days; per account 1-5), on-time | late:")
    n18 = n30 = 0
    for w in WINS:
        g0, g1 = R[("5 rotated", False, w)][3], R[("5 rotated", True, w)][3]
        n18 += sum(x > 18 for x in g0 + g1)
        n30 += sum(x > 30 for x in g0 + g1)
        print(f"    {w:<9} {g0} | {g1}")
    print(f"  account-windows with a gap > 18 days (hand trade needed): {n18}; > 30 days (deleted if ignored): {n30}")

    ok1 = [round(V[("1 account", w)]) for w in WINS] == [1325, 2981, 5794] and round(C["1 account"]) == 2402
    ok5 = [round(V[("5 copies", w)]) for w in WINS] == [8979, 17257, 31321] and round(C["5 copies"]) == 12012
    print(f"\n  1 account and 5 copies reproduce SCALEZ: {'YES' if ok1 and ok5 else 'NO (run void)'}")

    rh, ch = V[("5 rotated", "HOLDOUT")], V[("5 copies", "HOLDOUT")]
    if rh >= ch:
        verdict = "ROTATE: rotation earns at least as much as 5 copies in HOLDOUT"
    else:
        n = int(C["5 rotated"] // 2402)
        scalez = {1: (1325, 2981, 5794), 2: (3239, 6550, 12176), 3: (5152, 10119, 18557),
                  4: (7065, 13688, 24939), 5: (8979, 17257, 31321)}
        ref = scalez.get(n)
        if ref is None:
            verdict = f"COPIES: rotation below 5 copies; rotated cash {C['5 rotated']:,.0f} buys < 1 copy account"
        else:
            r = [V[("5 rotated", w)] for w in WINS]
            better = r[2] > ref[2] and (r[0] > ref[0] or r[1] > ref[1])
            verdict = (f"{'ROTATE (better per dollar)' if better else 'COPIES'}: rotation below 5 copies in HOLDOUT; "
                       f"at equal cash ({n} copies, SCALEZ {ref[0]:,} / {ref[1]:,} / {ref[2]:,}) rotation "
                       f"{'beats' if better else 'does not beat'} it")
    print(f"\nVERDICT ROTATEZ: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
