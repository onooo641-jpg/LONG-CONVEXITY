"""Account plan after #822 (information, no pass/fail): the friend's strategy on Topstep (n accounts, identical trades) plus
the 5 own strategies on Lucid (one each), anti-hedge filter across ALL of Jx's accounts (Topstep and Lucid both ban hedging
across accounts and firms). 2021-01..2026-10 and holdout 2024-01..2026-10.

    uv run python -m scripts.plan_822_20261201 | tee docs/jx_runs/plan_822_20261201.txt
"""
from __future__ import annotations

import scripts.own_portfolio_822_20261201 as M
from scripts.marketmix_20261120 import no_cross_hedge

OWN5 = ["silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal"]


def main() -> int:
    tr = M.all_trades()
    f, skipped = no_cross_hedge({n: tr[n] for n in [M.FRIEND] + OWN5})
    print("Account plan after #822 (anti-hedge across all of Jx's accounts; skipped " + ", ".join(f"{k} {v}" for k, v in skipped.items()) + ")\n")
    (tl, td), (ll, ld) = M.PRODUCTS["Topstep"], M.PRODUCTS["Lucid"]
    for w in ("JUDGED", "HOLDOUT"):
        ts1 = M.series(f[M.FRIEND], tl, td, w)
        own = sum(M.series(f[n], ll, ld, w) for n in OWN5)
        ts1_raw = M.series(tr[M.FRIEND], tl, td, w)
        lf_raw = M.series(tr[M.FRIEND], ll, ld, w)
        plans = {
            "A  Topstep 1 x friend (today's plan)": ts1_raw,
            "B  Topstep 1 x friend + Lucid 5 own": ts1 + own,
            "C  Topstep 3 x friend + Lucid 5 own": 3 * ts1 + own,
            "D  Topstep 5 x friend + Lucid 5 own": 5 * ts1 + own,
            "E  Topstep 5 x friend + Lucid 5 x friend (needs Lucid's OK; same trades everywhere)": 5 * ts1_raw + 5 * lf_raw,
        }
        print(f"{w} {M.WIN[w][0]} .. {M.WIN[w][1]}")
        for k, s in plans.items():
            net, py, cash = M.pstats(s, w)
            print(f"  {k:<84} ${py:>8,.0f}/yr | cash on hand ${cash:>8,.0f} | net per $ cash {net / max(cash, 1):5.1f}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
