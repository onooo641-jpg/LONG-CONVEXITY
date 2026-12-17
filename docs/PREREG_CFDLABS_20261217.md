# PREREG CFDLABS (2026-12-17): FundingPips 1 Step Labs instead of 1-Step Flex

Question: FundingPips 1-Step Flex funded accounts trade indices at effectively 1:5 (dynamic leverage). 1 Step Labs keeps
1:20 on Evaluation and Master. Does a Labs-based book beat the confirmed-rules book (FP Flex x3 + Funded Squad x2 + Goat,
$129,105/yr 2024-26, cash $14,359)?

Rules (official help article "1 Step Labs", edited 2026-11-24, render cfd65): 100K; one phase, 5% target; daily loss 1%
of the day's opening balance/equity including open losses (modelled: worst open loss + cost >= 1% = breach); max loss 3%
trailing with end-of-day balance/equity, locking at the starting balance (modelled with the engine's trailing floor that
moves with the best open profit: pessimistic); same on Master; Master: no overnight (we are flat 15:55), profit of
trades opened/closed within 5 min of high-impact news deducted (engine's news rule); rewards daily at 85%: the account
must be >= 3% up, the day must be >= $200 up, each request is $1,000 and 2% always stays (modelled: after a trade, if
funded balance >= $3,000 and the trade made >= $200, pay $1,000 x 85%, at most once a day); up to 5 Labs accounts (own
$500K allocation). Leverage 1:20. Fee: list price not readable (fundingpips.com returned 429); PropFirmMatch (third
party) lists $99 for 100K (likely a discount). Priced at $99, $300 and $500; judged at $500.

Decisions (all on 2016-23 only): risk per trade r in {0.40%, 0.50%, 0.60%, 0.75%} and the setting from the CFDBEST grid
(650 cells) chosen jointly by the best mean of the 3 worst calendar years 2016-23 of one Labs account at fee $500.
Inputs known at each decision: entry/stop/target as CFDBEST (signal bar close, median 20-day range known that morning).

Reported: per account $/yr 16-20 / 21-23 / 24-26 and cash at the three fees; books (a) Labs x3 + FS x2 + Goat and
(b) Labs x5 + FS x2 + Goat, vs the current book, windows and cash.
Verdict: BETTER if book (a) at fee $500 has 2024-26 >= 1.10 x 129,105 and cash 2024-26 <= $15,000; (b) reported as
context with its cash. Re-run once if BETTER.

Command: `uv run python -u -m scripts.cfdlabs_20261217` -> docs/jx_runs/cfdlabs_20261217.txt
