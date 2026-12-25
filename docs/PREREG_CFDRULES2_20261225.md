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
