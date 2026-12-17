# PREREG CFDDEEP2 (2026-12-17): wider config search, one shared config, and firm combinations

Why (Jx, 2026-12-17): "find more firms with higher ROI ... don't use a specific size just because I gave an example;
find better configs and combinations too, 1000." CFDDEEP (`docs/PREREG_CFDDEEP_20261217.md`) searched 6 entry rules x
S x k x 2 flat times. This widens the rule set to ~7,000 configs per program, adds one shared config for all firms
(one bot), and prices combinations of firms (one account at each) on a common cash-flow line.

## Programs
The 13 programs that passed CFDDEEP Addendum C (risk ≤ 1%) plus the 10 that failed only there, same `FIRMS` table
(`scripts/cfddeep_firms_20261217.py`). Firms verified or added from the official renders (`cfd49`, `cfd50`) are
priced in an addendum before they are run.

## Grid (every input known at its decision time)
- Entry rules (one trade a day, RTH only):
  - OD(t): sign of close at t minus the 09:30 open, entry at t's close; t ∈ {09:35, 09:40, 09:45, 09:50, 10:00,
    10:15, 10:30, 11:00}.
  - ORB(n): opening range of the first n minutes (n ∈ {5, 15, 30}); first bar after the range whose high/low breaks it
    triggers a stop entry at the range edge (at the bar's open if it gapped through); both sides in one bar = no trade;
    no entry after 12:00.
  - PD: sign of the prior RTH close − open, entry 09:45. ODPD: OD(09:45) only when it agrees with PD.
  - GAPC / GAPF: continuation / fade of the overnight gap (09:30 open − prior RTH close, |gap| ≥ 5 pts), entry 09:35.
  - ODF: fade of OD(09:45) (control; never selected).
- Stop S ∈ {15, 20, 30, 45, 60, 90} pts; target k·S, k ∈ {1, 1.5, 2, 3, 4, 6}; flat at 11:00, 12:00, 13:30 or 15:55.
- Risk per trade ∈ {0.5, 0.75, 1.0}% of size (capped firms: {0.5, 0.75}%: the 0.9% cell failed slippage in CFDDEEP).
- Costs 1.5 pts per round trip; leverage cap per firm.
That is 16 rules x 6 x 6 x 4 = 2,304 trade sets x 3 risks ≈ 6,900 configs per program.

## Selection and gates (per program)
Chosen: highest mean of the 2016-20 and 2021-23 $/yr with both ≥ 0 (ODF never chosen). 2024-26 read once.
PASS: 2021-23 ≥ 0; 2024-26 ≥ $3,000/yr; ROI ≥ 49% (cash = worst dip); 2x cost 2024-26 > 0; +2 pts slippage on every
stop exit 2024-26 > 0; median 2024-26 of grid neighbours (±1 step in S, k, risk; same rule and flat) > 0.
Context: top-20-by-2016-23 median 2024-26 (selection haircut with ~6,900 configs), CFDDEEP's chosen cell for comparison.

## One shared config (one bot for every firm)
Chosen on the sum over all PASS programs of mean(2016-20, 2021-23) with every program ≥ 0 in both; 2024-26 read once
per program and in total. Same gates per program.

## Combinations (one account at each of N firms, run together)
For the shared config and for per-firm configs: every subset of the PASS programs up to 6 firms is scored on the summed
cash-flow line (fees, payouts and dates as simulated): 2024-26 $/yr, cash = worst dip of the summed line, ROI. Reported:
the best subset by 2024-26 $/yr for each cash budget ($5K, $10K, $15K, $20K, $30K), with the subset chosen on
2016-23 and read on 2024-26. Correlation is kept (same signal, same days). Firm clauses on trading the same strategy
elsewhere are flagged, not modelled.

Executable replay: every number comes from the day-by-day simulator (`scripts/cfddeep_firm_20261217.py`, self-tested
against the TFW and OFP simulators). Re-run identical for any PASS. Ledger, CANDIDATES (CFDDEEP2), NOTES_JX.
