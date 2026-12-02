"""#843 addendum D (information): the corrected Lucid own-stream line at higher evaluation/reset prices.

    uv run python -m scripts.lucid_price_843d_20261202 | tee docs/jx_runs/lucid_price_843d_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_comm_850_20261202 import recost
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

BASE = L.RULES


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#843 addendum D: Lucid own streams (move-live model, #842, #850 A) at different evaluation/reset prices\n")
    for price, reset in ((80.5, 80.0), (100.0, 100.0), (115.0, 115.0)):
        L.RULES = dc.replace(BASE, one_time_price=price, reset=reset)
        out = []
        for fill, b in books.items():
            for w in ("JUDGED", "HOLDOUT"):
                st = [M.capped(M.window(recost(t, "A"), w), DLL) for t in b.values()]
                net, py, cash = M.pstats(L.series(L.plan(st, False, True, True)[0], w), w)
                out.append(f"{fill} {w} ${py:,.0f}")
        print(f"  ${price:>6.2f} / reset ${reset:>6.2f}: " + " | ".join(out), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
