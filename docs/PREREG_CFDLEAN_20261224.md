# PREREG CFDLEAN 2026-12-24: more profit from less capital

**Question (Jx: "Keep finding more ways to improve profit with less capital").** Three things not tested before. Engine, pools, costs and 200 histories as in
CFDLOWCASH (US100 opening trade, resampled 4-week blocks, 2016-23 chooses, 2024-26 confirms, +1 point unless said, every payout paid).

**Facts read today on the firms' own pages (help.brightfunded.com articles 18450313, 18450312, 13367202; brightfunded.com; wsfunded.com; finotivefunding.com).**
- BrightFunded 2-Step Bright add-ons, price in % of the fee: 90% split +20%, weekly payouts +25% (first still after 14 days), no 3-day minimum +20%, fee refund with the first payout +15%.
- BrightFunded 15% evaluation reward, included: after funded growth of 10% (summed over the linked account) and the payout for it, 15% of the evaluation profit ($1,950 on $100K) is added
  to the new funded balance and can be withdrawn at the next payout. Must be asked for. Not for free accounts.
- Codes today: BrightFunded 35% off plus a free account at the first payout (XMAS35, to 27 Dec per a third party); WSFunded 50% off for new users (WSFNEW) or 35% (FLASH2X1); Finotive 15% paying
  by crypto, 25% paying from its own balance. Codes end: no adoption depends on them.

## Part A: BrightFunded add-ons
16 combinations of the four add-ons at the present sizes ($100K, 1.5% / 1.25%, cap 8). The reward is counted only when a later payout actually arrives (1,950 x split added to that payout), once per
funded account; the refund returns the full price paid. Known at purchase: prices only.
Choose on 2016-23: highest mean with typical cash at most 1.10x the plain account. **Adopt** if on 2024-26 the mean is at least 5% higher and typical cash at most 1.10x, also at +0. 5%, not 10%: it is a
checkbox at checkout with a known price, not a trading change.

## Part B: risk of the FIRST account while no payout has arrived
Small-start replay, adopted plan (first account FundingPips $10K at a $500 start, $50K at $1,000-3,000, $100K at $5,000; then the adopted order). The FundingPips accounts bought before the first payout use
challenge risk 1.0 / 1.25 / 1.5 (now) / 2.0% and funded risk 0.5 / 0.7 / 0.9% (now); later ones the present risks. 12 cells.
Choose on 2016-23, all 200 histories: lowest mean big-loss share (down over half after 2 years) over the five starts among cells whose median first-year profit is not below the present one, averaged over $1,000-5,000.
**Adopt** if on 2024-26 the mean big-loss share is lower by at least 3 points or the mean first-year profit is at least 10% higher, and neither is worse.

## Part C: what to buy AFTER the first payout
One account may be added per payout received, as now. Orders: a = present (FundingPips, FXIFY, Finotive 1-Phase, Flex); b = by profit per cash (FundingPips, Flex, FTMO, Finotive, WSFunded, FXIFY, Prime,
BrightFunded); c = by profit (FundingPips, Finotive, Prime, WSFunded, Flex, BrightFunded, FXIFY, FTMO); d = FundingPips, WSFunded, Flex, Finotive, Prime, FTMO, BrightFunded, FXIFY;
e = FundingPips, Finotive, Flex, WSFunded, Prime, FTMO, BrightFunded, FXIFY. Reserve after a purchase: 1x or 2x (now) all open fees. Full sizes from $5K or $10K (now) cash; below that $50K sizes
(order a keeps Finotive and Flex at $100K, as adopted). 20 plans, list prices.
Choose on 2016-23: highest mean of the median first-year AND second-year profit (each relative to the present plan) over starts $1,000 / $1,500 / $3,000 / $5,000, among plans whose big-loss share is at most 2 points above
the present plan's at each start. **Adopt** if on 2024-26 big loss is at most 2 points above at each start and the mean ratios of year 1 and year 2 are both at least 1.10, and the same holds on new shuffles (seed 2) in both pools.

**Known at each decision:** cash in hand, open accounts, payouts received, list prices. **Check:** the new replay must reproduce CFDLOWCASH's adopted plan exactly. Passes are re-run once.
**Limits:** all accounts take the same trade; payouts always honoured; WSFunded assumes trading days (see CFDSWAP); if it is in the winning order the plan is also priced without it.

## Results A and B, and an amendment (written before running C and D)
- **A: no add-on** (`docs/jx_runs/cfdlean_A_20261224.txt`). Every add-on raises the fee, and so the cash, by 12-40% on 2016-23. The reward that is already included adds about $1.2K/yr (28.5K -> 29.7K at +0). (First run counted the fee refund
  as growth in the refund rows; fixed, same choice.)
- **B: keep the present risk.** 2016-23 picked 2.0% / 0.9%; on 2024-26 its big loss is 1 point higher and the first year 1.00x.
- **The check failed at the $1,000 start:** the new replay bought a smaller FundingPips account when the cash no longer covered the $50K one (rule S of CFDLOWCASH); the adopted plan leaves that cash unused. A
  flag "leftover" now separates the two; NOW = no leftover rule at $50K starts, so the check must pass at every start. B is re-run with it; C uses it for the baseline and all plans.

## Part D (new; seen by accident in B on seed 1, so tested on other shuffles)
**Leftover rule:** until the first payout, if the cash no longer covers the planned FundingPips size, buy the largest FundingPips size it does cover ($255 for 25K, $111 for 10K).
Compared with the present plan on seeds 2 and 3, both pools, +1 point, starts $1,000 / $1,500 / $3,000. **Adopt per start** if in all four runs the big-loss share is not higher and the median first year not lower, and big loss is at
least 3 points lower on average. New shuffles remove shuffle luck only; the weeks are the same. Extra shown: average money lost in the losing histories (the rule spends the last few hundred dollars).

## Results B (re-run), C, D
- **B: keep the present risk** (chosen 2.0% / 0.7%: big loss 0.0 points, first year 1.07x on 2024-26). **C: keep the present order** (full sizes from $5K cash: year 1 1.07x, 2 years 1.02x, needed 1.10x).
  Every other order lost more starts: the present one does well because its second account (FXIFY Pay Later) costs $5 up front.
- **D: ADOPTED for the $1,000 start.** Big loss 47.5% -> 34.0%, 38.0% -> 30.5% (seed 2), 48.5% -> 39.5%, 39.5% -> 28.5% (seed 3); first year $0.3K -> $7.1K, $5.0K -> $13.2K, $1.2K -> $7.2K, $7.9K -> $21.8K.
  Price: histories that lose, lose about $170-190 more. No effect at $1,500 and $3,000. From here the present plan includes it.

## Part E (written before running): FXIFY's $5 challenge from day one
**Facts (fxify.com price list and FAQ, saved 23 Dec):** Pass Now, Pay Later costs $5 at every size; activation only after passing: $79 / $184 / $345 / $569 / $1,029 for 10K / 25K / 50K / 100K / 200K. One account per size.
**Not published:** how long the activation may wait. Strict assumption: without the cash on the day of passing, the pass is lost.
**Variants, only until the first payout; afterwards the present plan** (an activated FXIFY account keeps its size and fills FXIFY's place):
- E1: present first account (FundingPips) plus one FXIFY challenge, always the largest size whose activation the cash left after the purchase covers. Rebuy after a failure. FundingPips is re-bought as now.
- E1s: as E1, but the activation may be at most one third of the cash left.
- E2: as E1, but FundingPips is re-bought only if the open FXIFY challenge's activation stays covered.
- E3: FXIFY alone (largest covered size); FundingPips only after the first payout.
At most one FXIFY account at a time, at most $200K, as adopted. Known at each decision: cash in hand, list prices, own account's pass or loss.
**Choice per start ($500, $1,000, $1,500, $3,000, $5,000)** on 2016-23, seed 1, +1: lowest big-loss share among variants whose median first-year profit is not below the present plan's.
**Adopt for that start** if on 2024-26 seed 1 and on both pools with seed 2 the big-loss share is never higher and the median first year never lower, and on average of these three big loss falls at least 3 points or the first year rises at
least 10%. A passed variant is re-run, and also shown with FXIFY's real activation costing 25% more.

## Result E (`docs/jx_runs/cfdlean_E_20261224.txt`): NOT adopted at any start
2016-23 seed 1 chose E1s at $3,000 and the present plan elsewhere. E1s at $3,000: big loss 8% -> 10% (2024-26 seed 1), 8% -> 14% and 8% -> 10% (seed 2); first year +20%, +13%, +38%. Big loss is higher in all three, so it fails.
Information for Jx only. Part D was re-run on both seeds: identical.
