# PREREG #881 (2026-12-08): start-up cash for the own streams on LucidFlex 50K

**Why.** Jx: "$274 was enough for 55% of Lucid funding before, what about now?" BUDGETW (2026-12-07) measured that figure
($276 covers 55% of starts) for the friend's W on one Lucid account. The plan now runs Jx's own #829 streams on 5 Lucid
accounts, so the same budget question is asked for that plan.

## Book (unchanged from #879 S50)
- #829 own streams (NQ ASIA/LONDON/NY, ES NY/LONDON), through entries, `certain_only`, AUDITW C1–C5.
- Anti-hedge filter against W at Topstep, as #877/#879.
- $1,300 risk, #850 commission (`C850.recost(.., "A")`), DLL $1,200 cap.
- `scripts/lucid_live_843_20261201` rules: LOCK_FIRST, move-to-live at the first payout 5.

## Method (same as BUDGETW)
- One start on the 1st of each month, 2016-01..2025-10 (118 starts).
- `L.plan` is run from each start date. All input trades enter after the start, so nothing from later is used.
- Measure the deepest cumulative cash position from that start (fees, resets, commission; before FX and CrossTrade).
- CrossTrade ($49/mo) is added separately as months elapsed until the deepest point.
- Reported for:
  - **(a)** one account (each stream on its own, pooled across streams);
  - **(b)** the full 5-account plan.
- Reported figures:
  - the cash covering 50/55/75/90% of starts and the worst;
  - the days to the first payout;
  - the net after 12 months.

Information only, no pass/fail; it sets the cash Jx prepares.

`uv run python -m scripts.budget_own_881_20261208 | tee docs/jx_runs/budget_own_881_20261208.txt`. Re-run once, identical.

## Result (2026-12-08; `docs/jx_runs/budget_own_881_20261208.txt`, re-run identical)
| Cash covering | 55% of starts | 90% | worst |
|---|---|---|---|
| W, 1 Lucid account (BUDGETW, before) | $276 | $606 | $1,034 |
| Own streams, 1 account, fees only | $881 | $2,688 | $4,888 |
| **Own plan, 5 accounts, fees only** | **$1,378** | **$3,445** | **$6,558** |
| Own plan, 5 accounts, incl. CrossTrade $245/mo | $3,236 | $5,880 | $9,942 |

- Starts in 2024–25 only (5 accounts, fees only): 55% $1,816, 90% $3,446, worst $4,566.
- Plan: first payout at a median of 58 days. The net after 12 months (after CrossTrade) has a median of $5,540 and is
  below $0 in 31% of starts.
- **A single own stream is weak:** its first payout takes a median of 229 days, and its 12-month net has a median of $88.
  It works as a 5-account plan, not as one account.
- **Note:** #879's "cash $5.8K" was the largest peak-to-trough drop inside each window. This table measures the drop from
  a cold start, which also includes CrossTrade.
