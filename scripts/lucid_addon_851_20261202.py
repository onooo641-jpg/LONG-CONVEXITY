"""#851 (information): value of Lucid's 50% consistency add-on for #829's streams (docs/PREREG_851_LUCID_ADDON_VALUE_20261202.md).

    uv run python -m scripts.lucid_addon_851_20261202 | tee docs/jx_runs/lucid_addon_851_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_comm_850_20261202 import recost
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

BASE_RULES, BASE_FUNDED = L.RULES, L.FUNDED


def run(book, cons):
    L.RULES = dc.replace(BASE_RULES, combine_consistency=cons)
    L.FUNDED = BASE_FUNDED
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        st = [M.capped(M.window(recost(t, "A"), w), DLL) for t in book.values()]
        rows = L.plan(st, False, True, True)[0]
        n_evals = int((rows["event"].isin(["passed", "combine_bust"])).sum())
        lo, hi = M.WIN[w]
        yrs = (M.pd.Timestamp(hi) - M.pd.Timestamp(lo)).days / 365.25
        out[w] = M.pstats(L.series(rows, w), w) + (n_evals / yrs,)
    return out


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#851 Lucid 50% consistency add-on, #829 streams, 5 accounts (#843 model, #850 commissions)\n")
    for fill, book in (("touch", P.book(bars)), ("through", T.book(bars, "through"))):
        a, b = run(book, 0.40), run(book, 0.50)
        for w in ("JUDGED", "HOLDOUT"):
            extra = b[w][1] - a[w][1]
            print(f"  {fill:<7} {w:<7}: 40% ${a[w][1]:>7,.0f}/yr | 50% ${b[w][1]:>7,.0f}/yr | extra ${extra:>6,.0f}/yr over "
                  f"{b[w][3]:.0f} evaluations/yr -> break-even add-on ${extra / max(b[w][3], 1):,.0f} per evaluation", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
