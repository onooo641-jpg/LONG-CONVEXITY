"""#842: LucidFlex funded scaling plan, with vs without (docs/PREREG_842_LUCID_SCALING_PLAN_20261201.md).

    uv run python -m scripts.lucid_scaling_842_20261201 | tee docs/jx_runs/lucid_scaling_842_20261201.txt
"""
from __future__ import annotations

import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.p5_through_829_20261201 as T  # noqa: E402
import scripts.reserve_839_20261201 as R9  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.recycle import Policy, recycle  # noqa: E402

LADDER = ((1000.0, 20), (2000.0, 30), (float("inf"), 40))
BASE, DLL = M.PRODUCTS["Lucid"]
M.WIN["FULL"] = ("2016-01-01", M.HI)


def variants():
    return {"model before (no ladder)": BASE, "corrected (scaling plan)": M.R(BASE, funded_ladder=LADDER)}


def p5(book, rules):
    return {w: M.pstats(sum(M.series(t, rules, DLL, w) for t in book.values()), w) for w in ("JUDGED", "HOLDOUT")}


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    friend = M.all_trades()[M.FRIEND]
    print("#842 LucidFlex 50K funded scaling plan: model before vs corrected\n")
    res = {}
    for lab, rules in variants().items():
        print(f"== {lab}")
        for fill, b in books.items():
            r = p5(b, rules)
            res[(lab, "p5", fill)] = r["JUDGED"][1]
            print(f"  #829 five streams, {fill:<7}: 2021-26 ${r['JUDGED'][1]:>7,.0f}/yr, holdout ${r['HOLDOUT'][1]:>7,.0f}/yr, "
                  f"cash ${r['JUDGED'][2]:>6,.0f}", flush=True)
        R9.RULES, R9.FUNDED = rules, M.R(rules, instant_funded=True, one_time_price=0.0, reset=0.0, activation=0.0,
                                         monthly=0.0, api_monthly=0.0)
        for fill, b in books.items():
            out = R9.run(b, fill)
            res[(lab, "839b", fill)] = out["JUDGED"][3][1]
        for w in ("FULL", "JUDGED"):
            x = M.capped(M.window(friend, w), DLL)
            net = recycle(x, rules, policy=Policy.LOCK_FIRST)["net"]
            lo, hi = M.WIN[w]
            yrs = (M.pd.Timestamp(hi) - M.pd.Timestamp(lo)).days / 365.25
            res[(lab, "friend", w)] = net / yrs
            print(f"  friend's strategy, 1 LucidFlex 50K, {w:<6}: net ${net:>9,.0f} (${net / yrs:>7,.0f}/yr)", flush=True)
        print()
    a, b = list(variants())
    print("Change (corrected vs before):")
    for k in [k for k in res if k[0] == a]:
        x, y = res[k], res[(b,) + k[1:]]
        ch = y / x - 1 if x else float("nan")
        print(f"  {k[1]:<7} {k[2]:<8} ${x:>8,.0f} -> ${y:>8,.0f} ({ch:+.1%}) {'SUPERSEDE' if abs(ch) > 0.05 else 'within 5%'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
