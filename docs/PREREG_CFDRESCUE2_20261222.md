# PREREG CFDRESCUE2 (22 Dec 2026): second rescue round ("Try again", Jx)

CFDRESCUE found no rescue (risk size alone, and best-day firms). Three levers not tried yet:
1. **Unpriced product of a rules-read firm:** Audacity Ability Challenge 2-Step 100K (official page, renders the5ers_...
   and rsc1): list $549; phase 1 10% target, 7.5% daily, 15% max (static); phase 2 5%, 5% daily, 10% max; 4 days per
   phase; live 5% daily / 10% max, no consistency rule; payouts bi-weekly, first 14 days after the first live trade; 75%
   split (85% for cycles above 10%: modelled at 75%); fee refunded with the first payout. Index leverage not published:
   sizing 8 (policy). EAs: self-developed only (compliance note, see below). Malaysia: not on any page we read.
2. **Leverage headroom:** the 0.4 x instrument-leverage sizing rule comes from AIFO's ">40% of margin in one instrument =
   gambling" clause and was applied to every firm. Where a firm has no margin-share rule, sizing may use 0.8 x (margin
   level stays far above any stop-out with one position and a <= 6% max loss). Applies here to Blueberry 1-Step Classic
   official (indices 1:10: sizing 8 instead of 4). AIFO keeps 0.4.
3. **Pay-later challenge with the risk grid:** FXIFY Pass Now Pay Later 1-Step ($5 entry, $569 at pass; batch 16 rules)
   was a Stage A PASS, so CFDRESCUE never gave it the risk grid; a failed challenge costs $5, which is where a bigger
   challenge risk should pay most.

Method: CFDFIRMS4 Stage A (`CFDF4_BATCH=21`), then the CFDRESCUE risk grid (`CFDRESCUE_BATCH=21`; ER 0.5-2% x RF 0.5-1.5%,
firm caps; choice = best mean of the 3 worst calendar years 2016-23). **Setting rule (before running):** where the Stage A
choice has no non-H2 tick data, the grid runs at the bot setting OD575 f0.125 k8 (same as the Stage B fallback), so bars
and ticks price the same trades. Gates C1-C4 unchanged; Stage B ticks at the chosen risks; coin flip context.
A pass is reported as on paper until its 22-point rules gate is clean.
**Compliance flag known before running:** Audacity and Blueberry allow only EAs the trader developed himself (Blueberry
also wants it disclosed and approved before the first trade). Jx's EA was written with an AI assistant to his spec; whether
that counts as "self-developed" is Jx's judgment, listed as a rules-gate risk, never worked around.

## Addendum 3 (before running batch 22): official FXIFY FAQs and Blueberry funded days
First results (batch 21; `docs/jx_runs/cfdfirms4_b21_20261222.txt`, `cfdrescue2_b21_20261222.txt`, ticks
`cfdrescue2b_us100_20261222.txt`): Audacity 2-Step $14,607 on ticks at 2%/1.25% (cash $3,843, 26% never paid);
Blueberry lev8 $21,630 (1%/1.25%, cash $7,260); FXIFY $21,889 at 0.75%/0.75% but $1,237 at 1%/1%: a cliff. Cause: the
engine kept FXIFY's trailing high-water mark after payouts, so at 1% one +8% win put the floor at the start balance.
Two modelling gaps found, both making figures too high: funded "min_days" counted any traded day (Blueberry needs 3 days
>= 0.5% per cycle, FXIFY 7), and FXIFY's trailing/withdrawal rules were assumed. Official FXIFY FAQs (render rsc3):
8% trailing on the closed-balance high-water mark, locks at the starting balance once +8% **or once a payout is
processed**; withdrawing all profit forfeits the account at the next trade; index leverage 10:1 (assessment-account
FAQ); funded max 1% per symbol per day. Re-model (batch 22, engine keys `min_pd`/`pd_pct` on the funded dict and
`lock_on_pay`, both opt-in; batch 18 output re-checked identical):
- FXIFY PNPL: balance basis, lock 0, lock_on_pay, on-demand after 7 days >= 0.5%, withdraw down to a kept buffer b.
  b in {2, 4, 6}% (one choice, by the same worst-3-years score on 2016-23 at each variant's chosen cell). Sizing 4
  (0.4 x 10, primary: FXIFY's prohibited-practices page is unread) and 8 (context). Grid cap funded 0.75%.
- Blueberry lev8 with funded min_pd 3 at 0.5%.
Then Stage B ticks. Batch 21 figures for FXIFY and Blueberry are superseded.
News: FXIFY restricts trading 2 minutes around news; 10:00 releases can hit the bot's stop/target: listed as a risk.

**Sensitivity (context, before running):** Audacity's index leverage is unread (Knowledge Center answers collapsed);
batch 23 re-runs the 2-Step at sizing 4 (as if 1:10). The verdict uses the lower of sizing 8 and sizing 4.

## Result (22 Dec)
Ticks 2024-26, bot setting OD575 f0.125 k8 (bars for 2016-23), outputs `docs/jx_runs/cfdrescue2_b22_20261222.txt`,
`cfdrescue2b_b22_us100_20261222.txt` (repeat run identical), `cfdrescue2b_b23_us100_20261222.txt`, `cfdrescue2b_us100_20261222.txt`:
- **FXIFY PNPL 1-Step 100K (official FAQs), sizing 4, buffer 2% (chosen), ER 0.75% / RF 0.5%: PASS** - $12,384/yr
  2024-26 ticks, cash $2,296 (5.4x), 2021-23 $13,176, 2016-20 $5,389, NQ 2013-15 $6,490, 2x cost $12,792 (bars);
  coin-flip median $6,088, real at the 98th percentile; first payout 107/229 days; 16% never paid. Sizing 8 (context):
  $19,936. Rules gate: 6 modelled, 13 ok, 3 risk (commission, news 2-min window, device/IP), 0 unknown.
- **Blueberry 1-Step Classic 100K (official), sizing 8, funded 3 days >= 0.5%, ER/RF 0.75%: PASS** - $11,436/yr ticks,
  cash $5,445 (2.1x), 2021-23 $21,930, 2016-20 $10,881; flip median $6,977 (96th pct); 114/229 days; 18% never paid.
  Rules gate: 7 modelled, 10 ok, 5 risk (self-built EA + prior approval, fee not re-read, commission, news "No",
  tick-scalping wording), 0 unknown.
- **Audacity Ability Challenge 2-Step 100K: FAIL** by the lower-of rule: $14,607 at sizing 8, $5,783 at sizing 4.
- Batch 21 FXIFY ($21,889) and Blueberry ($21,630) superseded (assumed drawdown rule; funded days counted any day).
Hold-time check (2024-26 bars, OD575): 11.9% of trades close within 2 minutes, all losers, 0% of profit.
