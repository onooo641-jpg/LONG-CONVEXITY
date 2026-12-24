"""CFDSECOND: choice on 2016-23, check on 2024-26, Venus break-even (reads data/cache/cfdsecond_*.npy written by scripts.cfdsecond_20261224)."""
import os

import numpy as np

import scripts.cfdsecond_20261224 as S

T, SEEDS = os.environ.get("SECOND", ""), (3, 4) if os.environ.get("SECOND") else (1, 2)
N, ST = list(S.VAR), np.array(S.E.STARTS)
print("starts", ST, "| rule uses $1,000 to $5,000")
for q in ("16-23", "24-26"):
    a = [np.load(f"data/cache/cfdsecond{T}_{q}_{s}.npy") for s in SEEDS]                      # history, plan, start, (year 1, two years)
    bl = [(x[:, :, :, 1] < -.5 * ST).mean(0) * 100 for x in a]
    print(f"\n{q}: mean of two seeds; big loss % by start (mean of 4) | average year 1 minus base (mean of 4, error) | average two years minus base | year-1 median by start")
    for i, n in enumerate(N):
        b = N.index("base" + (" cap" + n.split(" cap")[1] if " cap" in n else ""))
        d1 = [(x[:, i, 1:, 0] - x[:, b, 1:, 0]).mean(1) for x in a]
        d2 = [(x[:, i, 1:, 1] - x[:, b, 1:, 1]).mean(1) for x in a]
        m = np.mean([np.median(x[:, i, :, 0], 0) for x in a], 0)
        L = np.mean([y[i] for y in bl], 0)
        print(f"  {n:15s} {'/'.join(f'{v:.1f}' for v in L)} ({L[1:].mean():.1f}, base {np.mean([y[b, 1:] for y in bl]):.1f}) | " + " , ".join(f"{d.mean():+,.0f} ({d.std() / 200 ** .5:,.0f})" for d in d1)
              + " | " + " , ".join(f"{d.mean():+,.0f} ({d.std() / 200 ** .5:,.0f})" for d in d2) + " | " + " / ".join(f"{v:,.0f}" for v in m))
    for k, t in () if T else ((0, "year 1"), (1, "two years")):
        g, l = (np.mean([(x[:, N.index(v), :, k] - x[:, 0, :, k]).mean(0) for x in a], 0) for v in ("Venus pays", "Venus refuses"))
        print(f"  Venus {t}: gain {np.round(g)}, loss {np.round(l)}, break-even chance {np.round(-l / (g - l) * 100)}%")
