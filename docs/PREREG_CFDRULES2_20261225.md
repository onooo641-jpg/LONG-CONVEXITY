# CFDRULES2 (25 Dec 2026): an independent FundingPips $10K simulator from the official rules, and a faster first payout

Jx: "could there be other mistakes like this you haven't found out yet if so fix it now. Also find a way to dramatically shorten the time to first payout without reducing profits."

## Part 1: independent simulator (`scripts/fp10k_20261225.py`)
Written from scratch in real $10K dollars; shares no account code with the old engine (only the trade table and the shuffled histories).
**Check 1:** with the old rules switched on, every one of 200 histories in both markets must equal the old engine (profit, days, own cash) for the plan with file 4 and with the 3% re-buy. A difference is a bug in one of the two and is traced.
**Check 2:** the official rules the old engine leaves out, switched on one at a time and then together:

| Rule (official page) | Old engine | New |
|---|---|---|
| Funded account opens after In Review (up to 2 working days) and Onboarding (up to 2 working days) | next day | first funded trade on the 5th working day after the pass (the slowest official case) |
| "Trading will be temporarily disabled while your reward is being processed", 1-3 working days | no gap | the 3 working days after a request have no trade; the next 14 days count from the end of processing |
| Money reaches the wallet or bank 1-2 working days later | same day | cash counts 5 working days after the request |
| Daily loss limit = % of the higher of the day's starting balance or equity | % of the starting size | % of the day's starting balance (the bot is flat overnight) |
| "Once the cycle is complete, it stays available until you request" (2 Step, 2 Step Pro, 2 Step Flex, 1 Step pages; the 1 Step Flex page is silent: **risk**) | lost, 14 more days | open; also shown the old way |
| News: profit deducted when a trade closes in a +-5 minute window less than 5 hours after the entry, or opens in one | 10:00 releases on an estimated calendar | harsh: every winner closed 09:55-10:05 or 13:55-14:05, every day, plus 3% of funded days (entry during a speech) pay nothing if they win |

"Official" below = all of these with the open payout date; "official, grid" = with the lost date.
**Known at each decision:** file and version: cash received up to that day; request: closed balance after the day's close; everything else a fixed rule.

## Part 2: faster first payout, one $10K, same or higher profit
Baseline = the adopted plan (challenge 1.5%, funded 0.8% before the first payout, file 4 once $308 ahead, 3% re-buy at $616 ahead, pause at 5%) under "Official", requesting when 1% is there.
Grid: request size of the first payout m1 (1, 2, 3, 5%) and of later ones m2 (1, 2, 3, 5%); funded risk before the first payout (0.8, 1.0, 1.2, 1.4%); challenge risk (1.25, 1.5, 1.7% on the $77 version); first account = the $111 version with 2.0 / 2.2 / 2.5% challenge risk.
**Stage 1** 2016-23, seeds 201-203 (600 histories): among the arms with profit/yr >= the comparison, typical and 95% own cash <= it, red after year 1 <= +1 point, and bad stops profit >= it: the fewest typical days to money received; ties to the higher profit.
**Comparison = the adopted plan as Jx runs it today, i.e. "official, grid" with the present settings.** (An open date is itself one of the speed-ups; an arm is also shown against the baseline above.)
**Stage 2** seeds 211-216, both markets, edge 57%, full, half, bad stops: PASS = typical days lower in both markets, profit/yr, first-year typical and bad stops profit not lower, own cash typical and 95% not higher, red <= +1 point. The chosen arm must also hold with the date NOT staying open (grid), because that sentence is not on the 1 Step Flex page: profit not lower and days not higher there; if it fails only that, it is adopted "if the dashboard shows the date stays open".
At most one follow-up arm set, judged on fresh seeds.

**Check 1 result:** profit, fees, days and own cash equal in all 200 histories in all 8 comparisons (both plans, both markets, normal and bad stops), to the cent. The only differences: up to 9% of histories count a payout made on day 365.6 in or out of the first year. The old engine's account logic has no coding error.
**Check 2, first result (`fp10k_rules_20261225.txt`):** the missing rules cost about a third: $4,873 / $4,812 -> $3,164 / $3,245 a year with everything at its slowest and the harsh news rule.

## Amendment 1 (written after check 2, before any speed arm was run)
1. The harsh news rule cancels winners on days without any release (56-62% of 10:00 closes). Replaced by a calendar that is still generous to the firm: 10:00 window on ISM, JOLTS, Conference Board and Michigan days (as before) and on EVERY weekday dated 19-27 (home sales); 09:45 PMI window (09:40-09:50) on the 1st and 3rd business day and every weekday dated 20-25; FOMC days 13:55-14:05 and 14:25-15:35; plus 1% of funded days for a speech at the entry and 1% for a speech at the close (assumption, no speech calendar here). Harsh stays as a stress line.
2. Timing is shown at both official ends: **slow** = open on working day 5, 3 working days processing, money after 5; **quick** = open on working day 3, 1 working day, money after 2. Stage 1 chooses on slow; stage 2 must pass at both ends.

**Stage 1 result (`fp10k_stage1_20261225.txt`): no arm passes.** Fast arms with 1.7% challenge risk (63-64 days) need a third fee too often; 1.5% with 1.0% funded risk and an open date (71 against 91 days) misses only the bad-stops check.

## Amendment 2 = the one follow-up (written before running it)
**Finding:** the news rule costs 10-18% because a few big winners hit their target inside a window. In all 62 such winners of 2015-26, closing at the first minute after the window kept the trade in profit (worst point still above the entry; average +0.7 stop distances).
**Bot rule "news wait" (funded account only):** 09:40-09:50 and 09:55-10:05 New York EVERY day (no calendar needed), the target is not taken; the stop stays at the broker; at 09:51 / 10:06, if the price is beyond the target the trade closes at the market, otherwise the target is put back. Later windows (14:00, press conference) are left alone, so the PC may go off at 10:06. Modelled: exit at the open of the first minute after the window (1-minute NQ), minus 1 extra point, scaled with the surviving edge; such winners count in full. A trade whose price is no longer beyond the target at that moment is also closed there in the model (the bot would put the target back; difference not modelled).
**Known at the decision:** the clock and the current price.
**Arms:** news wait on; date stays open; challenge 1.5 / 1.6 / 1.7%; funded before the first payout 0.9% (5x) / 1.0 / 1.2 / 1.4%; later requests from 1% or 5%; pause at 3% or 5%. First request 1%.
**Choice** on 2016-23, seeds 221-226 (1,200 histories), all checks of stage 1, fewest typical days. **Confirmation** seeds 231-242 (2,400 a market), stage 2 checks, slow and quick ends, date open and date lost, comparison = the plan as run today. Also reported: the news wait alone. No further follow-up in this pre-registration.

**Choice (`fp10k_follow_20261225.txt`):** challenge 1.7%, funded 0.9% (5x) before the first payout, pause at 3% until the payout date, later requests from 5%, news wait. 87 -> 57 days, $3,531 -> $3,785, own cash $154 / $627 (today $154 / $693).
**Written before the confirmation:** the bot pauses at one fixed level, so "pause 3% but later requests from 5%" needs extra bot logic. The simpler twin (later requests from 1%; also passed the choice, same 57 days) is confirmed alongside. If both pass, the twin is used; if only one passes, that one.

**Confirmation (seeds 231-242, 2,400 histories a market, `fp10k_stage2_later01*`, `fp10k_stage2_later05*`):** the simpler twin (challenge 1.7%, pause 3%, every request from 1%, news wait) **PASSES all four versions**: slow and quick end, date open and date lost, at 57%, full and half edge and with 1% bad stops. Slow end, date open: $3,568 -> $3,663 and $3,601 -> $4,190 a year, first money day 85 -> 57 and 91 -> 59, own cash $154 typical in both, 95% $647 -> $616 and $602 -> $462, red after year 1 9.7 -> 5.8% and 10.2 -> 3.4%. The "later 5%" arm passes with an open date and fails with a lost one (own cash). **Adopted: the twin.**
**Margin note (after the confirmation, a restriction, not a new choice):** 1.7% would need more than FundingPips' tiered leverage (15.84x on a $10K) on about 20% of days. The files therefore cap the challenge at 15.8x; same seeds with that cap: see `fp10k_stage2_capped_20261225.txt` (the headline figures on Jx's pages).
**Bot v1.31:** `InpNewsWait`. Replayed in MetaTrader on 2023-10..2026-10: every target reached in a window is closed in the first minute after it, no other trade changes.
