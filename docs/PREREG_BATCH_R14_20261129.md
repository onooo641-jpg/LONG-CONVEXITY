# PREREG Batch R14 #780 (2026-11-29): #529 on November 2026, a month no registered test has seen

**Why.**
- Every #529 test ended on 2026-10-31 (WK2 S2, R9, R12, R13), but the HL candle file now runs to 2026-11-25.
- The forward-test dry run (2026-11-15 onward) previewed a weak fortnight for #389 and #520.
- This checks whether November 2026 falls outside #529's historical monthly range **before** the registered forward test starts on
  2026-12-01.

**Rule:** #529 on HL exactly as in R9/R12 (`f529`), on the $15K pot.
- **Harsh case:** 2% through, costs × 3. **Base case:** 0.5% through, costs × 1.
- **Window:** fills 2026-11-01..2026-11-24 (the last day whose next close, Nov 25, exists).

**Comparison:** the monthly harsh P&L distribution over 2024-02..2026-10 (33 months): its percentile, the worst month and the median.

**Flag (not pass/fail):**
- **"OUTSIDE RANGE"** if November's harsh P&L is below the worst historical month.
- **"LOW"** if it is below the 10th percentile.
- **"IN RANGE"** otherwise.

The flag does not change the registered forward test (2026-12-01 → 2027-01-26). It informs sizing caution only.

```
uv run python -m scripts.batch_r14_20261129 | tee docs/jx_runs/batch_r14_20261129.txt
```
