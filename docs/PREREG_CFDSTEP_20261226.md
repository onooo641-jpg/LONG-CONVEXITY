# CFDSTEP (26 Dec 2026): one account, replaced by a bigger one from payouts

Jx: "I primarily want to improve on 1 account now not when 2 accounts."
**Idea.** Start with the $10K account exactly as now. Never more than one account. When it fails (it must be bought again anyway) and payouts minus all fees are high enough, buy the same firm's $100K instead. When that fails: $100K again if the money is still there, else $10K. Nothing changes before the first payout, so first payout day cannot improve here; own cash must not rise.
**Known at the decision:** the money received and paid until the failure. **Rule:** buy the $100K if payouts minus fees, after paying it, stay at least M x its fee. M = 0, 1, 2.
**Data and engine:** eleven firms; $10K and $100K accounts with their present settings and present official prices (FundingPips $77 / $111 and $666), limits including trade costs, 1% limits at FXIFY and Blueberry Flex, 57% edge and 1 point worse. Each size looks at its own cash flow for its size steps. The baseline must reproduce the adopted simulator exactly.
**Stage 1 (2016-23, slow, seeds 411-412):** `cfdfair.worse()` empty and profit +10% or more; the best M per firm goes on.
**Stage 2 (seeds 413-416):** all four cells `worse()` empty and +10%, profit with the full and bad edge not lower. Shown, not a criterion: the bad-case fall of money already earned, and the share of 2.8-year histories that end below the $10K account's result. Passes are repeated.
**Rules check:** one account at a time, no extra accounts, no copying; sizes are the firms' normal products. A bigger account is a bigger payout request: more likely to be looked at (not priced).

Before any run: at FXIFY ($200K, $5 + $1,029 on passing) "its fee" means both together.

## Stage 1 result
Profit x2 to x8 everywhere, same first payout day, but `worse()` is empty only at Blueberry Flex (M 2) and FXIFY (M 1). Elsewhere the first year is lower or own cash higher: one jump from $10K to $100K takes a $450-$835 bite out of the first payouts.

## Second look (declared as such, written before running): climb in steps
Rungs $10K, $25K, $50K, $100K. When the account fails, buy the largest size whose price p leaves at least M x p of the payouts-minus-fees after paying it; $10K otherwise. So at most 1/(1+M) of what has been earned is spent on one purchase. M = 2, 4, 8.
$25K and $50K use the $100K settings and rules (all percentages) and the list prices in `scripts/cfdbestsize_20261224.py`; Blueberry's reset is 2 x the price, firm minimum payouts in dollars are rescaled. FundingPips $25K/$50K: 5x funded limit as at $100K, which is lower than their lot tiers allow, so cautious.
Stage 1 seeds 421-422 (2016-23, slow), stage 2 seeds 423-426, same bars. **Tie-break fixed now:** best profit among the M that are "not worse". No third look at this idea.

## Second look, stage 1 result: PICK only at Blueberry Flex (M 2), FXIFY and FTMO (M 8)
At FundingPips, Finotive, Blueberry Prime, WSFunded, BrightFunded, AIFO and CMC the careful version (M 8) fails on one point only: the typical first year is 2% to 10% lower, because part of the first payouts buys the bigger account before it pays back. **By the rule that is a FAIL there; no third look and no loosened bar.**
## Information run for Jx's decision (written before running, nothing chosen from it)
M = 8 at all eleven, seeds 423-426, slow, both markets, 57% and bad edge. Shown: profit a year, own cash, first payout day, year 1, year 2, losing first years, bad-case fall, share of histories that end below the $10K account. It is offered as an OPTION ("year 1 a little lower, later years higher"), never as a pass.

## Results (26 Dec 2026)
Stage 2: FTMO M 8 **PASS** (typical second year unchanged, the gain is in the average); FXIFY FAIL (bad edge 2024-26), Blueberry Flex M 2 FAIL (first year). Information run M 8: `docs/jx_runs/cfdstep_info_20261226.txt`, shown to Jx as an option.
