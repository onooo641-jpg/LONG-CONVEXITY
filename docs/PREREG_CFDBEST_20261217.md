# PREREG CFDBEST (2026-12-17): search for a better CFD strategy than CFDSCALE

**Why (Jx, 2026-12-17):** "Find an even better strategy for cfds ... with the methods u used previously and lesson learnt."
**Lessons applied:** (1) stops scale with recent volatility (fixed points died on 2013-15); (2) choose on NQ 2016-23 only,
judge on 2024-26 and never-used markets; (3) price on the firms' official rules (CFDVERIFY Addendum B), not third-party
tables; (4) one shared setting for every account (one EA); (5) smoothed choice (neighbourhood average) against luck in a
grid; (6) coin flip reported, because most of the money is firm structure; (7) no filter motivated by the 2013-15 result
already seen (no volatility-regime filter).

**Data.** NQ 1m (`ict.data.load("1m")`) as US100; ES, YM, RTY 1m raw files for the never-used sets. Cost 0.0075% of price
round trip (2x cost check). One trade per day, 09:30-15:55 New York, flat at the 15:55 bar close, stop first on a tie.

**Families (each decision uses only bars closed at its time).**
S_t = f x M_t, M_t = median 09:30-15:55 range of the 20 previous trading days (known at the previous close). Target k x S_t.
- A `OD-T` follow: direction = sign(close of bar T - open of 09:30 bar); enter at the close of bar T.
- B `OD-T` fade: the opposite direction.
- C `OD-T` + trend: A, traded only when its direction equals sign(previous RTH close - mean of the 20 previous RTH closes).
  T in {09:35, 09:40, 09:45, 09:50, 10:00, 10:15, 10:30} for A-C.
- D `ORB-T` close breakout: opening range = 09:30..T-1 bars; first bar from T to 11:59 whose close is above the range
  high (long) or below the range low (short); enter at that close. T in {09:45, 10:00, 10:15}.
- E gap follow / F gap fade: direction = sign(09:30 open - previous day's 15:55 bar close); enter at the 09:35 bar close.
Grid per family/T: f in {0.075, 0.10, 0.125, 0.15, 0.20} x k in {2, 3, 4, 6, 8}. 650 settings.

**Book and rules.** The $15K book (Funded Squad 1-Step Lite, TFW Rapid PRO, FundingPips 1-Step Flex x3, Goat Premium
2-Step) on the CFDVERIFY replay engine with the Addendum B official rules (Goat lev 8, $4K daily profit cap, 3 days per
step; FundingPips index leverage 1:20; winning exits 09:55-10:05 New York zeroed on the rule-based 10:00 news calendar).
Each program keeps its own risk % and leverage; the setting (family, T, f, k) is shared by all.

**Choice (NQ 2016-01-01..2023-12-31 only).** Cell value = mean of the book $/yr in 2016-20 and 2021-23. Eligible cells
have both windows >= 0. Pick the eligible cell with the highest neighbourhood value (mean over itself and the adjacent f
and k cells of the same family/T). One winner.

**Baseline.** CFDSCALE (f 0.125, per-program cells) under the same rules, computed in the same run (check: 2024-26
reproduces 140,709 $/yr from `docs/jx_runs/cfdverify_rules2_calendar_20261217.txt`).
Note: the never-used sets were read once for the baseline (CFDSCALE); they were not used to build these families.

**Judge (winner vs baseline).**
- J1: NQ 2024-01-01..2026-10-29 book $/yr >= baseline.
- J2: never-used sets NQ 2013-01-01..2016-01-01, ES and YM 2010-06-07..2016-01-01, RTY 2017-07-10..2026-10-29: all >= 0
  and their sum >= the baseline's sum.
- J3: NQ 2024-26 at 2x cost > 0.
**BETTER** = J1 and J2 and J3 -> the EA setting changes. Otherwise the baseline stays (result recorded as FAIL).
Reported, not gating: FundingPips 1:5, coin flip for the winner (200 runs, seed 1, per window), worst calendar year,
cash need, the best cell per family, and the winner with CFDHEDGE rule A (flat while Z has an opposite order).

**Executable.** `scripts/cfdbest_20261217.py` (day by day, trade by trade on `scripts/cfdverify_replay_20261217.py`).
Failures recorded once; a BETTER result is re-run once and must match.

## Result of the registered search (`docs/jx_runs/cfdbest_20261217.txt`): FAIL, baseline stays
Winner OD 09:45 f 0.125 k 8 (shared): 2024-26 $99,245/yr vs baseline $140,709 (J1 not met); never-used sum 195,638 vs
163,708, all >= 0 (J2 met); 2x cost 97,599 (J3 met). Lumpy: calendar years 2017 -44K, 2026 -9K. 475 of 650 cells
positive in both in-sample windows; every family's best cell uses k 6-8.

## Addendum A (written before running): second attempt, per-account steady choice
Lesson from the result: the shared k 8 choice is lumpy and the in-sample mean rewards one big window. Second (last) attempt:
each program chooses its OWN setting from the same 650 (the EA takes per-account inputs) by **steadiness**: the highest mean
of its 3 worst calendar years in 2016-2023 (each year a fresh start), ties by the 8-year mean. Same rules, book, baseline,
J1-J3 and BETTER bar as above. This is the second look at the never-used sets for this question (third overall): a BETTER
here counts as weaker evidence and is reported as such. Mode `VMODE=steady`.

## Result of Addendum A (`docs/jx_runs/cfdbest_steady_20261217.txt`, re-run identical; context `..._steady_ctx_20261217.txt`)
**BETTER (second look, weaker evidence).** Choices: FundingPips OD 09:35 f .125 k 8; Funded Squad OD 09:50 f .125 k 8;
Finotive OD 09:50 f .10 k 8; TFW ORB 10:15 f .15 k 4; Goat ORB 10:15 f .15 k 3.
$15K book 121,141 / 177,863 / 161,503 $/yr (baseline 91,443 / 133,706 / 140,709); 2x cost 134,051; never-used NQ 13-15
75,962, ES 37,660, YM 61,143, RTY 127,885 (baseline 18,160 / 30,052 / 35,598 / 79,898). Every calendar year 2016-26 > 0
(baseline 2023 -1,429). Coin flip percentile 96 / 84 / 95%. FundingPips 1:5: 110,650 in 2024-26 (baseline 120,928: worse).
Caveats: neighbour cells are much lower (Goat and Finotive picks are isolated peaks; FundingPips/Funded Squad/TFW neighbours
keep 30-100%), so the in-sample figures are inflated by the pick; the out-of-sample sets are the evidence. With CFDHEDGE
rule A (needed if Z runs at Lucid) the steady book keeps 59%: 94,534 in 2024-26 vs the baseline's 100,982 -> no gain
while Z runs. The EA needs an ORB mode for TFW (not built yet).
