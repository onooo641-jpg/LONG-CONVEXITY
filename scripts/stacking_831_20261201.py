"""#831: three session streams per Lucid account (docs/PREREG_831_TRIPLE_STACKING_20261201.md).

    uv run python -m scripts.stacking_831_20261201 | tee docs/jx_runs/stacking_831_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stacking_830_20261201 as S  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402

TRIPLES = {"T1": ("NQ:ASIA", "NQ:LONDON", "NQ:NY"), "T2": ("NQ:ASIA", "NQ:LONDON", "ES:NY"),
           "T3": ("NQ:ASIA", "ES:LONDON", "NQ:NY"), "T4": ("NQ:ASIA", "ES:LONDON", "ES:NY"),
           "T5": ("NQ:ASIA", "NQ:LONDON", "NQ:NY")}
RULES, DLL = M.PRODUCTS["Lucid"]


def accounts(streams):
    return {a: S.per_day(pd.concat([streams[x] for x in tr])) for a, tr in TRIPLES.items()}


def main() -> int:
    bars = {"NQ": D.load("1m"), "ES": bars_for("ES")}
    base = accounts(P.book(bars))
    print("#831 three session streams per Lucid account (LucidFlex 40% rule)\n")
    print("trading days with a trade, per account per year: " + ", ".join(f"{a} {len(t) / 10.83:.0f}" for a, t in base.items()))
    res = {}
    for w in ("JUDGED", "HOLDOUT"):
        res[w] = M.pstats(sum(M.series(t, RULES, DLL, w) for t in base.values()), w)
        print(f"  {w:<8} ${res[w][1]:>7,.0f}/yr | cash on hand ${res[w][2]:>7,.0f}")
    late_book = P.book(bars, 1)
    late = M.pstats(sum(M.series(t, RULES, DLL, "JUDGED") for t in accounts(late_book).values()), "JUDGED")
    print(f"  entries 1 min late ${late[1]:>7,.0f}/yr | cash on hand ${late[2]:>7,.0f}")
    # corrected #830 reference (same correction: stop after the first loss of the day)
    d830 = S.accounts(P.book(bars))
    r830 = {w: M.pstats(sum(M.series(t, RULES, DLL, w) for t in d830.values()), w) for w in ("JUDGED", "HOLDOUT")}
    l830 = M.pstats(sum(M.series(t, RULES, DLL, "JUDGED") for t in S.accounts(late_book).values()), "JUDGED")
    print(f"  reference corrected #830: ${r830['JUDGED'][1]:,.0f}/yr, holdout ${r830['HOLDOUT'][1]:,.0f}/yr, late ${l830[1]:,.0f}/yr")
    checks = {">= 1.15 x #830": res["JUDGED"][1] >= 1.15 * r830["JUDGED"][1], "holdout > #830": res["HOLDOUT"][1] > r830["HOLDOUT"][1],
              "cash <= $10K": res["JUDGED"][2] <= 10_000, "late > #830 late": late[1] > l830[1]}
    print("\nPASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #831 {'PASS' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
