# PREREG CFDSIZE 2026-12-18: smaller account sizes, same ROI?

**Question (Jx).** Can the CFD shortlist run on smaller accounts (5K/10K/25K/50K) for less cash at a similar return on
cash as the 100K accounts?

**Facts that decide it.** Every rule in the priced programs is a percentage of the account (target, daily loss, max
loss, risk per trade), so trades, passes and payouts scale with size; cash needed scales with the fee. ROI therefore
moves only with fee / size, plus three fixed things checked here: minimum payout (FundingPips: $500 for bank or Rise,
1% otherwise), minimum lot size (0.01), and any per-size rule differences.

**Data.** Fee per size from propfirmmatch's challenge lists (third-party, render cfd73), used only as a ratio to the
same list's 100K price; the 100K fee stays the one already priced from official pages. fee(size) = fee_100K x
list(size) / list(100K). Where a firm's own page shows a size's price, it overrides.

**Rule.** CFDIMPROVE engine and adopted settings per account (FundingPips at the official leverage), account size and
fee replaced, everything else unchanged; 2024-26 $/yr, cash (max hole 2021-26), ROI = $/yr / cash, and 16-20 / 13-15
$/yr. Executable: the same day-by-day legs and firm_sim2 as CFDIMPROVE (all inputs known at each decision).

**Reading.** A size is "similar ROI" if its ROI is >= 80% of the same program's 100K ROI and 16-20 and 13-15 are not
negative. Report the cheapest-cash row per program that meets it.

## Addendum A (before the final run, 2026-12-18)
- Prices: FundingPips, Finotive, Hola, WSFunded from propfirmmatch (cfd73, full list price); Funded Squad 1-Step Lite
  (89/139/289/469/729) and FunderPro Classic (69/109/219/319/539) from their own pages (cfd74, size buttons clicked).
  Finotive 1-Phase Pro is listed only at 50K/100K/200K.
- Context run `VMODE=disc`: the promo prices shown the same day (Finotive 65% off to 23 Dec, WSFunded 55% off,
  Hola 10% off; FundingPips none). Temporary, so context only; the reading uses list prices.
- FundingPips' payout minimum is applied as max(1%, $500 / size) (bank/Rise), so its 100K row differs slightly from
  CFDFPLEV (which had no minimum); cash here is the 2021-26 hole, as in the CFD-vs-futures table.

## Result (2026-12-18; list run re-run identical)
- **Below 50K the return on cash falls a lot** (5K-25K keep 9-64% of the 100K ROI): small accounts cost more per dollar
  of account, and FundingPips' $500 minimum payout delays small payouts. **50K keeps 82-94%** of the 100K ROI at every
  program except Finotive 1-Phase (63%) and Funded Squad (62%).
- Cheapest "similar ROI" per program (list prices, 2024-26 $/yr on cash): FundingPips 50K 16,008 on 1,412 (11.3x);
  Hola 50K 14,120 on 1,924 (7.3x); WSFunded 50K 18,546 on 3,002 (6.2x); Finotive Pro 50K 19,526 on 4,191 (4.7x);
  FunderPro 50K 14,237 on 3,828 (3.7x); Finotive 1-Phase and Funded Squad: 100K only.
- Promo prices (context, temporary): Finotive 65% off (to 23 Dec) makes Finotive 1-Phase 100K 39,490 on 1,592 (24.8x)
  and Finotive Pro 100K 43,741 on 1,599 (27.3x); WSFunded 55% off: 100K 39,978 on 2,045 (19.5x). This assumes every
  repurchase also gets a promo price.
Outputs: `docs/jx_runs/cfdsize_list_20261218.txt` (+ `_rerun`), `cfdsize_disc_20261218.txt`.
