# PREREG SAMEFIRM (2026-12-29): is another $10K programme at the same firm better than the one we picked?

**Question (Jx: "find ways to improve profit, shorten payout time and reduce capital for plan C and all other 10K accounts, without doing the opposite").** At every passing firm one programme was picked, most of them at $100K, before clean mornings, the corrected costs and the $10K size limits were in. The other programmes of the same firms were never priced at $10K with today's simulator. Same firm, one account, same bot: no new firm, copying or hedging question.

## Candidates (rules from the firms' own pages, read 29 Dec, unless marked)
| Now | Candidate | Fee | Challenge | Funded | Index leverage, size limit used |
|---|---|---|---|---|---|
| FundingPips 1-Step Flex ($77) | 2 Step Standard, 3% daily | $59 (third party) | 8% then 5%, 3% daily, 10% fixed, no minimum days | 3% / 10%, every 14 days 80%, fee back with the 4th payout, resets 12 / 10 / 7% off | 1:20 challenge, funded as now |
| same | 2 Step Standard, 5% daily | $72 (third party) | same, 5% daily, 3 days a phase | 5% / 10%, same | same |
| FTMO 2-Step Swing | 2-Step **Standard type** | $98, same price | same targets and limits | same, but no order may fill within 2 minutes of a Fed decision or Fed minutes: the bot does not trade on those about 16 days when funded | **1:50** (official blog) against 1:15: up to 20x instead of 6x / 10x |
| same | 1-Step | $87 | 10%, 3% daily, 10% below the best end-of-day balance, best day at most half of the profit | same, 90%, no fee back | 20x |
| CMC Direct ($149) | Classic | $99 | 8% then 5%, 5% daily, 10% fixed, 3 days a phase | 5% / 10%, 80%, fee back at the pass | 20x as now |
| Audacity Ability One | Ability Challenge 2-Step | $79 | 10% (7.5% daily, 15%), then 5% (5%, 10%), 4 days each | 5% / 10%, no best-day rule, 75% (85% over 10%), fee back with the first payout | 20x as now |
| AIFO 2-Step | 1-Step | $89 | 10%, 3% / 6%, 2 days | 3% / 6%, 80% | 1:10: 6.7x |
| WSFunded Ultra | 2-Step 8% + 5% | $87 | 5% / 8%, 4 days each | same | 1:20: 8x or 13.3x |
| same | 1-Step | $95 | 10%, 4% / 6%, 4 days | same, first after 30 days | 1:10: 6.7x |
| same | 6% + 6% | $109 | no daily limit, 6% | same | 1:20: 8x or 13.3x |
| Finotive 1-Phase | 2-Step | $100 (third party) | 7.5% then 5%, 4.5% / 9%, 2 profitable days each | same | 1:40 |
| Blueberry Prime | 1-Step | $75 (third party) | 10%, 4% / 6%, no news days | same, 3 profitable days, at most 1.5% per trade | 1:10: 8x as now |
| FXIFY Pay Later | 1-Phase Static | $109 (third party, December) | 10%, 3% / 6%, 5 days | same, 10 days and 3 profitable days, fee back | 1:10: 6.7x |
| same | 1-Phase | $89 | 10%, 3% / 6% trailing on balance | same, first on demand, then 30 days, fee back | 6.7x |
| same | 2-Step Trailing | $89 | 10% then 5%, 4% / 10% trailing | same | 6.7x |
Out at the desk: FundingPips Labs (only $100K), Zero (live 5% trailing, 7 profitable days, failed before), 2 Step Pro / Flex (failed 24 and 27 Dec), BrightFunded 1-Step Daily (loses money), FXIFY 2-Phase Static (25% best-day rule), FXIFY Pro (day profit and payouts capped), all instant accounts.

**Also priced here**
- **Finotive's own size limit at $10K** is 30x (terms, table by size); we use 12x, which is the $100K limit. Tested: 20x with nothing else changed.
- **Fees given back that our figures leave out:** Finotive (terms 8.5, 14.2): the challenge fee comes back if the funded account is in profit on day 30 after funding, without a payout. Strict reading used: balance above the start on that day.
  BrightFunded (article 13367202): after 10% growth on the funded account and its payout, the next account starts with 15% of the challenge profit ($195 on $10K), paid out with the next payout at 80%; it must be asked for. Counted separately.
- **FTMO's change of 17 December** (Swing bought in "selected countries": second target 6%, daily limit 3%): shown as a conservative case for the present account.

## Rule and decision times
Bot unchanged: one US100 trade a day, direction and clean / messy known at 09:35, size from the balance before the entry and fees paid / money received so far; Fed days from the published calendar; day-30 and bonus dates from the account's own dates. No trade is dropped by a later outcome.

## Simulator
`scripts/samefirm_20261229.py` on the simulator behind the tables (COSTLIM=1). **Check before any result:** with today's programmes and every new feature off, identical to the tables' simulator (0 differences in at least 400 histories); a FundingPips 1-Step Flex written in the general simulator against FundingPips' own simulator (profit within 3%).

## Stages
**1 (kill only), 2016-23, slow calendar, 200 histories, seed 2201:** 48 random settings (seed 1): challenge risk 1.0 / 1.4 / 1.8 / 2.4%, messy mornings x0 / 0.5 / 1, second phase x0.7 / 1, funded risk before the first payout 0.7 / 1.0 / 1.4 / 1.8%, after 1.0 / 1.4 / 1.8 / 2.4% (inside each firm's per-trade limits: Finotive 1.65%, Blueberry 1.25%), clean mornings when funded always / after the first payout / never, pause 3 / 5% / none, request the firm's minimum or 2%. Then all one-step changes of the best two on seeds 2202-2203.
Killed if the best setting earns less than 0.9x today's account a year. FundingPips candidates: killed if, with the $154 limit, both the chance of a payout and the first-year money are below plan C.
**2, the same search depth as today's accounts have (2016-23, seeds 2211-2214):** challenge risk by balance band, once 4 or 8 fees ahead x1.25 / 1.5, size limit. Choice: most profit a year among settings that are not worse than today's account in first-money day, own cash (middle, bad case, average) and first-year money.
**3, fresh histories (seeds 2221-2226), both markets, slow and quick calendar:** PASS if in all four cells nothing is worse by the usual check (`worse()`: days, slow case, own cash, bad case, average cash, first year, losing first years), profit a year not lower, and on average at least one of: profit +5%, own cash -10%, first money 5 days earlier. With the full and the bad edge profit not below -1%.
A pass is repeated identically, gets the per-trade limit audit and the rules gate, a second reading of the firm's rules page, and settings files. One search per candidate, no second grid.

Refunds: counted if the checks pass; they need no settings.

## Amendment 1 (29 Dec, before any candidate was simulated): three mistakes found by the check against FundingPips' own simulator
1. **The pause was written the wrong way round in the simulator for the ten other accounts.** It paused while a payout was *not yet possible* (too few trading days, best day too big) and traded on while one was waiting. The bot (`InpPausePct`) does it differently: at or above the level it never trades until the money is taken out. With the settings files of today that would freeze the bot at **WSFunded** (4 trading days needed) and **Audacity** (best day at most half), for good; at Finotive it costs 0 to 5%. Nobody has bought these accounts yet.
   Measured on 400 histories a cell (2016-23 slow, quick, 2024-26 slow, quick), against the table's figure: no pause: Finotive 0.0 / 0.0 / 0.0 / 0.0%, WSFunded -0.1 / +2.7 / -3.8 / -4.3%, Audacity +6.0 / +1.2 / +1.1 / +0.8%. A pause that waits only once everything but the date is met adds about 1% to that and would need a change in the bot: not worth it.
   **Fix: the three settings files lose their pause (`InpPausePct` 0) and these three accounts are priced without one, here and in the tables.** Candidates: the pause works as in the bot; a pause is only tried where the firm has no day or best-day condition.
2. FundingPips' simulator cancelled 10 winning trades near news in the challenge as well; the firm allows news trading there. Fixed (`NEWS_EVAL`).
3. FundingPips' simulator let a paused bot trade once more on the pay day. Fixed (`PAY_DAY`): the payout is asked for first.
After the fixes the general simulator and FundingPips' own, written separately, give identical results for the same account.
