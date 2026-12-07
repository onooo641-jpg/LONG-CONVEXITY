"""FILLBAR-B pilot (docs/PREREG_FILLBAR_B_20261207.md, addendum A): 25% sample of ambiguous trades, kill-only.

    uv run python -m scripts.fillbar_b_pilot_20261207 | tee docs/jx_runs/fillbar_b_pilot_20261207.txt
"""
import math

import numpy as np
import pandas as pd

import scripts.audit_w_20261207 as A
from scripts.fillbar_b_20261207 import CACHE, PUB, verdicts

DRAWS = 20


def wilson(k, n, z=1.96):
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def rescore(k, taf_idx):
    a = pd.read_parquet(CACHE / f"{k}_allow.parquet")
    c = pd.read_parquet(CACHE / f"{k}_certain.parquet")
    t = pd.concat([a.loc[[i for i in a.index if i in taf_idx]],
                   c.loc[[i for i in c.index if i not in taf_idx]]]).sort_values("exit_ts").reset_index(drop=True)
    return A.evaluate(t, A.FIRMS_COST, True)


def main():
    from ict import data as D
    m = pd.read_csv(PUB / "fillbar_b_minutes.csv", parse_dates=["minute"])
    ticks = pd.read_parquet(PUB / "fillbar_b_ticks_pilot.parquet")
    s = pd.concat([g.sample(frac=0.25, random_state=1) for _, g in m.groupby("model")])
    v = verdicts(s, ticks, D.load("1m"))
    print("FILLBAR-B PILOT (25% sample, kill-only): fill-bar order from Dukascopy Nasdaq-100 CFD ticks\n")
    cells = [(f, p) for f in A.FIRMS_COST for p in ("2016-26", "HOLDOUT")]
    kill = False
    for k, name in (("W", "W"), ("orig", "His original at $1,300")):
        vk = v[v.model == k]
        rs = vk[vk.verdict != "UNRESOLVED"]
        n_taf = int((rs.verdict == "TAF").sum())
        lo, hi = wilson(n_taf, len(rs))
        agree = (rs.verdict == rs.secondary).mean() if len(rs) else float("nan")
        p = n_taf / len(rs) if len(rs) else float("nan")
        print(f"{name}: sampled {len(vk)}; resolved {len(rs)} ({len(rs) / max(len(vk), 1):.0%}); target AFTER fill "
              f"{n_taf} = {p:.0%} (95% {lo:.0%}-{hi:.0%}); secondary agrees {agree:.0%}; unresolved "
              f"{vk[vk.verdict == 'UNRESOLVED'].secondary.value_counts().to_dict()}")
        known = dict(zip(rs.i.astype(int), rs.verdict))
        all_i = m.loc[m.model == k, "i"].astype(int).to_numpy()
        rng = np.random.default_rng(1)
        res = []
        for _ in range(DRAWS):
            taf = {i for i in all_i if (known[i] == "TAF" if i in known else rng.random() < p)}
            res.append(rescore(k, taf))
        print("  imputed $/yr (median, min-max of 20 draws), 2016-26 | HOLDOUT:")
        for f in A.FIRMS_COST:
            row = []
            for per in ("2016-26", "HOLDOUT"):
                x = np.array([r[f][per] for r in res])
                row.append(f"{np.median(x):,.0f} ({x.min():,.0f}-{x.max():,.0f})")
            print(f"    {f:<8} " + " | ".join(row))
        if k == "W":
            rng = np.random.default_rng(2)
            taf = {i for i in all_i if (known[i] == "TAF" if i in known else rng.random() < hi)}
            up = rescore(k, taf)
            print("  at the upper 95% TAF bound: " + " || ".join(f"{f} {up[f]['2016-26']:,.0f} / {up[f]['HOLDOUT']:,.0f}"
                                                               for f in A.FIRMS_COST))
            kill = any(up[f][per] < 3000 for f, per in cells)
        print()
    print("Pilot decision: " + ("W STAYS WITHDRAWN (kill-only rule met)" if kill else
                                "no early decision; the full test decides"))


if __name__ == "__main__":
    main()
