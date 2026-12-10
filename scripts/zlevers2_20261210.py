# ruff: noqa: I001
"""ZLEVERS2: one Lucid account, checkout toggles (docs/PREREG_ZLEVERS2_20261210.md).

    uv run python -m scripts.zlevers2_20261210
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import scripts.zlevers_20261210 as Z
from backtest.recycle import Policy

L, M, C850, P877, P879 = Z.L, Z.M, Z.C850, Z.P877, Z.P879
WINS, CT = Z.WINS, Z.CT
CELLS = {"C40": (0.40, 1200.0, 1300, 80.5, 80.0), "C50@80.5": (0.50, 1200.0, 1300, 80.5, 80.0),
         "C50@100": (0.50, 1200.0, 1300, 100.0, 100.0), "CNONE": (None, 1200.0, 1300, 80.5, 80.0)}
for r in (1100, 1300, 1500):
    for p in (80.5, 100.0, 126.0):
        CELLS[f"D{r}@{p:g}"] = (0.40, None, r, p, 80.0 if p == 80.5 else p)
_B = Z._B


def job(args):
    cell, late, w = args
    cons, dll, risk, price, reset = CELLS[cell]
    P879.set_size(50, "base")
    L.RULES = dc.replace(L.RULES, combine_consistency=cons, one_time_price=price, reset=reset)
    L.POLICY = Policy.LOCK_FIRST
    st = [t for t in [M.capped(M.window(C850.recost(_B[(risk, late)], "A"), w), dll)] if len(t)]
    try:
        rows, _, _ = L.plan(st, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0)
    return args, (P877.fx(yr) - CT, cash)


def main() -> int:
    assert M.capped is Z.PC.capped_mae, "DLL on open loss must be active"
    specs = sorted({(c[2], lt) for c in CELLS.values() for lt in (False, True)})
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(Z.build, specs, chunksize=1))
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): (min(R[(c, False, w)][0], R[(c, True, w)][0]), max(R[(c, False, w)][1], R[(c, True, w)][1]))
         for c in CELLS for w in WINS}
    print("ZLEVERS2: Z, ONE LucidFlex 50K, checkout toggles; $/yr after FX and CrossTrade (worse of on-time/late), "
          "(cash)\n")
    print(f"  {'cell':<11}{'cons':>6}{'DLL':>7}{'risk':>7}{'fee':>7}  " + "".join(f"{w:>22}" for w in WINS)
          + f"{'worst cash':>12}")
    for c, (cons, dll, risk, price, _) in CELLS.items():
        print(f"  {c:<11}{('none' if cons is None else f'{cons:.0%}'):>6}{('off' if dll is None else f'{dll:,.0f}'):>7}"
              f"{risk:>7,}{price:>7g}  " + "".join(f"  ${V[(c, w)][0]:>8,.0f} (${V[(c, w)][1]:>6,.0f})" for w in WINS)
              + f"{max(V[(c, w)][1] for w in WINS):>12,.0f}")
    base = {w: V[("C40", w)] for w in WINS}
    cap = max(4000.0, 1.25 * max(b[1] for b in base.values()))
    print(f"\nDecision (prereg): beats C40 in all three windows, HOLDOUT >= 1.10x, worst cash <= ${cap:,.0f}")
    ok = {}
    for c in CELLS:
        if c in ("C40", "CNONE"):
            continue
        a = all(V[(c, w)][0] >= base[w][0] for w in WINS)
        b = V[(c, "HOLDOUT")][0] >= 1.10 * base["HOLDOUT"][0]
        d = max(V[(c, w)][1] for w in WINS) <= cap
        print(f"  {c:<11} all windows {'yes' if a else 'no '} | HOLDOUT +10% {'yes' if b else 'no '} | cash {'yes' if d else 'no '}")
        if a and b and d:
            ok[c] = CELLS[c][3]
    if ok:
        for c in sorted(ok):
            print(f"  QUALIFIES: {c} (buy only if the checkout price is <= ${ok[c]:g})")
    else:
        print("  DECISION: keep C40 (40% consistency, DLL $1,200 on, $1,300)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
