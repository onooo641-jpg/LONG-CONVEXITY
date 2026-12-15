# PREREG ZIDEAS3 (2026-12-15): last batch: more trading days only where they pay (by phase)

**Why.** Jx asked for "one last time ... only high potential ... lessons learnt".

**Lessons from 39 failures (ZIDEAS, ZIDEAS2):**
1. Z's profit at Lucid comes from the rules: a loss costs at most the fee, and passes get paid. It does not come
   from Z's edge (Z alone loses money; the inverse also loses).
2. Filters that cut trades slow the pass rate and lose money.
3. The only change that raised profit was adding trading days: D1 +ES first fill, +97% in 2021–23. But it cost
   start-up cash and was worse on 2024–25 starts. ES alone loses, so its value is in filling days NQ leaves empty,
   not in ES itself.
4. Already tested, so excluded:
   - sizing near the target (ROOMSIZE)
   - risk by phase (PHASERISK)
   - consistency and loss-limit options (ZLEVERS2)
   - account size and payout timing (ZLEVERS)
   - buying order (SEQZ, STAGGER, ROTATEZ)

**Hypothesis.** Extra days help most in the evaluation, where speed to pass is what earns. In the funded account the
lower-quality extra trades mainly add drawdown. So add days only in the evaluation and keep plain Z funded and live.
The reverse arrangement and the W book are included to show which part drives the result.

## Variants (one LucidFlex 50K, model identical to ZIDEAS; worse of on-time / 1 min late)
"First fill" means the first order of the day to fill, among the books listed, is taken and the others are skipped,
known at fill time (as in D1). Evaluation and funded/live books are switched by monkeypatching `L.eval_phase` /
`L.funded_phase` / `L.live_phase`, the same code as ZIDEAS C1/C2.

| # | Variant | Evaluation book | Funded + live book |
|---|---|---|---|
| P1 | D1-EVAL | first fill NQ, ES | Z |
| P2 | D1-FUND | Z | first fill NQ, ES |
| P3 | D2-EVAL | first fill NQ, ES, YM | Z |
| P4 | ZW-EVAL | first fill Z, W (both NQ) | Z |
| P5 | ZW-ALL | first fill Z, W | first fill Z, W |
| P6 | ZWES-EVAL | first fill Z, W, ES | Z |

W is `FRIEND_VARIANTS["ltf_sweep#868W"]`, selected on 2016–23 data (#868). Any W variant is checked on 2024–26 too,
which is the HOLDOUT window here.

## Stage 1 pass (unchanged)
1. $/yr ≥ 1.05 × base in each of SEARCH 2016–20, VALIDATE 2021–23 and HOLDOUT 2024-01..2026-10.
2. Worst cash ≤ 1.2 × base cash ($2,882).

The base must reproduce ZLEVERS R1300.

## Stage 2 (automatic for every Stage 1 survivor, same script)
- **Setup:** 5 LucidFlex 50K, 1 min late, 118 monthly starts 2016-01..2025-10, CrossTrade $49/month, `BZ.plan_from`.
  The phase books are switched the same way in each worker.
- **Adopt only if all three hold, against Z copies:**
  1. Median 24-month net ≥ 105% of copies.
  2. 50% cash no worse.
  3. Median $/yr to end on 2024–25 starts ≥ copies.
- **Copies must reproduce SEQZ** ($3,904 / $40,134), or the run is void.

## Re-run
Per Jx (2026-12-15), only an adopted variant is re-run, and its output must be identical.

## Output
`docs/jx_runs/zideas3_20261215.txt`.

## Result (2026-12-15)
`docs/jx_runs/zideas3_20261215.txt`. The base reproduces ZLEVERS. **No variant passes Stage 1, so there is no
Stage 2.**

**The hypothesis is refuted.** Extra days in the evaluation only lower profit:
- P1 D1-EVAL: −21% / −9% / −19%.
- P3 D2-EVAL: +19% / −96% / −25%.
- P4 ZW-EVAL: −26% / −14% / +2%.

**D1's gain came from the funded phase, not the evaluation.** P2 D1-FUND (ES first fill only when funded) gains +149%
in 2021–23 and +19% in 2024–26. It loses 17% in 2016–20, and its worst cash, $2,883, is $1 over the limit. So it
fails.

P5 ZW-ALL fails 2024–26 (−1%). P6 fails 2024–26 (−23%).

**Verdict: nothing adopted; keep Z copies.** Not re-run: nothing passed, per Jx.
