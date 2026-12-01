"""#838: one trade a day per account, first signal from two streams (docs/PREREG_838_ONE_A_DAY_TWO_STREAMS_20261201.md).

    uv run python -m scripts.one_a_day_838_20261201 | tee docs/jx_runs/one_a_day_838_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.p5_through_829_20261201 as T  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.stacking_830_20261201 import PAIRS  # noqa: E402

RULES, DLL = M.PRODUCTS["Lucid"]


def first_a_day(t):
    return t.sort_values(["trading_date", "entry_ts"]).groupby("trading_date", as_index=False).first().sort_values("exit_ts").reset_index(drop=True)


def accounts(streams):
    return {a: first_a_day(pd.concat([streams[x] for x in pair])) for a, pair in PAIRS.items()}


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#838 one trade a day per account, first signal of two streams (LucidFlex 40% rule)\n")
    out = {}
    for mode in ("touch", "through"):
        streams = P.book(bars) if mode == "touch" else T.book(bars, "through")
        acc = accounts(streams)
        if mode == "touch":
            print("trades a year per account: " + ", ".join(f"{a} {len(t) / 10.83:.0f}" for a, t in acc.items()))
        for w in ("JUDGED", "HOLDOUT"):
            out[(mode, w)] = M.pstats(sum(M.series(t, RULES, DLL, w) for t in acc.values()), w)
            net, py, cash = out[(mode, w)]
            print(f"  {mode:<8} {w:<8} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}", flush=True)
    checks = {">= 1.15 x P5": out[("touch", "JUDGED")][1] >= 1.15 * 14951, "holdout > P5": out[("touch", "HOLDOUT")][1] > 14875,
              "cash <= $10K": out[("touch", "JUDGED")][2] <= 10_000, "through > P5 through": out[("through", "JUDGED")][1] > 13001}
    print("\nPASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #838 {'PASS' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
