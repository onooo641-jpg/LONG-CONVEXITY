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
