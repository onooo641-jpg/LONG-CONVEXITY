"""First payout of the adopted FundingPips $10K plan under the official rules: size, days, fees paid before it. uv run python -m scripts.fp10k_firstpay_20261225"""
import numpy as np

import scripts.fp10k_20261225 as N

if __name__ == "__main__":
    N.load()
    a = N.Arm(er=.017, m2=.01, pause=.03, nwait=True, levc=15.8)
    ends = {"slow": a, "quick": N.replace(a, **N.QUICK)}
    r = N.many([(x, "66", q, s) for x in ends.values() for q in N.POOLS for s in range(231, 243)])
    for q in N.POOLS:
        for t, x in ends.items():
            o = np.concatenate([r[(x, "66", q, s)] for s in range(231, 243)])
            k = np.isfinite(o[:, 2])
            p = lambda c: " / ".join(f"{np.percentile(o[k, c], z):,.0f}" for z in (10, 25, 50, 75, 90))
            print(f"{q} {t}: paid at all {k.mean():.1%} | size 10/25/50/75/90% {p(6)} | day {p(2)} | fees before {p(1)} | covers the fees so far {np.mean(o[k, 6] >= o[k, 1]):.0%} | in profit after year 1 {np.mean(o[:, 4] > 0):.1%}")
