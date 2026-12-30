# NEXTTRY (30 Dec 2026): when a $10K account fails, buy the next one at the firm where one try is worth most

**Jx:** "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too **for the first year**."

**New?** CFD154B compared single firms for both tries. NEXTFIRM changed the firm only after the first payout and was run for plan C only (killed). EXTRAS let the later accounts move to a stronger version, also only after a payout. Never tested: a different firm for the try after a failed one, before any payout, at the ten other accounts.

**Why it could work (description, 2016-23, slow, seeds 2721-2724, `scripts/pertry_20261230.py`).** One try each, with card and payout fees:

| One try at | Chance of a payout | Days to it | Lost try costs | First-year money x chance, minus lost tries |
|---|---|---|---|---|
| FundingPips | 48% | 50 | $79 | **$2,048** |
| AIFO | 33% | 39 | $81 | $1,519 |
| CMC | 24% | 17 | $124 | $1,382 |
| FTMO | 35% | 65 | $100 | $1,338 |
| Audacity | 21% | 38 | $81 | $1,268 |
| Finotive | 31% | 25 | $113 | $1,166 |
| WSFunded | 23% | 50 | $81 | $669 |
| Blueberry Prime | 21% | 57 | $115 | $668 |
| FXIFY | 40% | 98 | $37 | $634 |
| BrightFunded | 19% | 44 | $98 | $379 |
| Blueberry Flex | 28% | 93 | $159 | $201 |

**Plan C itself, stage 0:** no other firm's try is worth as much as FundingPips' own second one, which also costs $68 instead of $77. Killed at the desk, not run.

**Rule for the ten others.** One account at a time, own money and payouts as today. The first account is today's plan at that firm. Then:
- **A:** at its first failure the next account is FundingPips' $10K with all of plan C's rules, for good.
- **B:** only if no payout has been asked for yet; after a payout the firm's own plan goes on as today.

FundingPips' account takes over the money ahead (payouts arrived minus fees), payouts still on the way, and whether a payout has been made, because plan C's sizes depend on them. Its first account costs the full $77 (no reset discount).
**Known at the decision:** that the account failed, whether a payout was asked for, the money ahead.

**Data and costs:** two-year histories of random 4-week blocks, corrected engine (`COSTLIM=1`), 57% edge, 2.5% card fee on every purchase, $10 + 2% off every payout, no limit on the number of tries (own cash is an outcome).
**Measured on every history:** money after 365 days; day the first payout arrives (730 if none); own cash = lowest point of the money in the first 365 days; money after two years.

**Checks before any result:** (1) never leaving = today's plan, 0 differences at all eleven; (2) FundingPips handed over to FundingPips at each of the first failures, without reset discounts, = plan C uninterrupted, 0 differences; (3) the same check with the "payout made" flag dropped must show differences.

**Stage 1 (2016-23, slow, seeds 2741-2744, 1,000 histories), kill only:** an arm is out if first-year money on average is more than 2% lower, average own cash more than 2% higher, or the average day more than 2 days later.
**Stage 2 (seeds 2751-2754, 2,000 histories a cell, both markets, slow and quick).** PASS if in all four cells: first-year money, average and middle, not lower; average and typical day not later; share paid by day 45, 60, 90, 120, 180, 365 never more than 1 point lower; own cash average, typical and bad case (1 in 20) not higher; below zero after a year not more often; money after two years on average not lower. And at least one real gain in all four cells: first-year average +5%, average day 5 days sooner, or average own cash 5% lower. Full and bad edge (slow, both markets): first-year average not lower, average own cash not higher.
If both arms pass at an account, the one with the higher first-year average in the worst cell is used. No third arm, no other firm as the next one.
Passes are repeated identically.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nexttry_20261230 check | s1 | s2` -> `docs/jx_runs/nexttry_*_20261230.txt`

## Results (30 Dec 2026)
- **Checks (`nexttry_check_20261230.txt`):** never leaving = today's plan, 0 differences at all eleven; FundingPips handed over to FundingPips = plan C, 0 of 480; with the payout flag dropped 335 of 480 differ, so the check can fail. (The first run of the hand-over check showed 4 of 240 differences, all from plan C's own $111 account before the hand-over; that state is now carried over too. No result had been looked at.)
- **Stage 1 (`nexttry_s1_20261230.txt`):** both arms go on at Blueberry Flex, WSFunded, BrightFunded, FTMO. Killed: Finotive (money, days), Blueberry Prime (average day 9 later), FXIFY (own cash +8 to +10%), AIFO, CMC, Audacity (money, days).
- **Stage 2 (`nexttry_s2_20261230.txt`):** arm A **PASS** at Blueberry Flex (worst cell: first year +148%, 43 days sooner, own cash -39%), WSFunded (+43%, 6 days, -38%), BrightFunded (+104%, 7 days, -57%); at FTMO arm A FAILS (less money after two years) and arm B **PASSES** (+11%, 16 days, -25%). Used: A at the first three, B at FTMO.

## Amendment 1 (written after the results above and after a description run `two`, seeds 2761-2764; before anything below was run)
The tests above put no limit on the number of tries. Jx sets a fixed amount aside ("I'll only prepare 154"), so the practical question is: **money for exactly two tries, the first at X; is the second better at FundingPips or at X again?** The description run says FundingPips at all ten accounts (more chance of a payout, more money, less own money). NEXTTRY2 said "no third registration"; this is no new search but one fixed rule confirmed on fresh histories, and that is stated here openly.
**Rule:** first try X; if it fails before a payout has been asked for, the second try is FundingPips' $10K under plan C's rules; if that fails too, stop. After a payout at X nothing changes. Own money = X's fee + $77, with the card fee; compared with 2 x X's fee.
**Limits, all ten accounts, seeds 2791-2794 (2,000 histories a cell), both markets, slow and quick:** own money not higher; first-year average and middle not lower; below zero after a year not more often; average day (730 if none) not later and share of ALL histories paid by day 45, 60, 90, 120, 180, 365 never more than 1 point lower. Full and bad edge (slow): first-year average not lower. An account that fails only on early marks is reported as "more money and chance, later first payout", not as a pass.

### Result of amendment 1 (`nexttry_two2_20261230.txt`, repeat identical)
Money for exactly two tries, slow, 2016-23 / 2024-26, both tries there -> second one at FundingPips:

| First account | Own money | Paid by day 90 | Paid within a year | First-year average | Below zero | Verdict |
|---|---|---|---|---|---|---|
| AIFO | $162 -> $160 | 51 / 60 -> 56 / 64% | 54 / 65 -> 66 / 79% | 2,338 / 3,460 -> 2,724 / 3,792 | 52 / 38 -> 39 / 23% | PASS |
| FTMO | $201 -> $179 | 37 / 35 -> 45 / 44% | 59 / 70 -> 68 / 81% | 2,054 / 2,677 -> 2,431 / 3,233 | 46 / 32 -> 36 / 20% | PASS |
| WSFunded | $162 -> $160 | 38 / 44 -> 48 / 55% | 45 / 54 -> 62 / 76% | 1,216 / 1,539 -> 2,046 / 2,758 | 60 / 49 -> 42 / 26% | PASS |
| BrightFunded | $197 -> $177 | 33 / 39 -> 48 / 54% | 35 / 42 -> 59 / 72% | 595 / 839 -> 1,812 / 2,532 | 74 / 66 -> 46 / 32% | PASS |
| FXIFY | $172 -> $165 | 18 / 20 -> 30 / 34% | 72 / 87 -> 77 / 91% | 975 / 1,236 -> 1,832 / 2,254 | 38 / 22 -> 28 / 14% | PASS |
| Blueberry Flex | $318 -> $238 | 14 / 18 -> 22 / 22% | 46 / 59 -> 64 / 75% | 344 / 736 -> 1,303 / 1,608 | 66 / 52 -> 42 / 31% | PASS |
| CMC | $305 -> $232 | 48 / 52 -> 55 / 63% | 48 / 52 -> 66 / 81% | 2,266 / 2,767 -> 2,729 / 3,516 | 62 / 58 -> 40 / 27% | more money and chance, later first payout (by day 45: 45 / 48 -> 33 / 35%) |
| Finotive | $225 -> $192 | 53 / 59 -> 57 / 66% | 53 / 60 -> 64 / 78% | 1,694 / 2,388 -> 2,210 / 3,223 | 60 / 50 -> 45 / 28% | the same (by day 45: 42 / 45 -> 37 / 38%) |
| Audacity | $162 -> $160 | 43 / 47 -> 52 / 61% | 43 / 47 -> 62 / 74% | 2,090 / 2,835 -> 2,568 / 3,704 | 62 / 56 -> 42 / 29% | the same (one cell: by day 45, 2024-26 quick, 32 -> 29%) |
| Blueberry Prime | $230 -> $194 | 31 / 37 -> 43 / 50% | 36 / 44 -> 58 / 73% | 1,146 / 1,376 -> 2,022 / 2,753 | 68 / 60 -> 45 / 29% | the same (one cell: by day 45, 2024-26 quick, 21 -> 20%) |

First-year money is also higher at the full and at the bad edge at all ten. Plan C (both tries at FundingPips, $154 at most, 71 / 88% paid within a year, $2,829 / $3,907 on other histories) still has the highest first-year average of all of them; only FXIFY first has a slightly higher chance (77 / 91%).
**How much does the exact budget matter? (description, `nexttry_ten_20261230.txt`, the same histories with $10 more own money on both sides, repeat identical.)** Found while comparing with the older $154 table: CMC gives its fee back after a pass, and with the 2.5% card fee the budget above was a few dollars too small to use it for another try. With $10 more:
- **CMC:** both there 54 / 60% paid within a year and $2,522 / $3,106; second at FundingPips 66 / 81% and $2,750 / $3,549. Still clearly better, by less.
- **FXIFY:** both there **83 / 94%** and $1,069 / $1,291 (more of its $5 tries fit in); second at FundingPips 77 / 91% and $1,832 / $2,255. So at FXIFY the rule brings more money and a sooner first payout (by day 90: 30 / 34% against 18 / 20%), **not a better chance**. The PASS above was right by its limits but leaned on the tight budget.
- The eight others: unchanged (at most 1 point).

The older and today's program give the same numbers for CMC when the budget is the same ($149: 31.2 / 36.4%, $298: 54.6 / 58.1%); exactly one CMC try pays out in 26.5 / 29.6% on those draws (24.4% in `pertry`). The dashboard shows the table with $10 more, so that all rows are counted the same way.
No further look at "which firm next".
