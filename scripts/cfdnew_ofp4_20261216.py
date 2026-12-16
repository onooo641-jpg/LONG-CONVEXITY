"""CFDNEW Addendum D (docs/PREREG_CFDNEW_20261216.md): OFP Plus as sold today ($670/100K, 5%/3%, no 1% rule,
bi-weekly reviews, min 5 trading days, min withdrawal 5%).

    uv run python -m scripts.cfdnew_ofp4_20261216 | tee docs/jx_runs/cfdnew_ofp4_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

import scripts.cfdnew_ofp_20261216 as O

C = O.C
# name -> (min withdrawal $, min days with a close since last payout)
SPEC = {"OFP-PLUS-LIVE strict: min $5,000 + 5 days [judged]": (5000.0, 5),
        "OFP-PLUS-LIVE: no min withdrawal, 5 days [context]": (0.0, 5),
        "OFP-PLUS-LIVE: no minimums [context]": (0.0, 0)}
O.PRODS = {k: (.05, False) for k in SPEC}
O.FEES = (670.0, 1000.0)


def rules(prod, fee):
    mw, days = SPEC[prod]
    r = C.inst(.05, .03, None, .80, fee, None)
    r = dc.replace(r, payout_review_days=14.0, payout_min=mw)
    if days:
        r = dc.replace(r, consistency_target=1.0, consistency_days=days)
    return r


O.rules = rules

if __name__ == "__main__":
    sys.exit(O.main())
