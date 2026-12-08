# #880 Cancel the entry once price reaches the target first (pre-registered 2026-12-08)

## Why
FILLBAR-B showed that in about 74–78% of W's and the original's same-minute trades the target printed before the entry
filled. Neither the friend's strategy nor the engine cancels a resting entry once the target has traded, so the order fills
after the move it was waiting for has happened. Jx approved testing a cancel rule (2026-12-08; the friend gave full
permission to change his strategy, provided nothing is erased). The rule is a new engine switch,
`BacktestConfig.cancel_if_target_first` (default `"off"`, so every existing result is unchanged; tests in
`tests/test_cancel_target_first.py`).

## Rule variants (all on top of the #875 pipeline: AUDITW C1–C5, strict fills, `certain_only`)
| Variant | What is cancelled |
|---|---|
| K0 | nothing (current) |
| K1 `prior_bars` | entries whose target traded in any bar before the fill bar (order known from 1-minute bars) |
| K2 `prior_and_fill_bar` | K1, plus entries whose fill bar touched the target when the fill was not certain at the open (cancels all of them: conservative, since about a quarter of those were real wins) |
| K3 tick-true (best estimate of the live rule) | K1, then for each same-minute case the Databento verdict decides: target before fill → cancelled; target after fill → kept as a target win. Only for the on-time book; the 1-minute-late book uses K2 (no verdicts for late fills) |

K3 uses `data/public/fillbar_b_verdicts_nq.csv` (W and the original, matched by model and fill minute). A same-minute case
without a verdict falls back to K2's treatment.

## Strategies, firms, windows
- W and his original, each at $1,300 (the adopted risk; #877 Part A).
- Lucid and Topstep as `A.FIRMS_COST`; one account each.
- SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (kill-only), EARLY 2010-06..2015-12 (information).
- Each window is the worse of on-time and 1 minute late, as #875.

## Decision (per strategy and firm)
- **Adopt** the cancel rule (K3 as the live rule, K2 as its conservative bound) only if K2 and K3 both have SEARCH ≥ K0's
  and VALIDATE ≥ K0's, and K3's HOLDOUT ≥ K0's HOLDOUT (kill-only).
- Report the share of trades cancelled and the average K0 result of the cancelled trades (do late entries lose on average?).
- No PASS from history: an adopted rule goes to the forward log as a new variant before any live use.

## When each input is known
The target is set with the order (from the setup, before the order is live). The cancel decision uses only prices after
the order goes live and before it fills. K3's verdicts are what the live price feed would show at that moment
(trade-by-trade order within the minute).

## Execution
`uv run python -m scripts.cancel_880_20261208 | tee docs/jx_runs/cancel_880_20261208.txt`; re-run once and confirm
identical; ledger CAN880; CANDIDATES #880.

## Result (2026-12-08; `docs/jx_runs/cancel_880_20261208.txt`, re-run identical)
**Keep both strategies as they are (no cancel), at both firms.**

**How much the rule cancels.** Most of the friend's fills come after price has already traded at the target: K1 (target in
an earlier bar) cancels **83% of W's trades** and 60% of the original's; K2 cancels 88% and 61%.

**What those trades are worth.** On their own, the cancelled trades lose on average: W −$57/trade (total −$94K over
2016–26); the original −$111/trade (total −$147K). Removing them still makes every prop result worse, because the few trades
left (W about 21 a year) are too rare to pass evaluations and earn payouts against the fixed monthly and API costs.

$/yr SEARCH / VALIDATE / HOLDOUT (worse of on-time and 1 min late):

| | K0 (current) | K2 | K3 (tick-true) |
|---|---|---|---|
| W at Lucid | −$137 / $5,542 / $3,370 | −$748 / −$882 / $462 | −$748 / −$882 / $110 |
| W at Topstep | −$312 / $3,256 / $607 | −$851 / −$912 / −$630 | −$851 / −$961 / −$630 |
| Original at Lucid | $1,479 / $1,976 / $5,171 | −$577 / −$157 / $5,437 | −$577 / −$184 / $5,437 |
| Original at Topstep | −$273 / $117 / $2,199 | −$363 / −$837 / $1,020 | same as K2 |

The Databento verdicts settled 87 of W's same-minute cases (66 target first, 18 fill first, 3 none) and 25 of the
original's.

**What it means.** The friend's prop results depend on trade frequency, including many entries filled after the move.
There is no simple rule that keeps the frequency and drops the late fills. The engine switch stays in the code, default
`"off"`, so nothing existing changed.
