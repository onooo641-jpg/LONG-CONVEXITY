"""CFDSWEEP Addendum B (docs/PREREG_CFDSWEEP_20261216.md): real instant-static CFD products, W verdict, one account,
leverage-capped, priced with the CRYPTOSTOCK Stage 1 runner.

    uv run python -m scripts.cfdsweep_instant_20261216 | tee docs/jx_runs/cfdsweep_instant_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc

import scripts.cryptostock_price_20261216 as P


def inst(ml, daily, cons, split, price, every=None, size=100_000):
    r = P.prod(size, 0, daily, ml, price, split, instant=True)
    return dc.replace(r, consistency_target=cons, consistency_days=1, payout_every_days=every)


L = (20, 50)
P.FIRMS = {
    "Blue Guardian Instant 100K [price $1,000 assumed]": (inst(.10, .04, .20, .90, 1000.0), 100_000, L, .04),
    "Blue Guardian Instant 100K [price $2,000 assumed]": (inst(.10, .04, .20, .90, 2000.0), 100_000, L, .04),
    "IFUNDS Instant 100K ($2,200, 50% split)": (inst(.06, None, None, .50, 2200.0), 100_000, L, None),
    "OFP Instant 100K ($1,499, monthly)": (inst(.05, .03, None, .80, 1499.0, 30.0), 100_000, L, .03),
    "Evercrest Static Instant 100K ($1,699, 14d)": (inst(.05, .03, .20, .80, 1699.0, 14.0), 100_000, L, .03),
    "PropXP Instant 100K [price $1,000 assumed, 14d]": (inst(.06, .03, .20, .90, 1000.0, 14.0), 100_000, L, .03),
}

if __name__ == "__main__":
    raise SystemExit(P.main())
