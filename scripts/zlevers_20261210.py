# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ZLEVERS: Z at Lucid, one account: risk, account size, payout timing (docs/PREREG_ZLEVERS_20261210.md).

    uv run python -m scripts.zlevers_20261210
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
CELLS = {"R900": (50, 900, "lock"), "R1100": (50, 1100, "lock"), "R1300": (50, 1300, "lock"),
         "R1500": (50, 1500, "lock"), "R1700": (50, 1700, "lock"), "R2000": (50, 2000, "lock"),
         "S100a": (100, 1300, "lock"), "S100b": (100, 1950, "lock"), "S150a": (150, 1300, "lock"),
         "S150b": (150, 2925, "lock"), "IMM": (50, 1300, "immediate")}
_B: dict = {}


def build(args):
    risk, late = args
    return args, C875._book(C875._bars(), {}, float(risk), late)


def job(args):
    cell, late, w = args
    size, risk, pol = CELLS[cell]
    dll = P879.set_size(size, "base")
    L.POLICY = Policy.IMMEDIATE if pol == "immediate" else Policy.LOCK_FIRST
    st = [t for t in [M.capped(M.window(C850.recost(_B[(risk, late)], "A"), w), dll)] if len(t)]
    try:
        rows, _, _ = L.plan(st, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0)
    return args, (P877.fx(yr) - CT, cash)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    specs = sorted({(r, lt) for _, r, _ in CELLS.values() for lt in (False, True)})
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, specs, chunksize=1))
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): (min(R[(c, False, w)][0], R[(c, True, w)][0]), max(R[(c, False, w)][1], R[(c, True, w)][1]))
         for c in CELLS for w in WINS}
    print("ZLEVERS: Z, ONE Lucid account, $/yr after FX and CrossTrade (worse of on-time / 1 min late), cash = worst need\n")
    print(f"  {'cell':<7}{'size':>5}{'risk':>7}  " + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}")
    for c, (size, risk, pol) in CELLS.items():
        print(f"  {c:<7}{size:>4}K{risk:>7,}  " + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})"
                                                     for w in WINS) + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}")
    base = {w: V[("R1300", w)] for w in WINS}
    cash_cap = max(4000.0, 1.25 * max(b[1] for b in base.values()))
    print(f"\nDecision (prereg): beats R1300 in all three windows, HOLDOUT >= 1.10x, worst cash <= ${cash_cap:,.0f}")
    ok = []
    for c in CELLS:
        if c == "R1300":
            continue
        a = all(V[(c, w)][0] >= base[w][0] for w in WINS)
        b = V[(c, "HOLDOUT")][0] >= 1.10 * base["HOLDOUT"][0]
        d = max(V[(c, w)][1] for w in WINS) <= cash_cap
        print(f"  {c:<7} all windows {'yes' if a else 'no '} | HOLDOUT +10% {'yes' if b else 'no '} | cash {'yes' if d else 'no '}")
        if a and b and d:
            ok.append(c)
    if ok:
        best = max(ok, key=lambda c: V[(c, "VALIDATE")][0])
        print(f"  DECISION: ADOPT {best} (qualifying: {', '.join(ok)})")
    else:
        print("  DECISION: keep R1300 (50K, $1,300, lock first)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
