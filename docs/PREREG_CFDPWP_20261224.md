# CFDPWP (24 Dec 2026): two plans you mostly pay for only after success, never priced before

Why: a small start fails mainly because fees go out before the first payout. FXIFY ($5 entry) is the plan's second account for that reason. Others found in the 502-plan list and not in CFDPAP: **PipFarm Pay with Profits**, **Goat Pay Later**, Atmos Nova (out: payouts refused, 17 Dec),
Top One Nova (out: no bots when funded), FundedElite Flash (failed before on official rules).

## PipFarm Pay with Profits 100K (cTrader only: needs a port of the bot)
Official help pages (read through web search, own site not reachable here): bots allowed if they carry your own logic; US 100 without commission at every rank; indices 1:20 up to $500K exposure in the challenge, 1:20 funded; Malaysia not on the prohibited list; admission fee $79 / $119 (Consistency 2 / 1 stage),
the PWP fee comes out of the first payout before the split and is never owed if the account dies first. Rules from consistry.com (7 Dec, naming the help pages):
- Classic: 12% (4 trading days) or 9% + 6% (3 days each); Endurance: 12% or 8% + 5% (3 profitable days of 0.5% per payout). Daily loss 5% of the start, maximum loss 10% static, risk per trade at most 3%.
- Funded terms follow the worst use of the limits in the challenge (max loss / risk / daily loss): use up to 2 / 1 / 1% -> tier 1; 4 / 1.5 / 2 -> 2; 6 / 2 / 3 -> 3; 8 / 2.5 / 4 -> 4; more -> 5. Funded max loss 2/4/6/8/10%, daily 1/2/3/4/5%, split 90/80/70/60/50%, PWP fee 0.5/1/1.5/2/2.5%.
  A higher tier may be chosen after passing, a lower one not.
- Payout: best day at most 50% of the profit, 4 (Classic 1-stage) or 3 days, at least the fee or 1%; at most 3% of the account the first time, then +1% each time; first one on demand, then every 30 days (14 and 7 cost extra).
**Assumed:** admission $199 / $149 (Classic 1 / 2 stage, press range up to $259 / $189 at 150K), $149 / $99 (Endurance). Profit above a cap stays in the account. First payout asked for once the profit is the minimum + 1%.
Simulator: own day-by-day program (`cfdpwp_20261224.py`), bot trades and costs as everywhere, sizing 8 (0.4 x 1:20), closes at the target, tiny trades for missing days.
Grid on 2016-23, seed 1, +1 point: challenge risk 1 / 1.5 / 2%, funded risk 0.5 / 0.75 / 1% (never above 80% of the tier's daily limit), lowest tier taken own / 3 / 5.

## Goat Pay Later 100K
$5, then $598 only after passing; 3% target, 8% trailing on equity locking at the start, 1 profitable day; funded 3% daily, 6% trailing locking at the start, 2% floating loss closes the account, best day <= 30%, every 14 days, 80% less a 3% processing fee. Indices 1:20 (sizing 8) and lower case sizing 4. Rules: consistry.com and review sites. The usual engine and grid.

## Verdict
Pass on numbers: 2024-26 at +1 point >= $10K/yr, >= 2x cash, losing <= 10%, 2016-23 >= 0, positive at +2. PipFarm must also pass with admission $259 / $189. Any pass is "waiting": PipFarm needs the port, a confirmed fee and a better payout record (Trustpilot suspended its rating; late and refused payouts reported).
If PipFarm passes, second step: a small start ($500 to $3,000) with PipFarm 100K as the first account until the first payout, against the present plan, same choice and adoption rule as CFDPAIR Part A.

## Results, stage 1 (24 Dec): PipFarm passes on numbers, Goat does not hold
`docs/jx_runs/cfdpwp_20261224.txt`. PipFarm (2% challenge risk, 1% funded, own tier): $14.7K-17.1K/yr at +1 on $1.0K-2.3K cash, losing 2.5-7%, 2016-23 $7.8K-10.4K, also with the dearer admission; the first payout takes about 160 days.
Goat Pay Later: $9.0K (fail) at the lower sizing, $10.2K on $5.0K cash at the higher one: a weak pass that depends on the sizing; not used.

## Step 2, fixed before running
Plan: Endurance 2-stage 100K at **$149** (dearer price), 2% / 1%, own tier (best $ per cash on 2016-23). Variants, each start, against the present plan: **P1** PipFarm first, re-bought after a loss while cash allows, no FundingPips before the first payout; **P2** PipFarm and the usual first FundingPips account together from day one, both re-bought while cash allows.
After the first payout the normal order goes on (PipFarm counts as one account and is not re-bought). Known at purchase: cash, fees, whether the last account is dead. Choice on 2016-23 seed 1 (lowest big loss with first year not lower); adopted per start only if on 2024-26 seeds 1 and 2 big loss is not higher and first year not lower.
Even if chosen it stays "waiting" (port, fee, payout record).

## Results, step 2: PipFarm as the first account fails
`docs/jx_runs/cfdpwp_first_20261224.txt`. Big loss on 2016-23 at $500/1,000/1,500/3,000/5,000: present 46/40/32/16/8%, P1 78/59/42/22/16%, P2 65/52/40/20/12%. Same on 2024-26. The cheap entry does not help because the first payout comes after about 160 days and the first payouts are capped at 3-4% of the account.
**Status:** PipFarm "passes on paper, waiting": needs a cTrader version of the bot, a confirmed fee, Malaysia confirmed, and a better payout record. Not added to the totals.
**Simulator check** (own program against the usual engine, 40 histories, tier 5 fixed, no fee): 14,141 against 12,221 on 2024-26, 6,881 against 4,674 on 2016-23. Most of the gap is that the own program closes at the pass target, as the bot does: without it (and without the 30-day wait) 12,941 and 5,126. About 6-10% stays unexplained, so read the PipFarm figures as up to 10% too high.
