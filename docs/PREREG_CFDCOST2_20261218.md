# PREREG CFDCOST2 2026-12-18: re-pick the CFD stop/target settings at real costs

Written before any run.

## Why
The tick replay (CFDFILLS) puts the real cost per trade at about 3 points, against the model's ~1.5-1.9:
- prop-firm US100 spread of 2.0-2.4 points (PropFirmMatch);
- stop fills about 0.9 points past the stop on average.

The settings (stop f × 20-day median range, target k × stop) were chosen at the model cost. A cost that is fixed in
points weighs less on a wider stop.

## Question
At about 2x the model cost, does a different f/k earn more per account than the adopted f = 0.125 / k = 8?

## Data and rule
- Same engine as CFDAUDIT/CFDFILLS: NQ 1-minute bars, `CI.score`, the adopted entry time and hold per account, and the
  adopted evaluation risk.
- Accounts: the 7 on the dashboard (Finotive Pro, Finotive, Hola Fly as context, FundingPips, FunderPro, WSFunded,
  Funded Squad).
- Grid: f in {0.10, 0.125, 0.15, 0.175, 0.20} × k in {6, 8, 10}, at cost_mult = 2.0.
- Selection uses only 2016-23: per account, the setting with the highest mean of its 3 worst calendar years 2016-23
  (`w3`, the CFDBEST rule). Ties go to the adopted setting.
- Judgement on 2024-26 $/yr at cost_mult = 2.0, chosen setting vs adopted setting.

## Pass
An account's new setting is adopted if:
- its 2024-26 $/yr is at least 1.10x the adopted setting's;
- its 2016-20 is not negative;
- it also earns at least as much at cost_mult = 1.0 in 2024-26 (no loss if costs turn out lower).

Otherwise the adopted setting stays. No change is decided by looking at 2024-26 for the choice.

## Not covered
Days where the CFD price touches the stop but NQ does not. These were about 60% of the tick drop and cannot be modelled
on NQ bars.

Command: `uv run python -u -m scripts.cfdcost2_20261218 | tee docs/jx_runs/cfdcost2_20261218.txt`

## Result (2026-12-18, re-run identical)

| Account | Chosen on 2016-23 | 2024-26 at 2x cost, adopted → chosen | Verdict |
|---|---|---|---|
| Finotive Pro | f0.125 k8 | 25,264 (same as adopted) | KEEP |
| Finotive | f0.125 k8 | 27,174 (same as adopted) | KEEP |
| Hola Fly | f0.125 k10 | 25,197 → 21,556 | KEEP |
| FundingPips | f0.10 k10 | 18,818 → 14,557 | KEEP |
| FunderPro | f0.10 k10 | 28,683 → 20,359 | KEEP |
| WSFunded | f0.10 k10 | 30,656 → 29,600 | KEEP |
| **Funded Squad** (OD590 H2) | **f0.15 k8** | **7,159 → 21,829 (3.05x)** | **ADOPT** |

Funded Squad's chosen setting at 1x cost:
- 2024-26: 28,295 vs 20,220;
- 2016-20: 20,567 at 2x cost;
- cash (max hole 2021-26): 5,832 vs 10,935, ratio 4.9x vs 1.8x.

Caution: the Funded Squad grid is noisy. The adopted cell is a dip among its neighbours at 2x cost.

The new setting has no tick replay; the tick table covers f 0.125 only. The EA setting changes to `InpF` 0.15 for
Funded Squad only (`docs/CFD_EA_SETUP.md`).

Outputs: `docs/jx_runs/cfdcost2_20261218.txt`; the cash figures come from the same engine (cash_one pattern).
