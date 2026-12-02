"""#855 (information): #829's streams on LucidDirect 50K (docs/PREREG_855_LUCIDDIRECT_OWN_20261202.md).

    uv run python -m scripts.luciddirect_855_20261202 | tee docs/jx_runs/luciddirect_855_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.radar_models2 import LUCID_DIRECT50  # noqa: E402


def main() -> int:
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#855 #829's streams on LucidDirect 50K (plain recycle, EOD), 5 accounts; LucidFlex same model $14,951/yr\n")
    for price in (299.0, 360.5):
        r = dc.replace(LUCID_DIRECT50, one_time_price=price, reset=price, realtime_mll=False)
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(sum(M.series(t, r, 1200.0, w) for t in book.values()), w)
            print(f"  ${price:>6.2f} {w:<7}: ${py:>7,.0f}/yr, cash ${cash:>6,.0f}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
