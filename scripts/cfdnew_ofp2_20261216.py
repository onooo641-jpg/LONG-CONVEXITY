"""CFDNEW Addendum B (docs/PREREG_CFDNEW_20261216.md): OFP with payouts only on 28-day review days.

    uv run python -m scripts.cfdnew_ofp2_20261216 | tee docs/jx_runs/cfdnew_ofp2_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

import scripts.cfdnew_ofp_20261216 as O

C = O.C
# name -> (overall, daily, 1% rule, consistency)
SPEC = {"OFP-R (1% Rule, 5% overall, 3% daily)": (.05, .03, True, None),
        "OFP-CLASSIC (1% Rule, 10% overall, 5% daily, 25% cons)": (.10, .05, True, .25),
        "OFP-PLUS (no risk limit, 6% overall, 3% daily)": (.06, .03, False, None)}
O.PRODS = {k: (v[0], v[2]) for k, v in SPEC.items()}


def rules(prod, fee):
    ml, daily, _, cons = SPEC[prod]
    r = C.inst(ml, daily, cons, .80, fee, None)
    return dc.replace(r, payout_review_days=28.0)


O.rules = rules

if __name__ == "__main__":
    sys.exit(O.main())
