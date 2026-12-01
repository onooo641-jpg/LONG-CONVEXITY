"""#829 addendum B: P5 under Lucid rule changes (descriptive).

    uv run python -m scripts.p5_rules_829_20261201 | tee docs/jx_runs/p5_rules_829_20261201.txt
"""
from __future__ import annotations

import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402

BASE, DLL = M.PRODUCTS["Lucid"]
CASES = {"base ($80.50, 40%, cap $2,000)": {},
         "price $120": {"one_time_price": 120.0, "reset": 120.0},
         "price $160": {"one_time_price": 160.0, "reset": 160.0},
         "consistency 30%": {"combine_consistency": 0.30},
         "payout cap $1,500": {"payout_cap": 1500.0},
         "worst: $160 + 30% + cap $1,500": {"one_time_price": 160.0, "reset": 160.0, "combine_consistency": 0.30, "payout_cap": 1500.0}}


def main() -> int:
    f = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#829 addendum B: P5 (5 Lucid accounts) under rule changes, 2021-01..2026-10\n")
    for lab, ch in CASES.items():
        rules = M.R(BASE, **ch)
        net, py, cash = M.pstats(sum(M.series(t, rules, DLL, "JUDGED") for t in f.values()), "JUDGED")
        print(f"  {lab:<34} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
