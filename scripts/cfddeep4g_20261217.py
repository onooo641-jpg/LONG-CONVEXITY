"""CFDDEEP4 Part F Addendum D (docs/PREREG_CFDDEEP4_20261217.md): programs at new firms (Finotive cleared; Audacity, Crypto Fund
Trader, FundedElite, Blueberry, Leveraged priced as if allowed, flagged). Rules from the PropFirmMatch tables (render cfd53).
Same CFDDEEP2 grid, selection, gates and neighbour check.

    uv run python -m scripts.cfddeep4g_20261217 | tee docs/jx_runs/cfddeep4g_20261217.txt
"""
from __future__ import annotations

import sys

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep4f_20261217 as F
import scripts.cfddeep_firms_20261217 as FF
from scripts.cfddeep_firms_20261217 import K, ev, fu

NL = F.NL
NEWG = {
    "Finotive 1-Phase 100K": (dict(size=K, fee=650.0, evals=[ev(.10, .04, .075)], funded=fu(.04, .075, ("every", 7))), 20, None, "cleared"),
    "Finotive 1-Phase Pro 100K": (dict(size=K, fee=914.0, evals=[ev(.10, .04, .08)], funded=fu(.04, .08, ("every", 7))), 20, None, "cleared"),
    "Finotive 2-Phase 100K": (dict(size=K, fee=595.0, evals=[ev(.075, .045, .09), ev(.05, .045, .09)], funded=fu(.045, .09, ("every", 7))),
                              20, None, "cleared"),
    "Finotive 2-Phase Pro 100K": (dict(size=K, fee=744.0, evals=[ev(.075, .05, .10), ev(.05, .05, .10)], funded=fu(.05, .10, ("every", 7))),
                                  20, None, "cleared"),
    "Audacity Ability One 100K [flag: Malaysia unread]": (dict(size=K, fee=699.0, evals=[ev(.10, .03, .06)],
                                                               funded=fu(.03, .06, ("every", 14), split=.75)), 20, None, "flagged"),
    "Crypto Fund Trader 2-Phase 100K [flag]": (dict(size=K, fee=660.0, evals=[ev(.08, .05, .10), ev(.05, .05, .10)],
                                                    funded=fu(.05, .10, ("every", 30))), 20, None, "flagged"),
    "Crypto Fund Trader 1-Phase 100K [flag]": (dict(size=K, fee=949.0, evals=[ev(.10, .03, .06)], funded=fu(.03, .06, ("every", 10))),
                                               20, None, "flagged"),
    "FundedElite 1-Step 100K [flag]": (dict(size=K, fee=569.0, evals=[ev(.12, .03, .08)], funded=fu(.03, .08, ("every", 14))), 20, None,
                                       "flagged"),
    "FundedElite 2-Step 100K [flag]": (dict(size=K, fee=519.0, evals=[ev(.08, .05, .08), ev(.05, .05, .08)], funded=fu(.05, .08, ("every", 14))),
                                       20, None, "flagged"),
    "Blueberry 1-Step Classic 100K [flag]": (dict(size=K, fee=605.0, evals=[ev(.10, .04, .06)], funded=fu(.04, .06, ("every", 14))), 20, None,
                                             "flagged"),
    "Blueberry Prime 2-Step 100K [flag]": (dict(size=K, fee=893.0, evals=[ev(.08, .04, .10), ev(.06, .04, .10)],
                                                funded=fu(.04, .10, ("every", 14))), 20, None, "flagged"),
    "Leveraged ONE 1-Step 100K [flag]": (dict(size=K, fee=188.0, evals=[ev(.06, .03, .06, trail=True, lock=NL, basis="balance")],
                                              funded=fu(.03, .06, ("every", 14), trail=True, lock=NL, basis="balance")), 20, None, "flagged"),
    "Leveraged Instant 100K [flag]": (dict(size=K, fee=499.0, evals=[], funded=fu(.03, .06, ("every", 14), trail=True, lock=NL)), 20, None,
                                      "flagged; rules incomplete"),
}


def main() -> int:
    FF.FIRMS.update(N.NEW)
    FF.FIRMS.update(F.NEWF)
    FF.FIRMS.update(NEWG)
    D2.PROGS = list(NEWG)
    print("CFDDEEP4 Part F Addendum D: 13 programs at new firms, CFDDEEP2 search (lines below are the CFDDEEP2 program's own output).")
    for n, (_, lev, cap, note) in NEWG.items():
        print(f"  {n}: leverage {lev}, risk cap {cap}, {note}")
    print()
    return D2.main()


if __name__ == "__main__":
    sys.exit(main())
