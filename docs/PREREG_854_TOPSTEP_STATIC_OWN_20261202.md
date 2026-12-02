# PREREG #854 (2026-12-02): Jx's own streams on Topstep's Static-drawdown Combines (Topstep Labs, on sale any time)

**Why.**
- Topstep Labs sells Static Combines (25K–150K) any time, up to 5 of each a month (Labs page 15520357).
- Prop search 2 Stage C2: the 100K and 150K pay coin flips well (median $17–30K per decade, 89–91% positive); they failed
  only the dip bar.
- Topstep allows bots run from the trader's own device. Own streams avoid the shared-strategy question (Q1).
- This is the use of Topstep's 5 funded slots if the friend's strategy is not allowed there.

**Rule.**
- `static_combine(ts, size, path)` from `scripts/prop_search2_c2_20261126.py`:
  - official parameters, static MLL in both phases;
  - 55% Combine consistency;
  - Standard or Consistency payout path;
  - real-time loss limit.
- DLL as a per-trade cap ($1,000 in $900-risk units, as Stage C2).
- #829's five streams, 5 accounts, trades scaled to 0.45 × MLL (50K $900, 100K $1,800, 150K $2,700) with
  `radar_price.scaled`.
- Sizes 50K, 100K, 150K × Standard / Consistency. JUDGED 2021–26 and HOLDOUT.

**PASS (per product)** — all of:
1. 2021–26 ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash ≤ $10,000;
4. VALIDATE coin-flip median > 0 (200 runs, seed 1).

Usable only within Topstep's 5-XFA limit, so it competes with the friend's line.

```
uv run python -m scripts.topstep_static_854_20261202 | tee docs/jx_runs/topstep_static_854_20261202.txt
```
