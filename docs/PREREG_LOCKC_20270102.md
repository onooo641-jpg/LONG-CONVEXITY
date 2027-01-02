# LOCKC (2 Jan 2027): plan C closes the funded trade as soon as the first payout is safe

**Question (Jx: get paid sooner or need less, without less profit).** Before the first payout the funded account needs only $100 of profit after 14 days. Today the bot holds each trade for 8 stops (about 11% of the account at 1.4%), and some accounts that were up fall back or fail before the first request. If the open trade is closed when the account's profit reaches a level L, the profit is in hand and the bot waits for the payout.

**Second look, declared.** CFDLOCK (25 December) tested this with the plan of that day: first payout 60 -> 51 / 57 -> 50 days, slow case 149 -> 115 / 148 -> 106, first year +15 / +11%. It failed twice and was closed with "no further tries", for two reasons: at quick times in 2024-26 more histories needed over $467 of own cash, and the long-run profit with the full edge was 1.6 to 2.4% lower. Since then the plan has changed: own money ends at $154 (so the first reason cannot occur), challenges trade clean mornings only, 1.4% in the challenge and on the funded account, 1.55% later, and Jx judges the first year. The old result stays as it is for the old plan. This is the last look at it; whatever comes out is final.

**Rule.** On the 2% account, until the first payout has been requested: when closed balance + open profit reaches L (% of the account, after costs), close the trade. No new trade while the closed balance is at or above the pause level (the smaller of L and 3%). After the first payout everything as today (pause 3%, no lock).
**Known at each decision:** closed balance before the entry, live open profit, the clock. The simulator's lock uses the minute of the hit, waits outside the news windows (1 point worse) and gives 3% of the other hits nothing, as in CFDLOCK.
**Arms:** L = 1.05, 1.5, 2, 3, 4, 5% x risk on the funded account until the first payout 1.1, 1.4, 1.55% (1.55% is the highest that survives 1.29 stops under the 2% daily limit). 18 arms. Today = no lock, pause 3%, 1.4%.

**Stage 1 (choice, 2016-23 only, slow, cautious edge, seeds 3211-3214, 500 each):** an arm stays if, against today on the same histories, the first year is not lower (average and typical), the share paid not lower, losing years not higher, own cash average not higher and the average day of the first payout (unpaid = 730) at least 3 days sooner. Among those the earliest typical day of the paid; within 1 day the higher first-year average. None: closed.
**Stage 2 (fresh seeds 3215-3222, 500 each):** 2016-23 and 2024-26, slow and quick, cautious edge: first-year average and typical not lower, share paid not lower, losing years not higher, own cash average not higher, average and typical day sooner, two-year money at least 99%; with the full edge and with winners 10% smaller (slow): first-year average at least 99%, day sooner. All must hold (samples of 4,000; a difference within 0.25 points or 0.5% counts as equal).
**If it passes:** bot input for the lock level, settings file 2, a day-by-day replay of the file against the simulator, Windows test; then the same at the other ten accounts' second try (FundingPips), which is the same plan.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lockc_20270102 s1 | s2 L RISK` -> `docs/jx_runs/lockc_*_20270102.txt`

## Result (2 Jan 2027): KILL at stage 1, closed
All 18 arms: the first payout comes sooner and more often, but the first year earns less (output `docs/jx_runs/lockc_s1_20270102.txt`, 2,000 histories on 2016-23). Check: no lock = plan C, 0 of 240 histories differ.
| Until the first payout | Paid within a year | Typical day | First year, average / typical | Losing years | Own cash, average | After two years |
|---|---|---|---|---|---|---|
| today (8 stops, 1.4%) | 74.0% | 64 | 2,967 / 2,899 | 27.4% | 114.7 | 7,029 |
| close at +2%, 1.1% | 82.8% | 60 | 2,889 / 2,751 | 22.5% | 110.6 | 7,259 |
| close at +1.5%, 1.1% | 83.2% | 59 | 2,816 / 2,684 | 24.6% | 109.9 | 7,031 |
| close at +3%, 1.4% | 78.5% | 60 | 2,853 / 2,720 | 24.1% | 112.3 | 7,103 |
**Mistake in this registration:** it says "second look". It was the fifth: TWOTRIES part D and SPAREDAYS part C (29 December) had already tested closing at a level under plan C, with the same outcome (more accounts paid, less money). Found after the run while reading RUNNER. No new information, no change.

## Amendment (2 Jan, written before running): the choice at the pass, a description, nothing is adopted
Jx already has one decision waiting for the day the challenge is passed: plan C as it is, or E (0.6% a trade until the first payout: higher chance, later, less money). Closing at a level may be the better version of E: as likely, but sooner. So they are compared on the same fresh histories.
Arms until the first payout: today; E = 0.6%; close at +1.5, +2 or +3% with 1.1%; close at +2% with 1.4%. Seeds 3215-3218, 500 each, 2016-23 and 2024-26, slow and quick, cautious edge, $154.
**Offered to Jx instead of E** = the arm with the highest share paid (average of the four cells) among those whose first-year average is at least 97% and two-year money at least 99% of today's on average, if it is at least as likely as E to within 1 point and sooner. Jx decides at the pass; until then plan C stays as it is.

**Result of the comparison (`docs/jx_runs/lockc_choice_20270102.txt`): nothing is offered, by the written rule.** Averages of the four cells against today: E (0.6%) first year -6.6%, paid 88.4% instead of 81.1%, typical day 69 instead of 62; close at +2% with 1.1%: -3.6%, 87.7%, day 60, two years +1.4%; close at +3% with 1.1%: -3.1%, 86.2%, day 62. No arm keeps 97% of the first-year average. Seen anyway: closing at +2% costs less money than E for nearly the same chance and is 9 days sooner than E. It is a trade-off (more safety, less money), not an improvement.
