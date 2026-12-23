# PREREG FINPRO: Finotive Pro with fixed lots, to keep the Pro salary and the 100% split (23 Dec 2026)

**Question.** Finotive Pro pays, on top of the 80% split, a salary of 1% of purchased capital per 30 days (accrued daily from
the funded date) and 100% of profits from funded day 31, as long as Pro status is kept. CFDAUDIT4 left both out because the bot
sizes by risk and trades smaller once funded, which breaks the +/-25% volume rule. Does trading a FIXED lot size (same in the
challenge and funded) keep the perks and earn clearly more than the current setting?

**Official rules** (Terms and Conditions, render cfd62; Terms win over FAQ/blog): 7.4 daily 4% (1-Step Pro) / 5% (2-Step Pro)
from previous day's balance; 7.5 max 8% / 10% static; 10.2 target 10% / 7.5% then 5%; 7.21 profitable days 3 / 2+2 (>= 0.5%);
7.6 open notional <= 12.5x at 100K; 7.8.3 funded open loss >= 2% = strike, that cycle paid at 10%, 5 strikes close; 10.3 first
payout on demand, then 7 days apart, minimum 1% of the account; 10.4 80% then 100% after 30 funded days while Pro; 10.5 salary
as above, still payable if the account is lost by drawdown or strikes; 10.6 from funded day 31: weekly trade count and
instrument volume within +/-25% of the averages of the challenge plus the first 30 funded days, and >= 5% profit in each rolling
90 days (payouts included); a breach = downgrade to a standard account (80%, no salary, for good); 10.7 one 7-day break per
90 days, asked 72 h ahead, no consistency check in it. Fees (list, third-party): 1-Step Pro $914, 2-Step Pro $744.
Not refunded (Terms 10.1). Readings I had to choose (Terms give no worked example): a week = Monday to Friday; volume = lots;
averages over full weeks; the break is used, when free, on a week the exchange calendar already shows with <= 3 trading days; the
90-day test is checked every trading day from funded day 90 (STRICT) or at the end of each 90-day block (LOOSE, context).

**Data.** The audited CFD set: bot setting OD575 f0.125 k8, US100 ticks with the bot's quote rule 2024-01..2026-11, NQ bars
before that. Costs as CFDAUDIT4 (spread cost x1), then +1 and +2 points, and $2 / $5 per lot.

**Replay (knowable at each decision).** Day by day, one account at a time, a new one bought the next trading day after a loss.
- Lots, fixed cells: chosen on the purchase day = r x 100K / that day's stop distance (20-day median range, known at 09:30),
  capped at 10x notional at that day's price; never changed for that account.
- Entry, stop, target, exit: unchanged bot. Payout: at the first moment allowed (balance >= 1%, 7 days since the last).
- Pro status: checked at each week's end with completed weeks only.
- Engine check first: the same loop with risk sizing (2% / 1.25%), no perks, must give the known audited figure
  (about $39.6K/yr 2024-26) within 3%.

**Grid (8 cells):** 1-Step Pro and 2-Step Pro x r = 0.75%, 1.0%, 1.25%, 1.5%. Per plan, choose r by the mean of the 3 worst
calendar years 2016-23. Context: current setting with the perks it really keeps.

**PASS (chosen cell, STRICT):** 2024-26 >= 1.15x the current setting's $/yr or the same $/yr (>= 0.95x) with cash <= 0.7x;
2016-20 and 2021-23 >= 0; still >= $10K/yr at +2 points; beats >= 95% of 200 coin-flip runs (seed 1). Then: repeat run
identical, and the bot gets a fixed-lot input.
**Structure check (context):** the coin-flip median shows how much is the firm's structure instead of the entry signal.
**Known risks, not modelled:** Finotive may read a rule differently, and reviews (Nov-Dec 2026) report payouts cut to 10% under
7.26 "gambling behaviour" at the firm's discretion.

## Addendum A (23 Dec, written after the first run, before the second)
First run: `docs/jx_runs/finpro_run1_20261223.txt`. $/yr matched the audited engine (-2%) but cash did not ($17.4K vs $10.1K). Cause:
the audited engine sets to zero 8 winning trades that exit 09:55-10:05 New York (an old conservative news rule; Finotive has no such
rule) and starts the 7-day payout clock at the first funded trade instead of the pass day. Both are now copied in the check row.
Such small shifts moving cash by 70% shows one cash number is fragile. Stricter cash gate added for every row: 60 monthly starts
2021-01..2025-12 run to the end of the data; report the median and 90th percentile dip. The pass clause "cash <= 0.7x" must
hold on BOTH the median and the 90th percentile. Nothing else changes. All other cells keep the 8 trades (Terms have no news rule),
and the comparison row (current setting + perks) is treated the same.

## Addendum B (23 Dec, after the second run, before the third)
The check row now matches the audited engine on cash and 2021-23 but gives $31.0K instead of $39.6K for 2024-26; suspected cause: the
engine's 7-day review clock runs in UTC, so one daylight-saving change moves a payout by a day. Copied in the check row (entry
timestamps). One shifted payout moving the result by $8K/yr means one history cannot rank settings that differ by less than ~25%.
**Decisive comparison (replaces the single-path 1.15x / 0.95x numbers; thresholds unchanged):** 200 resampled histories per period
(blocks of 4 whole weeks drawn from that period's own weeks and laid on the real calendar, seed 1, the same histories for every
setting, 2.8 years each). PASS needs, on the 2024-26 pool: mean $/yr >= 1.15x the current setting with perks, OR mean >= 0.95x with
median AND 90th-percentile cash <= 0.7x; and on the 2016-23 pool: mean > 0 and not below the current setting's by more than 10%.
Same cells; r per plan is chosen on the 2016-23 pool's mean.

## Result (23 Dec): fixed lots FAIL; the perks are real for the current setting
- 200 resampled histories, 2024-26 pool, mean $/yr: current setting WITH the perks the replay says it keeps $42,688 (5-95%:
  $17.2K-$71.4K, no losing history; cash median $8.2K, 90% $13.3K); without perks $35,879; best fixed-lot cell (1-Step 1.5%)
  $34,565 (0.81x, cash no lower). 2016-23 pool: $38,808 vs $24,029. Fixed lots rejected; the first run's x1.04 was one lucky path.
- The perks (salary from day 1 of funded, 100% split from day 31 while Pro) add about $6.8K/yr (+19%) to the CURRENT setting,
  even with the weekly +/-25% test modelled, because most funded accounts end or keep steady volume before it bites.
- Engine check closed: the audited engine zeroes news-window winners only on scheduled news days (NEWS_DAYS); my check row did it
  on every day. Stepping the disputed account (27 Jun - 1 Aug 2025) shows identical trades and balances. One such day moved the
  2024-26 figure from $39.6K to $31.0K: single-history figures carry about +/-$8K/yr of path luck.
