# CFDLAST (24 Dec 2026): last checks before the free trial

Jx: "anything else you wanna verify, do it all at once". FundingPips 1-Step Flex $10K, present bot settings, edge at 66% (CFDSURVIVE) and full, 1 point worse fills, 200 histories per market.
2016-23 has bar fills, so its stop-outs get the slip beyond the stop seen on real ticks in 2024-26 (drawn at random, seed 5).

- **T1. The cheaper 2% daily limit.** Flex is sold with a 2% or 3% daily loss limit (official help page). List prices (third party, web search 24 Dec): 2% $77 for $10K, $529 for $100K; 3% $111 and $666. The bot risks 1.5% / 0.9% on one trade a day.
  **Rule:** the 2% version replaces the 3% one if, at 66% and at the full edge and in both markets, its profit a year is at least as high **and** the chance of a payout within $750 of fees is not lower.
- **T2. Missed days** (PC off): 10 / 20 / 40% of trading days dropped at random. Report profit kept.
- **T3. Lot rounding:** the position rounded down to steps of $0.1, $0.5 and $1 per point (US100 contract unknown at FundingPips). Report profit kept; "check the contract" if $1 keeps less than 90%.
- **T4. The $750 plan** (CFDFIVE engine, retry and add rules as adopted) with 66% of the CFD edge, fresh shuffles 21 and 22, both markets. Report first year and two years, big-loss share. If T1 passes, once more with the 2% prices and limit at FundingPips.
- Known in time: the option is chosen at checkout, missed days are random, rounding is known at entry. Not covered: whether FundingPips changes the options or prices.

## Correction (24 Dec, during the run)
- The first T1 run set the 2% limit in a field the engine does not read, so it only had the lower price. Found when the T4 script crashed on the same field. Fixed in all three scripts (challenge and funded phase); the first run's T1 is void. T2-T3 never used the 2% limit. Rules unchanged.
- Added, description only: a stress where 1% and 3% of stop-outs lose 2.5x the stop (ticks 2024-26: worst 2.9x, 99% within 1.19x), 2% against 3% limit, 66% edge.
- Added after the stress (which showed the 2% limit earning less in 2024-26 if 1% of stop-outs lose 2.5x the stop): T4 also with 2% on the $5K and $10K only and 3% above. Chosen after seeing data, on risk grounds, not for profit.

## Result (24 Dec, repeat runs identical)
- **T1 PASS by the rule** (2% / 3% limit, $10K, $/yr): 66% edge 2,115 / 1,933 and 2,218 / 2,122; full 2,445 / 2,269 and 2,827 / 2,731; payout within $750 98.5-100% against 92.5-98.5%. **Fragile:** with 1% bad stops 2024-26 turns to 1,609 / 1,900 ($100K: 18,431 / 21,874). Seen on ticks: 1 of 727 days above 1.33x the stop. Adopted for the $5K and $10K only; bigger sizes stay on 3%.
- T2: 10 / 20 / 40% missed days keep 89-91% / 79-83% / 60-67%.
- T3: steps of $0.1 / $0.5 / $1 keep 96-99% / 84-92% / 68-81% -> check the contract in the trial.
- T4, $750, two years median 2016-23 / 2024-26 (share losing over half): full 54,541 / 140,712 (23% / 9%); 66% 6,344 / 58,979 (39% / 17%); 66% with 2% on small sizes 14,613 / 65,567 (27% / 11%).

## Second correction (24 Dec, later)
- T1-T3 and the size check had switched off the news-minute rule (copied from CFDLUCK; winners closed 09:55-10:05 count for nothing at FundingPips, 10 of 2,990 trades). Re-run with it: 66% edge 2% limit 1,964 / 1,980, 3% limit 1,774 / 1,879; full 2,287 / 2,558 and 2,105 / 2,462; within $750 98 / 98.5% against 91.5 / 97.5%. T1 still PASS. T2 90 / 78-84 / 60-68%; T3 96-98 / 82-92 / 68-79%. T4 had the rule on: unchanged.
