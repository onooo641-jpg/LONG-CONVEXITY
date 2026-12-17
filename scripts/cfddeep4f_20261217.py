"""CFDDEEP4 Part F (docs/PREREG_CFDDEEP4_20261217.md, Addendum C): more programs at firms already cleared for bots and
Malaysia, rules from the PropFirmMatch challenge tables (render cfd53, third-party). Same CFDDEEP2 grid, selection,
gates and neighbour check.

    uv run python -m scripts.cfddeep4f_20261217 | tee docs/jx_runs/cfddeep4f_20261217.txt
"""
from __future__ import annotations

import sys

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep_firms_20261217 as FF
from scripts.cfddeep_firms_20261217 import K, ev, fu

E = 1.10
NL = 1e9  # trailing that never locks (lock unknown)

NEWF = {
    "FXIFY 1-Phase 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .03, .06, trail=True, lock=NL, basis="balance")],
                                funded=fu(.03, .06, ("every", 30), trail=True, lock=NL, basis="balance")), 20, None, "PFM"),
    "FXIFY 1-Phase Static 100K": (dict(size=K, fee=659.0, evals=[ev(.10, .03, .06)], funded=fu(.03, .06, ("every", 10))), 20, None, "PFM"),
    "FXIFY Lightning 100K": (dict(size=K, fee=399.0, evals=[ev(.05, .03, .04, trail=True, lock=NL, basis="balance")],
                                  funded=fu(.03, .04, ("every", 14), trail=True, lock=NL, basis="balance")), 20, None, "PFM"),
    "FXIFY Pro 2-Step 100K": (dict(size=K, fee=599.0, evals=[ev(.04, .04, .08), ev(.08, .04, .08)], funded=fu(.04, .08, ("every", 10))),
                              20, None, "PFM"),
    "FXIFY Trailing 2-Step 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .04, .10, trail=True, lock=NL, basis="balance"),
                                                                 ev(.05, .04, .10, trail=True, lock=NL, basis="balance")],
                                        funded=fu(.04, .10, ("every", 30), trail=True, lock=NL, basis="balance")), 20, None, "PFM"),
    "FundingPips 1-Step Flex 100K": (dict(size=K, fee=666.0, evals=[ev(.12, .03, .12)], funded=fu(.03, .12, ("every", 14))), 20, None, "PFM"),
    "FundingPips 2-Step Flex 100K": (dict(size=K, fee=555.0, evals=[ev(.10, .04, .12), ev(.08, .04, .12)], funded=fu(.04, .12, ("every", 14))),
                                     20, None, "PFM"),
    "FundingPips 2-Step Pro 100K": (dict(size=K, fee=466.0, evals=[ev(.06, .03, .06), ev(.06, .03, .06)], funded=fu(.03, .06, ("every", 7))),
                                    20, None, "PFM"),
    "FundingPips Zero 100K": (dict(size=K, fee=444.0, evals=[], funded=fu(.03, .05, ("every", 14), trail=True, lock=NL, split=.95)), 20, None,
                              "PFM"),
    "FundingPips Lite 1-Step 100K": (dict(size=K, fee=311.0, evals=[ev(.06, .01, .02)], funded=fu(.01, .02, ("ondemand", 0, 0, .005))), 20, None,
                                     "PFM; one probe of the 1% daily shape"),
    "Goat Premium 2-Step 100K": (dict(size=K, fee=697.0, evals=[ev(.10, .04, .10), ev(.05, .04, .10)],
                                      funded=fu(.04, .10, ("ondemand", 7, .005, .0), split=.85)), 10, None, "PFM; VPS banned"),
    "Goat HERO Instant 100K": (dict(size=K, fee=657.0, evals=[], funded=fu(.03, .05, ("every", 14), trail=True, lock=NL, split=.9)), 10, None,
                               "PFM; VPS banned"),
    "Goat Blitz 1-Step 100K": (dict(size=K, fee=658.0, evals=[ev(.03, .03, .05, trail=True, lock=NL)],
                                    funded=fu(.03, .05, ("every", 14), trail=True, lock=NL)), 10, None, "PFM; VPS banned"),
    "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": (dict(size=K, fee=399.0 * 1.2, evals=[ev(.10, .03, .06)],
                                                                 funded=fu(.03, .06, ("ondemand", 0, 0, .005), split=.7)), 20, None, "PFM"),
    "Hola Prime 2-Step Fly 100K (+EA add-on assumed 20%)": (dict(size=K, fee=299.0 * 1.2, evals=[ev(.08, .03, .06), ev(.08, .03, .06)],
                                                                 funded=fu(.03, .06, ("ondemand", 0, 0, .001))), 20, None, "PFM"),
    "WSFunded Classic 2-Phase 100K": (dict(size=K, fee=563.0, evals=[ev(.08, .05, .08), ev(.05, .05, .08)], funded=fu(.05, .08, ("every", 10))),
                                      20, None, "PFM"),
    "WSFunded Ultra 2-Phase 100K": (dict(size=K, fee=529.0, evals=[ev(.10, .05, .10), ev(.05, .05, .10)], funded=fu(.05, .10, ("every", 10))),
                                    20, None, "PFM"),
    "WSFunded Instant Pro 100K": (dict(size=K, fee=499.0, evals=[], funded=fu(.03, .05, ("every", 10), trail=True, lock=NL, basis="balance")),
                                  20, None, "PFM"),
    "BrightFunded 2-Step Bright 100K": (dict(size=K, fee=477.0 * E, evals=[ev(.08, .04, .08), ev(.05, .04, .08)],
                                             funded=fu(.04, .08, ("every", 14))), 20, None, "PFM EUR 477"),
    "Tradeify FX Direct 100K": (dict(size=K, fee=999.0, evals=[], funded=fu(.03, .06, ("ondemand", 0, 0, .01), trail=True, lock=0.0,
                                                                            basis="balance", cons=.2), live=N.TLIVE), 30, None,
                                "official: 6% trailing with lock, 20% consistency; PFM fee"),
}


def main() -> int:
    FF.FIRMS.update(N.NEW)
    FF.FIRMS.update(NEWF)
    D2.PROGS = list(NEWF)
    print("CFDDEEP4 Part F: 20 more programs at cleared firms, CFDDEEP2 search (lines below are the CFDDEEP2 program's own output).")
    for n, (_, lev, cap, note) in NEWF.items():
        print(f"  {n}: leverage {lev}, risk cap {cap}, {note}")
    print()
    return D2.main()


if __name__ == "__main__":
    sys.exit(main())
