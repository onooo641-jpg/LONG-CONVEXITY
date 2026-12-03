# PREREG #870 (2026-12-03): two strategies built from the lessons, judged against the friend's improved setup

**Lessons used** (#863–#869):
- the edge is hit rate (small targets);
- it is NQ-specific and strongest since 2021;
- prop firms reward frequent, quick, fixed-size wins;
- the NY opening-range breakout is the other strong pattern, and it works on a different market condition.

**Benchmark:** friend's `ltf_sweep` NQ at $1,300 risk and 0.75R (#863 + #866), one account.

**A. "Fill the empty days" (one account, still one trade a day):**
- The friend's order and the NQ session ORB NY 15m order (1.25R, #829 stream) are both live.
- The first to fill is the day's trade; the other is cancelled. If one never fills, the other can.
- Both are known in real time: the first fill is the trade.
- $1,300 risk on both.

**B. His exact pattern in the London session (a separate account stream):**
- `ltf_sweep` with sweeps 03:00–07:00 ET (`session_start` 180, `session_end` 420), entries until 07:30 (450), flat at
  09:25 (565); every other rule original.
- 0.75R, $1,300.

**Model:** Lucid (scaling plan, DLL on open loss) and Topstep 50K Consistency (`better_865.evaluate`).
Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26.

**Pass:**
- **A** beats the benchmark if, at both firms, HOLDOUT ≥ 1.10 × benchmark and SEARCH and VALIDATE ≥ benchmark.
- **B** is an extra stream, not a replacement. It passes if, at both firms, it is positive in all three windows and
  HOLDOUT ≥ $3,000/yr per account.

**Command:** `uv run python -m scripts.lesson_870_20261203 | tee docs/jx_runs/lesson_870_20261203.txt`; re-run once.

## Result (`docs/jx_runs/lesson_870_20261203.txt`): both fail
- **A (friend + ORB NY, first fill; ORB takes 68% of days):**
  - Lucid HOLDOUT $9,383 vs benchmark $15,796 (worse); SEARCH $471 vs $3,659.
  - Topstep VALIDATE $15,005 / HOLDOUT $14,950 vs $7,379 / $14,192.
  - Fails at Lucid.
- **B (London-session sweep):**
  - HOLDOUT Lucid $1,739, Topstep −$502.
  - Weak and negative at Topstep. Fails.
