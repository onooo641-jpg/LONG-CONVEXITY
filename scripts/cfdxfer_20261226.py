"""CFDXFER (docs/PREREG_CFDXFER_20261226.md): XFER=10,.02 uv run python -u -m scripts.cfdxfer_20261226   [fp]   (without XFER = the main table's assumption)"""
import json
import sys
from dataclasses import replace

import numpy as np

import scripts.cfdfair_20261225 as X

if sys.argv[1:] == ["fp"]:                                                  # FundingPips has its own simulator; same settings and seeds as its table row
    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    B = replace(A.BASE, st=1, ask=True, now=True, rs=2, **A.VER["A"])
    r = A.many([(None, B, "66", q, s) for q in N.POOLS for s in range(871, 877)])
    print(json.dumps(["FundingPips 10K"] + [round(float(np.concatenate([r[(None, B, "66", q, s)] for s in range(871, 877)])[:, 0].mean())) for q in N.POOLS]), flush=True)
    sys.exit()

R, N = X.R, X.N
R.load()
now = R.setup()
A = ["FundingPips $10K"] if "FundingPips $10K" in now else [n for n in now if "FundingPips" in n and "10K" in n]
A += [n for n in now if n.endswith("10K") and n not in A]
r = R.many([(n, now[n], "66", q, s) for n in A for q in N.POOLS for s in range(311, 315)])
for n in A:
    print(json.dumps([n] + [round(float(np.concatenate([r[(n, now[n], "66", q, s)] for s in range(311, 315)])[:, 0].mean())) for q in N.POOLS]), flush=True)
