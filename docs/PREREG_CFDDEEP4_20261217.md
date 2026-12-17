# PREREG CFDDEEP4 (2026-12-17): better strategies, setup levers and more programs for the CFD prop book

Jx: "Once more, with better setup advantages and strategies and config with more firms." Follows CFDDEEP2 (20 PASS
programs, `docs/PREREG_CFDDEEP2_20261217.md`). Search gate: same payer (prop-firm fees), executable day-by-day replay.

## Part S: multi-market strategies (script `scripts/cfddeep4_20261217.py`)
- Data: Databento 1m continuous futures as CFD proxies: NQ = US100, ES = US500, YM = US30 (local, 2015-2026-10-28).
  RTY dropped (data start 2017-07; not offered at every firm). Costs (round trip, assumed CFD level): US100 1.5 pts,
  US500 0.5 pts, US30 3.0 pts; gate at 2x.
- Book: one account trades every market in the chosen set on each day it signals. Total risk per day r ∈ {0.5, 0.75,
  1}% (capped programs {0.5, 0.75}%) split equally across the markets in the set; stop = s × entry price, s ∈ {0.08,
  0.10, 0.15, 0.20, 0.30}%; target k × stop, k ∈ {2, 3, 4, 6}; flat at 12:00 or 15:55 NY. Day rows are merged across
  markets: P&L summed, MAE and MFE summed (as if every market hit its worst point at the same moment; conservative for
  loss limits and trailing floors); total notional capped at the program's leverage.
- Rules (decision inputs known at entry): OD 09:35/09:45/09:50/10:00/10:30 (sign of close at t minus 09:30 open),
  ORB15/ORB30 (first break of the opening range before 12:00), **new** ODT 09:35/09:50 (OD only when it agrees with the
  20-day trend: last RTH close vs the mean of the last 20 RTH closes, all from previous days), ODF 09:50 (fade, control,
  never selected).
- Market sets: all 7 non-empty subsets of {NQ, ES, YM}. Configs per program: 10 rules × 5 × 4 × 2 × 7 × 3 = 8,400
  (5,600 for capped programs).
- Programs: the 20 CFDDEEP2 passes with their modelled rules (Addendum A/B), unchanged.
- Selection, windows, gates: as CFDDEEP2 (chosen on mean of 2016-20 and 2021-23 with both ≥ 0; 2024-26 read once;
  PASS needs 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49%, 2x cost > 0, slippage > 0, neighbour median > 0). Slippage
  here: +0.01% of price on every stop exit (≈ 2 NQ pts today). Reported beside it: best NQ-only config, the top-20
  median, the fade control, and which market sets fill the top 50.
- Decision: Part S "improves" a program only if its chosen config is multi-market AND beats that program's CFDDEEP2
  NQ-only holdout figure; otherwise CFDDEEP2 stays.

## Part L: setup levers (on the PASS book, after Part S; script written before reading Part S output)
1. Promo fees: each PASS program re-priced at the discount price PropFirmMatch shows on 2026-12-17 (render `cfd53`),
   sensitivity only; verdicts stay on list fees.
2. Several accounts at one firm: combinations may hold up to 3 accounts of the same program (same config, so the same
   cash line times n), at most 6 accounts in total, only where the firm's allocation or account cap allows it
   (unknown cap -> max 2, flagged). Same budget selection as CFDDEEP2 (chosen on 2016-23).
3. Account size: where 50K and 200K fees are listed, the chosen config at that size (same % rules).

## Part F: more programs and firms
Challenge tables for 32 firms from PropFirmMatch (render `cfd53`, 2026-12-17). Programs at firms already cleared for own
bots and Malaysia that were not yet priced are added with the CFDDEEP2 NQ grid (and the Part S grid if Part S improves
programs); new firms go through Stage 0 (bots, Malaysia, closures) first. Fees at list price. Each is recorded in an
addendum here before it is run.

Every number from the day-by-day simulator (`scripts/cfddeep_firm_20261217.py`); re-run identical for PASS; ledger,
CANDIDATES (CFDDEEP4), NOTES_JX.
