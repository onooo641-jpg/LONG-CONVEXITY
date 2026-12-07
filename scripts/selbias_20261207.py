"""SELBIAS (docs/PREREG_SELBIAS_20261207.md): does ranking #868 settings on 2016-23 predict 2024-26, and what should a
setting picked that way be expected to make?

    uv run python -m scripts.selbias_20261207 | tee docs/jx_runs/selbias_20261207.txt
"""
import glob
import json

import math

import numpy as np
import pandas as pd


def spearmanr(a, b):
    """Spearman rho; two-sided p from the normal approximation z = rho * sqrt(n - 1) (n = 1,000)."""
    rho = float(pd.Series(a).rank().corr(pd.Series(b).rank()))
    return rho, math.erfc(abs(rho) * math.sqrt(len(a) - 1) / math.sqrt(2))

W_KW = {"lookback_candles": 6, "min_penetration": 2.0, "confirm_within_bars": 45, "min_fvg_size": 0.5, "entry_at": "mid",
        "stop_buffer_points": 0.5, "target_r": 0.5, "max_risk_points": 60.0}
CORRECTED_W = {"Lucid": 14531, "Topstep": 10210}
ORIGINAL_1300 = {"Lucid": 9583, "Topstep": 5349}
FIRMS = ("Lucid", "Topstep")


def main():
    rows = [json.load(open(f)) for f in sorted(glob.glob("data/cache/combo868/combo_*.json"))]
    S = np.array([min(r["ev"][f]["SEARCH"] + r["ev"][f]["VALIDATE"] for f in FIRMS) for r in rows])
    H = np.array([min(r["ev"][f]["HOLDOUT"] for f in FIRMS) for r in rows])
    HF = {f: np.array([r["ev"][f]["HOLDOUT"] for r in rows]) for f in FIRMS}
    wi = next(i for i, r in enumerate(rows) if r["kw"] == W_KW)
    order = np.argsort(-S)
    top5, top1 = order[:50], order[:10]
    rho, p = spearmanr(S, H)
    print(f"SELBIAS: {len(rows)} #868 settings (pre-AUDITW model, $/yr, one account)\n")
    print(f"1. Spearman(rank score 2016-23, HOLDOUT 2024-26) = {rho:.3f}, p = {p:.2g}")
    print(f"2. median HOLDOUT (min over firms): all ${np.median(H):,.0f} | top 5% ${np.median(H[top5]):,.0f} | "
          f"top 1% ${np.median(H[top1]):,.0f}")
    print(f"3. W: rank by score {int(np.where(order == wi)[0][0]) + 1} of {len(rows)}; HOLDOUT ${H[wi]:,.0f}; percentile among all "
          f"{(H < H[wi]).mean():.0%}, among top 5% {(H[top5] < H[wi]).mean():.0%}")
    print("4. Selection haircut per firm (1 - top-5% median HOLDOUT / W's HOLDOUT), applied to W's corrected strict HOLDOUT:")
    flag = False
    for f in FIRMS:
        cut = 1 - np.median(HF[f][top5]) / HF[f][wi]
        exp = CORRECTED_W[f] * (1 - cut)
        below = exp < ORIGINAL_1300[f]
        flag |= below
        print(f"   {f:<8} W ${HF[f][wi]:,.0f}, top-5% median ${np.median(HF[f][top5]):,.0f}, haircut {cut:.0%} -> "
              f"expected ${exp:,.0f}/yr (his original at $1,300: ${ORIGINAL_1300[f]:,}){'  BELOW' if below else ''}")
    ok = rho > 0 and p < 0.01 and np.median(H[top5]) > np.median(H)
    print(f"\nPass (ranking on 2016-23 carries information): {'YES' if ok else 'NO'}")
    print(f"Decision: {'FLAG to Jx: W edge over his original within selection luck' if flag else 'W stays; plan on the haircut figures'}")


if __name__ == "__main__":
    main()
