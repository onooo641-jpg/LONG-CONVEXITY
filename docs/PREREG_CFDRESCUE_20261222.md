# PREREG CFDRESCUE (22 Dec 2026): can a different risk size rescue the CFD firms that failed?

**Why (Jx, 22 Dec):** "for the other cfd firms that didn't pass maybe we should try different methods".
What was already tried and stays closed: other exits (break-even, trailing, time stop: CFDMORE-A FAIL), entries and filters
(CFDDEEP/CFDBEST/CFDTREND FAIL), adding S&P/Dow (CFDBOOST: never won), a second trade on DAX/FTSE/Nikkei (CFDOPEN2 FAIL),
loss-based sizing (banned). Never tried on the failed firms: **risk per trade, set separately for the challenge and the
funded stage** (CFDBOOST did this only for firms that already passed). Also never priced: firms dropped at Stage 0 only for a
best-day/consistency rule. With one trade a day a smaller target can satisfy such rules, and the engine models them (`cons`).

## Part A: risk grid on every priced FAIL program
- **Programs:** every program whose latest Stage A verdict is FAIL in `docs/jx_runs/cfdfirms3_20261217.txt` or
  `docs/jx_runs/cfdfirms4_b*_20261221/2.txt` (the diagnostic batch 16d excluded), plus the Part B programs that FAIL.
- **Setting:** each program keeps its saved Stage A choice (entry rule, stop fraction f, target k) from its choice file
  (chosen on 2016-23 only). Nothing else changes: rules, leverage, costs, news handling, engine (`firm_sim2`, challenge
  frame `te` at challenge risk ER, funded frame at funded risk RF).
- **Grid:** ER in {0.5, 0.75, 1.0, 1.5, 2.0}% x RF in {0.5, 0.75, 1.0, 1.25, 1.5}% (25 cells; the program's own risk is the
  baseline). Positions are still capped by the firm's leverage, and the firm's float/day caps still breach.
- **Choice (knowable before 2024):** the cell with the best mean of the 3 worst calendar years 2016-23; ties go to the baseline.
- **Gates (unchanged from Stage A):** C1 2016-20 and 2021-23 >= 0; C2 NQ 2013-15 >= 0; C3 2024-26 > 0 at 2x cost;
  C4 2024-26 >= $10K/yr and $/yr / cash >= 2. SIMILAR = also >= $15K and ratio >= 4.
- **Context:** coin flip (200 runs, seed 1) at the chosen cell for any PASS/SIMILAR; the number of cells searched is printed.
- A rescued program is reported to Jx only after: rules status "rules read" (else flagged), Stage B ticks at the chosen
  risks (2024-26), and the 22-point rules gate. Its bot setting change (risk only) is a pre-registered setting change.

## Part B: consistency-rule firms (CFDFIRMS4 Stage A, `CFDF4_BATCH=19`, risk 1%)
From official pages (renders c4foxx, c4ngen, c4prpfy, c4xpips; 22 Dec):
- Foxx 1-Step 100K: $609, 7% target, 4% daily, 8% static, 1 day, 25% consistency (modelled in challenge and funded),
  weekly payouts, 80% (up to 90%), index leverage not published (sizing 8). Flagged (payout rules partly read).
- NextGen Funding Standard 2-Phase 100K: $529, 10% / 5%, 5% daily, 10% max (balance based), 3 days, funded best day <= 30%,
  indices 1:10 (sizing 4), payout cycle not read (14 days assumed), 80%. Flagged.
- Propify 2-Step Flex 100K: 8% / 5%, 5% daily, 10% static, 5 profitable days (>= 0.1%) per phase, funded 35% consistency,
  5 days and 3 profitable days per withdrawal, bi-weekly, 80%, max 1% risk per instrument incl. slippage (bot risk 0.8%);
  price not read ($499 assumed). Flagged.
- XPIPS 2-Step 100K: 8% / 5%, 4% daily, 10% max, 3 days, funded 20% consistency (approximated as a payout block), 5% cycle
  cap for the first 3 rewards, 30-day first cycle then 14 days, 80%, leverage 1:30 (sizing 12); price not read ($499 assumed).
  Flagged.
Not re-priced: Texaris (indices 1:5), The Proven Trader (not selling), EverFunded and Investabl bd40 (already priced: Part A).

Stages: Part B Stage A runs first (cheap), then Part A on all FAILs. No early pass.
