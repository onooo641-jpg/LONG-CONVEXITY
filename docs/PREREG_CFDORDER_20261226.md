# CFDORDER (26 Dec 2026): same two accounts, better order

Jx: more profit, a sooner payout and less own cash at all $10K accounts, none of them at the cost of another. New edges failed today (CFDEDGE, CFDNOISE), sizes are tuned; what has never been tested is the ORDER in which the two accounts of CFDALIVE are bought and used. No new accounts, no new money, no change to the trade.
Engine: CFDALIVE's (corrected limits, 30-day rule, quiet account first), 57% edge and 1 point worse, second account bought from payouts only, four of its own fees left.

**Part A. Which account is bought first (fixed, nothing to choose).** For each of the ten other firms X: FundingPips first and X from the payouts, against X first and FundingPips from the payouts (today's advice). Same accounts, same rules.
PASS for X: in all four cells (both markets, slow and quick) `cfdfair.worse()` empty and profit not lower, profit with the full and bad edge not lower (-1% allowed), and in every cell the first payout at least 3 days sooner or typical own cash at least 5% lower. Seeds 351-354.

**Part B. Who trades (main X first with a FundingPips spare, all eleven).** Now: at most one account a day; quiet first, funded before challenge, older first. Arms:
- `both`: if both accounts are funded, both may take the morning's trade (each skips messy mornings by its own setting). Otherwise as now.
- `free`: the accounts ignore each other.
- `chal`: a challenge goes before a funded account.
- `high`: among funded accounts the one with the higher balance goes first. `low`: the lower one. 
- `due`: among funded accounts the one whose payout date comes first.
Known at 09:36: each account's phase, balance, payout date and the opening move. `both` and `free` mean two trades in the same direction on some days: FundingPips allows the same strategy on own accounts; never opposite.
Stage 1 (2016-23, slow, seeds 361-362): `worse()` empty and at least +3% against now; the best arm per main goes on. Stage 2 (seeds 363-366): all four cells `worse()` empty and +3%, full and bad edge not lower. Also shown for the reader, not a criterion: worst fall of the money already earned (bad case 1 in 20), because two trades a day swing more.
**Part C, only if A and B pass:** both together against X first / one trade, same bars, seeds 371-374. Passes are repeated.

## Results of A and B, and addendum (written before D and E are run)
**A PASS:** Blueberry Prime, Blueberry Flex, WSFunded, BrightFunded, FTMO, AIFO, Audacity. **A FAIL:** Finotive and CMC (first payout about 7 days later, though own cash halves), FXIFY (own cash higher).
**B stage 1 picks:** `both` FundingPips, Blueberry Prime, WSFunded; `free` Finotive, FTMO, FXIFY; none at the other five. **Stage 2:** `both` PASS at FundingPips and Blueberry Prime, FAIL WSFunded (first year, one cell); `free` FAIL Finotive and FTMO (FXIFY still running when this was written).
**Part D (new question, no choice left):** `both` is the only arm that passed. With FundingPips bought first and X second, `both` against one trade a day, all ten X. Bars as in B stage 2, seeds 381-384. Baseline = part A's order.
**Part E (second try, labelled as such):** `both` passed stage 1 at Finotive and FXIFY as mains but was not picked because `free` earned more. X first, `both` against now, seeds 391-394, same bars. If it fails there is no third try.

**Part C (Blueberry Prime, FundingPips first and `both`, against today's advice): PASS.** FXIFY `free` finished: **PASS**.
**Bot (v1.37, `InpPairBoth`), written before the replay:** as v1.36, but if both files say funded, neither waits. MT5 replay "pairb" with the nine situations: bar 0 mistakes, and all earlier checks stay at 0.
**Rule read again:** FundingPips article 34505029138449: "If you are copying trades between your own accounts in the same direction, this is permitted."

## Results of D and E
**D PASS:** Finotive, CMC, WSFunded, FTMO. **D FAIL:** AIFO, Audacity, BrightFunded, FXIFY, Blueberry Flex (own cash or losing first years a little higher), Blueberry Prime (average own cash just over 1% higher in one of four cells; it still passed C, against today's advice).
**E PASS:** Finotive. **E FAIL:** FXIFY, although the stronger `free` passed there, so FXIFY is a close call (typical own cash jumps between one and two fees).
**Adopted order per account:** FundingPips: second FundingPips, `both`. Finotive: Finotive first, FundingPips spare, `both`. Blueberry Prime, WSFunded, FTMO: FundingPips first, then X, `both` (WSFunded and FTMO by A + D; the direct comparison is repeated below as C). AIFO, Audacity, BrightFunded, Blueberry Flex: FundingPips first, then X, one trade a day. FXIFY: FXIFY first, `free` (close call). CMC: unchanged.
Then: direct comparison C for WSFunded and FTMO, one table on seeds 401-406, and a repeat of every pass.

**Finished (26 Dec 2026):** C for WSFunded and FTMO: PASS. All passes repeated with identical output. Bot v1.37 replay (run 51922262108): pairb 796 days, 717 trades, 0 mistakes; pair still 0; earlier checks still 0. Table: `docs/jx_runs/cfdorder_table_20261226.txt`.
