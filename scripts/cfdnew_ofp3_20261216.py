"""CFDNEW Addendum C (docs/PREREG_CFDNEW_20261216.md): OFP Classic as sold today ($335/100K, 6%/3%, 20% consistency,
bi-weekly reviews, minimum withdrawal 5% judged / none context).

    uv run python -m scripts.cfdnew_ofp3_20261216 | tee docs/jx_runs/cfdnew_ofp3_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

import scripts.cfdnew_ofp_20261216 as O

C = O.C
SPEC = {"OFP-CLASSIC-LIVE (a) min withdrawal $5,000 [judged]": 5000.0,
        "OFP-CLASSIC-LIVE (b) no minimum [context]": 0.0}
O.PRODS = {k: (.06, False) for k in SPEC}
O.FEES = (335.0, 600.0, 1000.0)


def rules(prod, fee):
    r = C.inst(.06, .03, .20, .80, fee, None)
    return dc.replace(r, payout_review_days=14.0, payout_min=SPEC[prod])


O.rules = rules

if __name__ == "__main__":
    sys.exit(O.main())
