"""#849: #829's own streams on FFN Standard MAX 50K (docs/PREREG_849_FFN_OWN_STREAMS_20261202.md).

    uv run python -m scripts.ffn_849_20261202 | tee docs/jx_runs/ffn_849_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.p5_through_829_20261201 as T  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.prop_search3_20261126 import ffn_max  # noqa: E402


ADD_A = "--addendum-a" in sys.argv   # $120 activation + FFN's 3-days-in-29 activity rule (addendum A)


def port(book, rules, dll, w):
    return M.pstats(sum(M.series(t, rules, dll, w) for t in book.values()), w)


def promo_main() -> int:
    """Addendum B: $53.40 (70% off), activity rule on, activation $120 or waived."""
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#849 addendum B: FFN Standard MAX 50K at $53.40 (code NEXUS), 3-in-29 activity rule\n")
    for act_fee in (120.0, 0.0):
        rules, dll = ffn_max(50, 53.40, act_fee, 100.0)
        rr = dc.replace(rules, activity_min_days=3, activity_min_days_funded=3, activity_day_min=-1e9, activity_window_days=29)
        for fill, b in books.items():
            j, h = port(b, rr, dll, "JUDGED"), port(b, rr, dll, "HOLDOUT")
            ok = j[1] >= 5000 and h[1] >= 3000 and j[2] <= 5000
            print(f"  activation ${act_fee:>3.0f} {fill:<7}: ${j[1]:>7,.0f}/yr (cash ${j[2]:>6,.0f}) | holdout ${h[1]:>7,.0f}/yr | "
                  f"{'meets #849 bar' if ok else 'below bar'}", flush=True)
    return 0


def main() -> int:
    if "--promo70" in sys.argv:
        return promo_main()
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#849 #829's five own streams on FFN Standard MAX 50K, 5 accounts\n")
    res = {}
    for price in (89.0, 178.0):
        rules, dll = ffn_max(50, price, 120.0 if ADD_A else 0.0, 100.0)
        for act in (False, True):
            n_act, win = (3, 29) if ADD_A else (1, 30)
            rr = dc.replace(rules, activity_min_days=n_act, activity_min_days_funded=n_act, activity_day_min=-1e9,
                            activity_window_days=win) if act else rules
            for fill, b in books.items():
                j, h = port(b, rr, dll, "JUDGED"), port(b, rr, dll, "HOLDOUT")
                res[(price, act, fill)] = (j, h)
                print(f"  ${price:>3.0f} {(('+activity rule ' if act else 'no activity rule') + ' +$120 act.') if ADD_A else ('+30-day activity' if act else 'as modelled     ')} {fill:<7}: ${j[1]:>7,.0f}/yr (cash ${j[2]:>6,.0f}) | "
                      f"holdout ${h[1]:>7,.0f}/yr", flush=True)
    j, h = res[(89.0, ADD_A, "touch")]
    checks = {">= $5,000/yr": j[1] >= 5000, "holdout >= $3,000/yr": h[1] >= 3000, "cash <= $5,000": j[2] <= 5000}
    print("\nPASS checks ($89, touch): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #849 {'PASS (usable once FFN Stage 0 items clear)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
