"""AIFOCOST (docs/PREREG_AIFOCOST_20261225.md): AIFO $10K against the commission. uv run python -u -m scripts.aifocost_20261225"""
from dataclasses import replace

import numpy as np

import scripts.cfdstate_20261225 as C

R, N, n, SS = C.R, C.N, "AIFO 2-Step 10K", range(1061, 1067)
many, _ = C.runner()
a = R.setup()[n]
CS = (0, 1, 2, 3, 4, 5, 8)
r = many([(n, replace(a, com=float(c)), 0, "66", q, s) for c in CS for q in N.POOLS for s in SS])
for c in CS:
    for q in N.POOLS:
        print(f"${c} a lot (contract 1) {q}: {C.show(r(n, replace(a, com=float(c)), 0, '66', q, SS))}")
