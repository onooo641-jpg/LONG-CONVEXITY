"""CFDOOS decisions (docs/PREREG_CFDOOS_20261221.md) on the 2021-23 US100 tick replay with the bot's quote rule.

Run: uv run python -u -m scripts.cfdoos_20261221
"""
from __future__ import annotations

import pandas as pd

CSV = "data/public/cfdoos_us100_eaquote.csv"
YEARS = ("2021", "2022", "2023")
TESTS = [  # (account, rule, h2, current, candidates, kind)
    ("Finotive 1-Phase", "OD575", 0, "A1", ["A1_C1.25", "LM60_C1.25"], "adopt"),
    ("FundingPips 1-Step Flex", "OD575", 0, "A1", ["LB60"], "adopt"),
    ("WSFunded Ultra (keeps LB60?)", "OD575", 1, "A1", ["LB60"], "confirm"),
    ("Finotive 1-Phase Pro (keeps LB60?)", "OD575", 0, "A1", ["LB60"], "confirm"),
]


def main():
    f = pd.read_csv(CSV)
    f["y"] = f.date.str[:4]
    print(f"CFDOOS: US100 ticks {f.date.min()} .. {f.date.max()}, bot quote rule; mean R per trade\n")
    for acct, rule, h2, cur, cands, kind in TESTS:
        g = f[(f.rule == rule) & (f.h2 == h2)]
        r = lambda v: g[f"pts_{v}"] / g.S
        row = lambda v: [r(v)[g.y == y].mean() for y in YEARS] + [r(v).mean()]
        print(f"{acct}  ({rule} h2={h2}, n {len(g)})")
        print(f"   {'':12s} " + " ".join(f"{y:>8s}" for y in YEARS) + f" {'2021-23':>8s}")
        base = row(cur)
        print(f"   {cur:12s} " + " ".join(f"{x:+8.4f}" for x in base))
        ok = {}
        for v in cands:
            x = row(v)
            wins = sum(a > b for a, b in zip(x[:3], base[:3]))
            ok[v] = (x[3] > base[3] and wins >= 2, x[3])
            print(f"   {v:12s} " + " ".join(f"{a:+8.4f}" for a in x) + f"   beats {cur} in {wins}/3 years, overall "
                  f"{'yes' if x[3] > base[3] else 'no'}")
        if kind == "adopt":
            q = [v for v in cands if ok[v][0]]
            pick = max(q, key=lambda v: ok[v][1]) if q else None
            print(f"   -> {'ADOPT ' + pick if pick else 'keep ' + cur}\n")
        else:
            v = cands[0]
            x = row(v)
            losses = sum(a < b for a, b in zip(x[:3], base[:3]))
            revert = x[3] < base[3] and losses >= 2
            print(f"   -> {'REVERT to market entry' if revert else 'keep ' + v}\n")


if __name__ == "__main__":
    main()
