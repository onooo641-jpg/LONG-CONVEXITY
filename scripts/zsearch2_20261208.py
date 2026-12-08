"""ZSEARCH2: a statistical second search on Z's code (docs/PREREG_ZSEARCH2_20261208.md).

    uv run python -m scripts.zsearch2_20261208 --stage 0 | tee docs/jx_runs/zsearch2_stage0_20261208.txt
    uv run python -m scripts.zsearch2_20261208           | tee docs/jx_runs/zsearch2_20261208.txt
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
C875_DIR = ROOT / "data" / "cache" / "combo875"
Z_ONE = {"Lucid": {"SEARCH": 1479.0, "VALIDATE": 1976.0, "HOLDOUT": 5171.0}}   # orig1300 row, friend_combo_875 output
YRS = {"SEARCH": 5.0, "VALIDATE": 3.0, "HOLDOUT": 2026.83 - 2024.0}


def rank(x):
    return np.argsort(np.argsort(x)).astype(float)


def spearman(a, b, n=2000, seed=1):
    ra, rb = rank(a), rank(b)
    r = float(np.corrcoef(ra, rb)[0, 1])
    rnd = np.random.default_rng(seed)
    null = np.array([np.corrcoef(ra, rnd.permutation(rb))[0, 1] for _ in range(n)])
    return r, float((np.abs(null) >= abs(r)).mean())


def stage0() -> bool:
    rows = [json.loads(f.read_text()) for f in sorted(C875_DIR.glob("combo_*.json"))]
    lu = [r["ev"]["Lucid"] for r in rows]
    past = np.array([(e["SEARCH"] * YRS["SEARCH"] + e["VALIDATE"] * YRS["VALIDATE"]) / 8.0 for e in lu])
    hold = np.array([e["HOLDOUT"] for e in lu])
    val = np.array([e["VALIDATE"] for e in lu])
    srch = np.array([e["SEARCH"] for e in lu])
    print(f"ZSEARCH2 Stage 0: does picking settings have skill? {len(rows)} corrected-engine settings, Lucid one account,"
          " worse of on-time and 1 min late, $/yr\n")
    for lab, a, b in (("2016-20 -> 2021-23", srch, val), ("2021-23 -> 2024-26", val, hold), ("2016-23 -> 2024-26", past, hold)):
        r, p = spearman(a, b)
        print(f"  rank correlation {lab}: rho {r:+.3f} (permutation p {p:.3f})")
    r, _ = spearman(past, hold)
    top = np.argsort(-past)[:50]
    z = (Z_ONE["Lucid"]["SEARCH"] * 5 + Z_ONE["Lucid"]["VALIDATE"] * 3) / 8
    print(f"\n  2024-26: top 50 by 2016-23 mean ${hold[top].mean():,.0f} | all 1,000 mean ${hold.mean():,.0f}"
          f" | median ${np.median(hold):,.0f} | Z ${Z_ONE['Lucid']['HOLDOUT']:,.0f}")
    print(f"  2016-23: top 50 mean ${past[top].mean():,.0f} | all mean ${past.mean():,.0f} | Z ${z:,.0f}")
    print(f"  settings beating Z in 2024-26: {(hold > Z_ONE['Lucid']['HOLDOUT']).mean():.0%} of all; "
          f"{(hold[top] > Z_ONE['Lucid']['HOLDOUT']).mean():.0%} of the top 50")
    for q in (10, 25, 50, 100, 200):
        t = np.argsort(-past)[:q]
        print(f"    top {q:>3} by 2016-23: 2024-26 mean ${hold[t].mean():>7,.0f}")
    kill = r < 0.10 or hold[top].mean() <= hold.mean()
    print(f"\nSTAGE 0: {'KILL picking one best setting (B1, B2)' if kill else 'selection shows skill: B1, B2 continue'};"
          " the neighbour ensemble (A) runs regardless")
    return kill


if __name__ == "__main__":
    if "--stage" in sys.argv and sys.argv[sys.argv.index("--stage") + 1] == "0":
        stage0()
