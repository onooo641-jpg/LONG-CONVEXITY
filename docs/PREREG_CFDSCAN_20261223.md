# CFDSCAN: firms overlooked by earlier lists (Jx: "Go on dont stop", 23 Dec 2026)

`scripts/planscan_20261223.py` lists every saved plan whose loss limit is >= 0.8 x the total target. Of these, two firms had been set aside without reading the right product:
- **UZO (uzo.com)**: killed 15 Dec as a futures firm with no NinjaTrader route; its **CFD** side was never read. MT5, "Expert advisors, trading bots ... permitted" with own settings, indices 1:60, Malaysia not in its restricted list (all official, saved pages).
- **Carrot Funding**: filed as crypto-only; its site now lists indices. Own terminal, bots reported not allowed, so entries by hand.

## Rules used
UZO CFD 100K (help 18698783, 15519439, 15519530, 15932220; prices and caps from review sites):
| Plan | Price now | Target | Daily / max | Funded payout |
|---|---|---|---|---|
| One Step | $200 | 6% | 3% / 6% trailing on equity, locks at start | from 1%, best day <= 20%, on demand, 90% |
| Two Step | $199 | 6% + 4% | 4% / 8% static | same |
| One Step Flex | $384 | 9% (help; site says 7%) | 3% / 6% trailing | from 3%, 4 days >= 0.5%, every 14 days, no best-day rule, 80% |
| Two Step Flex | $356 | 6% + 4% | 3% / 6% trailing | same as One Step Flex |
- Each payout at most $1,500 / 2,200 / 3,000 / 4,000 (then 4,000); profit above it is treated as lost. Flex caps unread: same assumed.
- "Passing on one or very few trades" is banned: every phase takes at least 5 trading days here. Single-trade loss limit 1.5% (Flex funded) / 3%: cells above 1.25% funded risk are not used.
- Sizing 24 (0.4 x 1:60) and 4 (a review reports hidden lot caps). Best-day plans with and without a day cap of 20% x 6%.
Carrot 100K (rulebook): 1-Phase $799, 10%, 4% daily / 8% static; 2-Phase $699, 5% + 10%, same; funded 4% / 8% trailing that locks at the start with the first payout, on demand, 80%, no best-day rule; leverage 5x (sizing 5). Kill-only (no bot).

## Test
As CFDPAP: setting on 2016-23, risk grid on 2016-23, then 2024-26 ticks. Pass: ticks >= $10K/yr, ratio >= 2, 2016-20 and 2021-23 >= 0. A UZO pass must also hold at +2 points in both phases and at the list price (5x, "80% off" may end).
UZO trust flags to report with any result: several payout-refusal reviews, a cap one reviewer says was not disclosed, terms that call it a simulation service and not a prop firm.
