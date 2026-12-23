# PREREG CFDLOWCASH 2026-12-23: low-cash CFD accounts and a better plan for a small start

**Question (Jx: "Find more cfd firms that need low cash / And improve profits").**
1. What do the ready accounts cost and make at $10K, $25K and $50K size, with the present bot (v1.29)?
2. Does another way of buying (small sizes at more firms, spending a fixed share of the cash) beat the adopted plan when
   starting with $500 to $5,000?

**Stage 0, new firms (done, nothing priced).** From propfirmtrader.com, propfirmstats.com, verifiedpropfirm.com and the 92-firm
list: Tradeify FX (a copy of its help page now lists Malaysia among 65 restricted countries; an older version had 31 without
Malaysia: OUT), SpiceProp (payouts delayed at its own judgement over consistency, sudden-closure complaints, crypto payouts only: OUT),
Funding Traders (only risk-management EAs, third-party: OUT). Pay-after-pass firms re-read: Orion, Top One, Goat,
AquaFunded, For Traders, FundedElite, FundingRock, ForRealFunding: out or already failed.

**Data.** The one-basis engine of `scripts/allfirms_20261223.py` (resampled 4-week blocks, pools 2016-23 and 2024-26, 200 histories,
quoted fills, +0 / +1 point, adopted risks, close at target).

**Fees (list prices, no codes).** FundingPips Flex 111 / 255 / 353 / 666 (10K/25K/50K/100K), Blueberry Flex 155 / 330 / 490 / 835, Blueberry
Prime 112 / 206 / 434 / 893 (propfirmtrader; the earlier 812 for 100K stays in the main table), WSFunded Ultra 79 / 193 / 299 / 529 (own page),
BrightFunded EUR 87 / 187 / 277 / 477 x 1.10, FTMO EUR 89 / 250 / 345 / 540 x 1.10, FXIFY Pay Later 50K $5 + 345 and 200K $5 + 1,029, Finotive
1-Phase 100K 650. Third-party prices except WSFunded and Finotive; Jx sees the real price at checkout.
**Minimum payout:** FundingPips max(1%, $500) (bank/Rise), others $100.

**Part 1 (information).** Each size: $/yr, cash typical / bad (1 in 10), $/yr divided by cash, 2024-26 at +0 and +1. "Good low-cash size" = ratio at least 80% of
the same account's 100K ratio at +1. A size's outcome is the 100K outcome scaled, with its own fee and minimum payout.

**Part 2 (test).** Day by day for 2 years; payouts arrive 5 days later; an account ends at its loss and may be bought again; accounts at one firm never add up
to more than the size already adopted there. Without Venus (unproven payer) and without Finotive Pro (not in this simulator).
Known at each decision: cash in hand, open accounts, payouts already received. Nothing else is used.
- **P0** = the adopted plan: at most 1 + (payouts received) accounts, small sizes while cash < $10K, fee kept inside the 2x reserve,
  order FundingPips, FXIFY, Finotive 1-Phase, Blueberry Flex. **P0x** = same with Blueberry Prime, WSFunded, FTMO, BrightFunded added.
- **B(order, f, top-up)**: every day, for each firm in order, buy the largest size whose full cost (fee + activation) is at most the share f of
  free cash (cash minus activations still owed). If nothing is open or on its way, the cheapest size may take up to all of the free cash.
  f = 15%, 25%, 40%. Top-up = yes: a firm that already has an open account may get a second, up to the adopted size in total; no: one account a firm.
  Order "cheap" = FundingPips, Blueberry Flex, FTMO, FXIFY, WSFunded, BrightFunded, Prime, Finotive; order "fast" = FundingPips, Finotive, WSFunded, Prime, Blueberry
  Flex, BrightFunded, FTMO, FXIFY. 12 plans.
- **Loss measure:** share of histories that are down more than half of the start after 2 years ("big loss"), because cheap accounts
  make "cannot buy anything" nearly impossible.
- **Choice** on 2016-23 at +1 (100 histories), starts $1,000 / $1,500 / $3,000: among plans whose big-loss share is not above P0's at each
  of the three starts, the highest mean of the median first-year profit.
- **Adopt** if on 2024-26 at +1 (200 histories) it has, at each of the three starts, a big-loss share not above P0's and a median 1-year and 2-year
  profit at least 10% above P0's. Otherwise P0 stays. $500 and $5,000 starts are shown as information.
- A chosen plan is re-run and must repeat identically.

**Limits known now:** all accounts take the same trade; payouts always honoured; fixed list prices; Blueberry resets not used here.

## Amendment 1 (after Part 1 and a 4-history timing run of Part 2, before the real Part 2 run)
Finotive 1-Phase also has list prices at $110 / $250 / $450 / $650 (10K/25K/50K/100K; `docs/jx_runs/cfdsize_fees.json`, third-party, 18 Dec). They were
overlooked; they are added to Part 1 and to the B plans. P0 keeps buying Finotive at 100K, as adopted. No rule changes. The timing run showed
4 histories only and picked a plan by chance; it decides nothing.

## Result Part 2 (`docs/jx_runs/cfdlowcash_pick_20261223.txt`): FAIL, P0 stays
All 12 spread-out plans lose the start far more often than the adopted one-at-a-time plan (2016-23 at +1, big loss: $1,500 start 27% for P0 against 55-80%; $3,000 17% against
40-65%). Adding four more firms to P0 (P0x) is also slightly worse. Reason: every account takes the same trade, so small accounts fail together, and fees go out before any payout comes in.

## Part 3 (written after Part 2, before running): which account to buy FIRST with a small start
**Rule S(first).** Until the first payout has arrived, buy only the account `first`, again after each failure; if the cash no longer covers it, the largest affordable size of
the same account. After the first payout: exactly P0 (one at a time, its order and sizes), with `first` kept in front of the list (its small size while cash < $10K, full size after).
P0 itself is S(FundingPips 50K). Candidates: FundingPips 10K / 25K / 100K; Blueberry Flex 25K / 50K; Prime 25K / 50K; WSFunded 25K / 50K; FTMO 25K / 50K;
FXIFY 50K; Finotive 1-Phase 25K / 50K; BrightFunded 50K. Same data, fees, loss measure; inputs known at each decision as in Part 2.
- **Choice, separately for each start ($500, $1,000, $1,500, $3,000)** on 2016-23 at +1, 200 histories: lowest big-loss share among accounts whose median 1-year profit is at
  least 80% of P0's (or above P0's where P0's is negative).
- **Adopt for that start** if its big-loss share is at least 5 points below P0's there, and on 2024-26 at +1 it is not above P0's and the median 1-year
  profit is at least 80% of P0's (above P0's where negative). Repeat run identical.
- **Information only:** P0 with the discount codes seen on 23 Dec (third-party, may end any day: FundingPips 22%, FXIFY 20%, Blueberry Flex 30%; Finotive at list) on every purchase, and
  on the first purchase only... not modelled: the every-purchase case is the upper bound.

## Result Part 3 (`docs/jx_runs/cfdlowcash_first_20261223.txt`)
- **$500 start: FundingPips 10K first ADOPTED** (big loss 67% -> 46% on 2016-23, 65% -> 31% on 2024-26).
- $1,000: FundingPips 10K cuts the big loss (52% -> 34%, 40% -> 16%) but is too slow (first year $1.2K against $7.2K on 2024-26): P0 stays by the rule. $1,500 and $3,000: P0 stays.
- Seen but not part of the choice: at $5,000, FundingPips **100K** first has the same big-loss share as P0 (8% / 4%) and a higher first year ($31.3K against $20.0K; $43.8K against $33.8K).

## Part 4 (written before running): confirm the $5,000 observation on new shuffles
S(FundingPips 100K) against P0, $5,000 start, 200 histories drawn with seed 2 (same weeks, new order), +1 point, both pools. **Adopt for $5,000 starts** if in both pools the big-loss
share is at most 1 point above P0's and the median 1-year profit is at least 10% higher. New shuffles test shuffle luck only; the underlying weeks are the same.

## Result Part 4 (`docs/jx_runs/cfdlowcash_seed2_20261223.txt`, repeat identical): ADOPTED for $5,000 starts
$5,000, +1 point, seed 2: big loss 4.5% -> 4.0% (2024-26) and 4.5% -> 5.0% (2016-23); median first year $33.6K -> $46.8K (+39%) and $26.8K -> $38.3K (+43%). Both inside the rule.
(The program's own "GATE" line belongs to Part 2's three starts and does not apply here.) Part 3 was re-run: identical.

## Information: discount codes on every purchase (`docs/jx_runs/cfdlowcash_codes_20261223.txt`)
P0 at $1,000, +1 point: big loss 40% -> 26% (2024-26), 52% -> 36% (2016-23); first year $7.2K -> $18.0K, -$0.7K -> $9.9K. Codes are third-party and may end any day; not used in any headline figure.

## Part 1 (`docs/jx_runs/cfdlowcash_sizes_20261223.txt`, before Amendment 1, so Finotive small sizes are not listed)
$50K keeps 77-104% of the $100K profit per dollar of cash at every firm; $10K and $25K keep 44-64% (Prime $25K is the exception, 111%, but on a weak ratio of 3.3x). FXIFY $50K keeps 69% of the $200K.
