# CFDUPGRADE: paid upgrades with published prices, and two rules I had wrong ($10K accounts, 26 Dec 2026)

Jx: "Continue" (standing goal: more profit or less cash or a faster first payout on ONE $10K account, no higher cash, no slower payout, same effort at every firm).
Source: the firms' own sites, read in full 26 Dec (230 AIFO, 400 Audacity, 147 Blueberry help, 110 CMC pages, BrightFunded help).

## A. Corrections, adopted whatever they do
- **Audacity Ability One:** "85% when the profits generated reach or exceed 10%" (75% below). Model had 75% always. Applied when the profit in the request is at least 10% of the account.
- **Blueberry (Prime, Flex):** "some rewards are taking up to 7 to 14 business days to process" (now). Slow case: money 14 working days after the request (was 5). Quick stays 2.
- **Finotive $10K:** the notional limit is 3,000% (30x), not 12.5x. Only opens the search below.

## B. Paid upgrades (official price, % of the fee, on every purchase, never refunded; a refunded fee is the base fee)
| Firm | Upgrades |
|---|---|
| BrightFunded | weekly payouts +25% (first still 14 days), no 3 profitable days +20%, 90% split +20%, fee refund at the first payout +15% |
| CMC Direct | 90% split +20%, no minimum trading days +15% |
| AIFO | payout cycle 24 hours after the first payout +10%, 90% split +20% |
| Blueberry Prime | 7-day cycle +20% (excluded on Flex; on-demand +40% is priced only for Instant accounts, not tested) |
WSFunded sells a 90% split without a published price: break-even price only. FundingPips, Finotive, FXIFY Pay Later, FTMO, Audacity, Blueberry Flex: none that applies.
All combinations. Where the cycle gets shorter, the smallest request (1, 2, 3, 5, 8% or today's) and the pause (5, 8%, none or today's) are searched too.

## C. Two searches opened by the corrections
- Audacity: smallest request 2, 5, 10% x pause 5, 10%, none (to reach the 85% step).
- Finotive: size cap challenge 12, 16, 20, 26.7x (two-thirds of 1:40) x funded 12, 16, 20x x challenge risk x0.8, 0.9, 1, 1.15 x funded risk after the first payout x1, 1.2.
  Funded stop risk stays under the 2% floating-loss strike.

## Stages and rules
1. 2016-23, seeds 1371-1374, slow. Drop what is worse by `cfdfair.worse()` or gains under 3%.
2. The best survivor per firm: fresh seeds 1381-1392, both pools, slow and quick; edges 57%, full and bad (profit there not more than 1% lower).
   **PASS** = not worse in any 57% cell (days +1, slow case +3%, typical cash +2%, bad-case cash +3%, mean cash +1%, first year -2%, losing first years +0.5 pt), average gain at least 3%, none negative.
3. **Option for Jx, not adopted:** profit at least +10% in every 57% cell, days and losing first years not worse, and only the own-cash checks fail. An upgrade makes each fee dearer, so this is expected.
Repeat once if it passes. Corrections run first and are the "today" of B and C.

**Known at each decision:** upgrades are bought before the first trade; requests use only the balance and days so far. Third-look rule: CMC, BrightFunded and Audacity sizes are not searched again.

## Amendment after stage 1, before any of this was run: part D
Stage 1: upgrades bought from day one need more own cash at every firm (AIFO +12%, BrightFunded +27% profit; CMC and Blueberry no gain).
**D. Buy the plain account first; buy the upgraded one only when, on the day of a purchase, payouts received are ahead of all fees by at least 1, 2, 4, 8 or 16 plain fees.**
Known then: money received and paid so far. All upgrade combinations x the five levels at BrightFunded, CMC, AIFO, Blueberry Prime; no other setting changes.
Same stage 1 (2016-23, seeds 1371-1374) and stage 2 rules (seeds 1381-1392). Only "no drawback" arms go on; there is no option class here.

## Correction after the part D confirmation
On an upgraded AIFO account the model moved the bigger-size switch to 16 upgraded fees ($1,643); the bot file says $1,264 (16 plain fees). Fixed to the plain fee, confirmation repeated on the same seeds, unchanged rules. Only AIFO is affected.

## Correction (29 Dec 2026)
The CMC arms assumed the paid extras are never refunded. CMC's payout and refund policies say the whole order comes back at the pass, "including any add-ons". Re-tested in `docs/PREREG_EXTRAS_20261229.md`:
both extras on later Classic accounts pass once CMC's payouts are $1,203 ahead of its fees (+11.7% to +16.1% a year, nothing worse).
