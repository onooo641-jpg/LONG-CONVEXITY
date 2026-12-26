# CFDCROSS: the spare at a different firm, for every $10K account (26 Dec 2026)

Jx: "improve profit and shorten payout time and reducing capital without doing the opposite for all 10k accounts".
**Part A. Main $10K account at firm X, spare at firm Y in {FundingPips $77, AIFO $79}** (the two cheapest strong ones). As in CFDRELAY: at most one trade a day over both accounts, a funded account goes first (older purchase first),
the spare trades only when the other sits out, and it is paid from payouts only. New against CFDRELAY/2 (same firm only): AIFO allows one account, so only a cross-firm pair can use its idle days; WSFunded's coordination clause is about accounts at WSFunded;
and FundingPips + AIFO buys fewer accounts per firm.
**Rule, fixed, no grid:** the spare (and any replacement while the other account is alive) is bought at the morning's start if a payout has arrived and payouts minus all fees stay at least 4 x its own fee ahead after the purchase (R = 4, the value that passed at FundingPips).
Each account keeps its adopted settings and looks only at its own firm's cash flows for its size steps. Known at each decision: as in CFDRELAY.
Rules: one own bot, one trade a day, never opposite, nothing copied. Not relying on firms not noticing anything.
**Stage 1:** seeds 1001-1003, slow, 57% edge, both periods, 11 mains x 2 spares (not X = Y). A pair goes on if "not worse" (`cfdfair.worse`) than X alone in both periods with at least +3% in both; per main the pair with the better smaller gain.
**Stage 2 (fresh):** seeds 1011-1022, slow and quick; PASS = "not worse" and at least +3% in all four cells, profit not lower with the full and the bad edge. Passes are repeated.
Known limit: before the first payout nothing changes, so first payout day and typical own cash cannot improve here.

**Part B. AIFO paid in crypto.** aifo.com/faq/how-do-aifo-payouts-work: requests take 1-3 business days; bank transfers need another 2-3; the payout method must match how the account was bought. So buying with crypto removes the bank step.
Arrival, slow case: 4 working days (3 + 1 spare day) instead of 6; quick case stays 2. Everything else equal. Information, no selection: first payout day, profit, own cash; seeds 1031-1036. Costs network and exchange fees (not on AIFO's page), so profit is also shown with $10 + 2% per payout.

## Result (26 Dec 2026)
Stage 1: every main picks the FundingPips spare; FundingPips + AIFO none (first year). Stage 2: **PASS** Finotive, Blueberry Prime and Flex, WSFunded, BrightFunded, FTMO, AIFO, CMC, Audacity; **FAIL** FXIFY (slow 2016-23, typical own cash 94 to 99). Part B: AIFO first money day 72 to 70 and 63 to 59, profit +0.2 / +0.4%.
