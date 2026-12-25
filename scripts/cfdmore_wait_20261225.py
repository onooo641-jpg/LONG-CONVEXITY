"""CFDMORE: does the gain depend on how many working days the funded account takes to open? uv run python -m scripts.cfdmore_wait_20261225"""
from dataclasses import replace

import numpy as np

import scripts.fp10k_20261225 as N
from scripts.cfdmore_20261225 import BASE

if __name__ == "__main__":
    N.load()
    T, SS = replace(BASE, p3=.12, rf3=.025, er3=.026, m3=.01), range(411, 415)
    W = range(8)
    r = N.many([(replace(a, wait=w), "66", q, s) for a in (BASE, T) for w in W for q in N.POOLS for s in SS])
    for q in N.POOLS:
        g = []
        for w in W:
            b, t = (np.concatenate([r[(replace(a, wait=w), "66", q, s)] for s in SS]) for a in (BASE, T))
            g.append(t[:, 0].mean() / b[:, 0].mean() - 1)
            print(f"{q} opens after {w} working days | today {b[:, 0].mean():5,.0f} | new {t[:, 0].mean():5,.0f} | {g[-1]:+.1%} | year 1 {np.median(b[:, 4]):5,.0f} -> {np.median(t[:, 4]):5,.0f}")
        print(f"{q} average gain {np.mean(g):+.1%}, lowest {min(g):+.1%}, highest {max(g):+.1%}")
