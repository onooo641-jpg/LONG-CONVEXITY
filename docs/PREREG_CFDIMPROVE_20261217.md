# PREREG CFDIMPROVE (2026-12-17): 60-second hold fix, phase risk, stop-and-reverse for the CFD shortlist

**Why (Jx, 2026-12-17):** "I approve and find way to improve the strategies as well" (approval for a strategy change to
meet Funded Squad's and WSFunded's 60-second minimum hold; 4.8% / 3.5% of steady trades exit within the first minute).

**Programs and base.** The CFDFIRMS3 shortlist after the reviews check, each with its saved setting
(`docs/jx_runs/cfdfirms3_choice.txt`, all OD 09:35/09:50, f 0.125, k 8) and rules from `scripts/cfdfirms3_20261217.P`:
FundingPips 1-Step Flex (lev 5), Finotive 1-Phase (10), Finotive 1-Phase Pro (10), Funded Squad 1-Step Lite (10,
conservative: unconfirmed), WSFunded Ultra 2-Phase (20), Hola Prime 1-Step Fly (20), FXIFY Pro 2-Step (10), FunderPro
Classic (10, unconfirmed). Monevis and Atmos are out (payout reports). Cost, news rule, firm_sim, windows and the C1-C4
pass rules exactly as CFDFIRMS3. BASE = the saved setting at these leverages, risk 1%, recomputed in the same run.

**Decision times.** Entry at the signal-bar close (bars to then, 20-day range known at the previous close). H1 decisions
use only the bar(s) after entry as they close. Phase risk uses the account phase known before the trade (eval/funded).
SAR's reverse entry happens at the stop fill, known when the stop trades. No trade is chosen or dropped by later outcomes.

## Part H: 60-second hold (H1)
Rule: no stop or target exit during the first minute after entry (the 1-minute bar after the entry bar), except an
emergency stop at 1.4 x the stop distance. At that bar's close (60 s after entry): if the close is beyond the stop or the
target, exit at that close; otherwise the normal stop and target apply from the next bar. Emergency exits close within
60 s and are counted as violations. MAE includes the first minute's adverse move (up to 1.4 x stop).
Applied to every program (report), required at Funded Squad and WSFunded.
**H1 PASS at a program:** C1-C4 hold under H1 and emergency exits <= 1 per year on 2024-26. Funded Squad and WSFunded
return to the shortlist only on an H1 PASS.

## Part P: phase risk
Evaluation risk e in {1.00%, 1.25%, 1.50%} with funded risk 1% (H1 where Part H requires it). Each program picks e by
the CFDFIRMS3 steadiness rule (best mean of its 3 worst calendar years 2016-23; ties by the 8-year mean). **ADOPT** e > 1%
only if, versus BASE (H1 version where required): 2024-26 $/yr >= BASE, NQ 2013-15 >= 0, and 2024-26 cash <= 1.25 x
BASE cash. Eval risk is capped below each evaluation's daily loss limit / 2.

## Part S: stop-and-reverse once (SAR)
If the first trade is stopped (not at the emergency level) before 12:00 New York, open one trade in the opposite
direction at the stop price, same stop distance and k, flat 15:55. One reverse per day. **ADOPT** SAR at a program only
if its 2016-23 worst-3-year mean beats BASE's, and then 2024-26 $/yr >= BASE, NQ 2013-15 >= 0, 2x cost 2024-26 > 0,
cash <= 1.25 x BASE cash.

**Reported, not gating:** violations under BASE (trades closing < 60 s), coin flip of any adopted change is not re-run
here (same signal), per-year table for adopted variants.

**Executable.** `scripts/cfdimprove_20261217.py`, day by day and trade by trade (firm_sim with per-phase trade sizes).
Adopted results are re-run once and must match; failures recorded once.

## Result of the registered run (`docs/jx_runs/cfdimprove_20261217.txt`)
- H1 FAILS everywhere on the emergency count: the 1.4 x stop is hit in the first minute 6.0 times a year (2.8 at Funded
  Squad's 09:50 setting), above the 1/yr limit. Funded Squad and WSFunded stay out under H1.
- P ADOPT: FundingPips 1.50% eval risk (20,997 -> 22,896, cash 1,332 unchanged; 1:5 leverage caps the size), FXIFY Pro
  2-Step 1.25% (27,868 -> 30,916, cash 5,970 -> 5,391), FunderPro Classic 1.50% (24,891 -> 29,233, cash 3,773 -> 4,583).
  No change at Hola, Finotive 1-Phase, Finotive 1-Phase Pro (cash bar or 2024-26 bar).
- S (stop-and-reverse) adopted nowhere: its 2016-23 worst-3 mean is below BASE at every program.

## Addendum A (2026-12-17, after the run, before this check): H2 for Funded Squad and WSFunded only
H2 = no exit of any kind during the first minute after entry (no emergency stop); at that minute's close, exit if
beyond the stop or target, else normal stop/target. The whole first-minute adverse move counts in MAE and in the floating
loss, so the firm's daily loss, max loss and Funded Squad's 1.5% floating cap breach the account in the replay when hit.
Exits within 60 s are zero by construction. **H2 PASS** = C1-C4. On an H2 PASS, Parts P and S run on the H2 base with
the registered rules. Reported: the largest first-minute adverse move in stop units, and float-cap breaches per year.
This is a second attempt at the hold fix (weaker evidence than a first pass).

## Result of Addendum A (`docs/jx_runs/cfdimprove_h2_20261217.txt`, re-run identical; the printout's "H1 verdict" line reads H2)
- WSFunded Ultra: H2 PASS (10,864 / 19,768 / 35,686, cash 2,645, 13-15 15,053, no exits < 60 s); P ADOPT 1.50% eval risk
  -> 37,646 / cash 3,174. Back on the shortlist. Largest first-minute move 4.6 stops; > 1.5 stops on 49 of 2,990 days.
- Funded Squad: H2 PASS but weak: 2024-26 30,726 -> 20,220, cash 8,019 (ratio 2.5; below the SIMILAR bar of 4), 2x cost
  7,159. The 1.5% floating cap breaches on fast first minutes. P and S: no change. Kept only as a low-priority extra.
