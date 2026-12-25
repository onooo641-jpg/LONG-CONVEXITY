"""How the first payout date is made up, $10K accounts at the adopted settings. uv run python -u -m scripts.first_month_20261225"""
import numpy as np

import scripts.cfdstate_20261225 as C

R, N, FP, SS = C.R, C.N, C.FP, range(1071, 1075)
many, a = C.runner()
now = {FP: a[FP], **{n: x for n, x in R.setup().items() if n in ("AIFO 2-Step 10K", "Finotive 1-Phase 10K", "CMC Direct 10K")}}
r = many([(n, x, z, "66", q, s) for n, x in now.items() for z in (0, 1) for q in N.POOLS for s in SS])
for n, x in now.items():
    for z, t in enumerate(("slow", "quick")):
        for q in N.POOLS:
            d = r(n, x, z, "66", q, SS)[:, 2]
            print(f"{n:22s} {t:5s} {q}: first money within 30 days {np.mean(d <= 30):5.1%}, 45 {np.mean(d <= 45):5.1%}, 60 {np.mean(d <= 60):5.1%}, 90 {np.mean(d <= 90):5.1%}; typical {N.med(d):.0f}, fastest 1 in 20: {np.quantile(d, .05):.0f}")
