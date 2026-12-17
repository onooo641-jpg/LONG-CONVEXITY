"""CFDDEEP4 Addendum F: Goat HERO Instant re-priced on its official rules (render cfd57). Same CFDDEEP2 grid and gates.

    uv run python -m scripts.cfddeep4h_20261217 | tee docs/jx_runs/cfddeep4h_20261217.txt
"""
from __future__ import annotations

import sys

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep_firms_20261217 as FF
from scripts.cfddeep_firms_20261217 import K, fu

NEWH = {
    "Goat HERO Instant 100K (official rules)": (dict(size=K, fee=657.0, evals=[], funded=fu(.03, .05, ("every", 14), trail=True, lock=1e9,
                                                                                           split=.9, cons=.15, min_days=6, float_cap=.01)),
                                                10, .01, "official: 1% floating loss, 15% consistency, 6 profitable days"),
}


def main() -> int:
    FF.FIRMS.update(NEWH)
    D2.PROGS = list(NEWH)
    print("CFDDEEP4 Addendum F: Goat HERO on official rules, CFDDEEP2 search (lines below are the CFDDEEP2 program's own output).\n")
    return D2.main()


if __name__ == "__main__":
    sys.exit(main())
