"""#829 addendum C: P5 with "through" entry fills (price must trade a tick beyond the limit).

    uv run python -m scripts.p5_through_829_20261201 | tee docs/jx_runs/p5_through_829_20261201.txt
"""
from __future__ import annotations

import dataclasses
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.engine import simulate  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

RULES, DLL = M.PRODUCTS["Lucid"]


def book(bars, mode):
    out = {}
    for mk, s, L in P.ACCTS:
        lo, hi = SP.MARKETS[mk]
        o = generate_orders(bars[mk], SessionORBConfig(session=s, range_minutes=L, target_r=1.25, min_range=lo, max_range=hi))
        cfg = dataclasses.replace(SP.cfg_for(mk), entry_fill_mode=mode)
        out[f"{mk}:{s}"] = M._filled(simulate(o, bars[mk], cfg))
    return no_cross_hedge(out)[0]


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#829 addendum C: P5 entry fill realism (LucidFlex 40% rule)\n")
    for mode in ("touch", "through"):
        f = book(bars, mode)
        n = sum(len(t) for t in f.values())
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(sum(M.series(t, RULES, DLL, w) for t in f.values()), w)
            print(f"  {mode:<8} {w:<8} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f} | filled trades 2016-26 {n}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
