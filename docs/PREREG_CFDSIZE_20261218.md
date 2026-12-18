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
