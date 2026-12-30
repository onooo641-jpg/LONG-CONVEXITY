# SPLIT (30 Dec 2026): the same trade in three parts, judged on the accounts instead of on its average

**Question.** This morning (CFDADAPT, S2) a third of the trade each at 09:35, 09:36 and 09:37 earned the same on clean mornings as the single trade (+263.4 against +261.9 stops, 2016-23) and was dropped because it did not earn MORE. An account with a loss limit and a pass price also gains from steadier results at the same average. That was never tested on the accounts (`grep -i "split\|variance" docs/CANDIDATES.md`: CFDDEEP4-S is a split over three indices, CFDEXIT2 a partial exit). Goal: first year of plan C and the ten other $10K accounts, all three aims (money, days, own cash).

**Arms (total risk of a full day as today, 57% edge table):**
- **E3, three entries.** A third of the risk each, every part with its own stop (0.125 x M) and target (8 stops), out at 15:55. Part 1 at the 09:35 open if the move from the 09:30 open to the 09:34 close is clean (at least half of the range so far). Part 2 at the 09:36 open if clean by the 09:35 close and not opposite to part 1. Part 3 at the 09:37 open if part 1 or 2 was entered, clean by the 09:36 close and not opposite. A part that is not entered is not made up for. If neither part 1 nor part 2 is entered the morning counts as messy: no trade where the plan trades clean mornings only, today's single trade where it trades every morning.
- **W3, three stops.** Entry, side and clean score as today (09:36). A third of the risk each with stops of 0.10, 0.125 and 0.15 x M, one target price for all (1.0 x M, as today).
- **E3 at 1.6%** instead of 1.4% in the challenge before the first payout (plan C only; a stop with 20% slip loses 1.92%, limit 2%).
Known at each decision: closed 1-minute bars before the entry minute, the 20 earlier ranges, the phase, whether a part was entered.

**Trades.** NQ 1-minute bars, stop before target inside a bar, measured stop slip in points on every part, 1 point worse plus 0.0075% on the entered share. Built with the rules of FPCHANCE; the single trade is rebuilt the same way and is the comparison (it must be within 1.5 points of chance and 4% of money of the simulators' own table).
**Luck guard.** 1,000 clean mornings cannot tell a small difference in the average from noise, so every arm is judged twice: as it came out, and with its winners scaled so that its average on clean mornings equals the single trade's in each period ("equal average"). It must hold in both.

**Stage 1, kill only.** Plan C, 2016-23, slow payouts, seeds 2871-2874, 2,000 histories. An arm goes on if in both versions: paid within a year at least +1.0 point, first-year average at least +1%, day of the first payout (middle of all histories) not later, own cash at most $1 higher.
**Stage 2.** The survivors, fresh seeds 2875-2882, 4,000 histories, 2016-23 and 2024-26, slow and quick. PASS at plan C if in all eight cells first-year average, share paid within a year and day are not worse and own cash is at most $1 higher, and with equal averages the four cells gain on average at least 2% of money or 1.5 points of chance. Full edge and bad stops: money not more than 1% lower.
**Stage 3.** The ten other accounts, today's sizes, same rule per account.
**Stage 4, before any use.** Bot code, settings file, MT5 replay against the simulator, rules of the firm on several entries. No PASS is told to Jx before that.
**If nothing passes stage 1:** closed, no other split.

## Result stage 1 (30 Dec 2026): FAIL, all three arms (`docs/jx_runs/split_s1_20261230.txt`)
Single trade: first year $2,668, paid within a year 71.4%, day 87, own cash $118. E3: $2,489, 75.8%, day 98, $114. E3 at 1.6%: $2,550, 74.6%, day 85, $115 (corrected: the first output said $2,568, because it also used 1.6% in the challenges after the first payout; the other arms came out identical in the repeat). W3: $2,521, 71.9%, day 88, $117 (only its equal-average version passes: +2.0%, +1.6 points). Equal averages give the same picture. Closed as registered.
**What it showed:** the split lifts the chance of a payout by 3 to 4 points but costs money. The likely reason is the funded account: its losses are capped and 80% of its gains are paid, so swings help there, while in the challenge steadiness helps.

# SPLIT2 (30 Dec 2026): three entries only in the challenge
I wrote "no other split" above. This one arm is still run, because it is not another way to split but a rule for WHERE to use it, and it follows from the reason above and not from picking the best of many. In return the bar is higher and one arm is all there is.
- **Arm:** E3 as above at 1.6% in every challenge until the first payout has been asked for (the money at risk is Jx's own). Funded accounts, and challenges after the first payout, exactly as today (single trade, 1.4% / 1.1%).
- **Judged twice** (as it came out, and with equal averages), as above.
- **Stage 1, kill only:** plan C, 2016-23, slow, fresh seeds 2887-2890, 2,000 histories. Goes on if in both versions: paid within a year at least +1.5 points, first-year average at least +2%, day not later, own cash not higher.
- **Stage 2:** fresh seeds 2891-2898, 4,000 histories, 2016-23 and 2024-26 (never looked at for any split), slow and quick. PASS if in all eight cells first-year average, share paid and day are not worse and own cash is at most $1 higher, and with equal averages the four cells gain on average at least 2% of money AND 1.5 points of chance. Full edge and bad stops: money not more than 1% lower.
- **Stage 3:** the ten other accounts at today's challenge sizes (messy mornings: today's single trade where they trade them), same rule per account, seeds 2899-2902 then 2903-2910.
- **Stage 4, before any use:** real ticks 2024-26, bot code, settings file, MT5 replay against the simulator, firm rules on several entries.
- **If stage 1 or 2 fails:** closed for good, also for other shares, minutes and sizes.

## Result SPLIT2 stage 1 (30 Dec 2026): KILL, closed for good (`docs/jx_runs/split2_s1_20261230.txt`)
Today $2,788, paid 71.2%, day 87, own cash $117.1. Three entries in the challenge: $2,866 (+2.8%), 72.8% (+1.6 points), day 86, $117.7; with equal averages $2,856 (+2.4%), 72.5% (+1.3 points), day 86, $117.8. Asked for were +2% and +1.5 points in both versions and own cash not higher. Small gain, not worth three orders a day. 2024-26 was not looked at.
