# PREREG #868 (2026-12-03): random combination search over the friend's settings (test only)

**Asked by Jx:** "there are thousands of combinations". #866/#867 varied settings one or two at a time. This tests
combinations, with a bar raised for the number of tries.

**Space** (values drawn independently, uniformly, seed 1; 200 combinations):
- `lookback_candles` {2, 3, 4, 6, 8};
- `min_penetration` {0.25, 0.5, 1.0, 2.0};
- `confirm_within_bars` {10, 20, 30, 45, 60};
- `min_fvg_size` {0.25, 0.5, 1.0, 2.0};
- `entry_at` {mid, shallow, deep};
- `stop_buffer_points` {0.5, 1.0, 2.0};
- `target_r` {0.5, 0.6, 0.75, 1.0, 1.25};
- `max_risk_points` {60, 90, 120, 200}.

Fixed: the session window, one trade a day, $1,300 risk, NQ. Prop model as #865 (Lucid with scaling plan and DLL on open
loss; Topstep 50K Consistency).

**Benchmark:** the #866 setup (original rules, target 0.75R).

**Selection without the holdout:** rank by the minimum over both firms of (SEARCH 2016–20 + VALIDATE 2021–23) $/yr.
The top 3 go to HOLDOUT.

**Pass:** a top-3 combination whose HOLDOUT (2024–26) $/yr is **≥ 1.20 × the benchmark's at both firms**, and
whose SEARCH and VALIDATE are each ≥ the benchmark's at both firms.
- The holdout is looked at once, for those 3 only.
- Everything is reported.

**Command:** `uv run python -m scripts.friend_combo_868_20261203 | tee docs/jx_runs/friend_combo_868_20261203.txt`

## Addendum A (2026-12-03 ~01:00 UTC, before any combination's result was read): 1,000 combinations
- Jx: 200 is not enough. N = 1,000, drawn from the same seeded sequence, so the first 200 are unchanged and kept.
- Selection and pass rule unchanged: top 3 by min over firms of SEARCH+VALIDATE; HOLDOUT ≥ 1.20 × benchmark at both
  firms; SEARCH and VALIDATE ≥ benchmark.
- **Speed:** bars from 2015-12-01 instead of 2010-06 are used only if a check shows the trades are identical; all
  scoring starts 2016-01-01 anyway.

## Addendum B (2026-12-03, before any combination's result was read): 2010–2015 as a further check
- #869 showed the friend's setup has no edge in 2010–15.
- For the top 3, the EARLY window (2010-06..2015-12) is also scored.
- **A pass now also requires EARLY $/yr ≥ the benchmark's EARLY $/yr at both firms** (benchmark: Lucid −$245,
  Topstep −$715).

## Addendum C (2026-12-03, Jx's decision, before any combination's result was read): focus on the 2021–26 regime
Jx: "we should focus on the 2021–26 regime because that's what we're trading on; holding up in 2010–15 is a bonus."
- **Selection:** rank by the minimum over both firms of VALIDATE (2021–23) $/yr only.
- **Pass:** a top-3 combination whose HOLDOUT (2024–26) is ≥ 1.20 × the benchmark's at both firms, and whose VALIDATE
  is ≥ the benchmark's at both firms.
- **Information only (not pass conditions):** SEARCH (2016–20) and EARLY (2010–15). They are reported as the
  robustness bonus.
- Addendum B's EARLY condition and the original SEARCH condition are replaced by this.
- Risk stated: choosing among 1,000 combinations on 3 years makes lucky winners likelier. The 20% holdout bar at both
  firms is kept for that reason.

## Addendum D (2026-12-03, Jx's refinement, before any combination's result was read): vet on past years before the holdout
Jx: shortlist several configurations that beat his in 2021–23, then vet them on past years. They only have to be no
worse than his there. Final procedure (replaces addendum C's pass rule):
1. **Shortlist:** the top 20 by the minimum over both firms of VALIDATE (2021–23) $/yr, keeping only those ≥ the
   benchmark's VALIDATE at both firms.
2. **Vet:** keep shortlisted combinations whose SEARCH (2016–20) and EARLY (2010-06..2015-12) $/yr are ≥ the
   benchmark's at both firms.
3. **Holdout:** the top 3 vetted (by step-1 score) are scored on HOLDOUT (2024–26) once. PASS if HOLDOUT ≥ 1.20 × the
   benchmark's at both firms.

Benchmark: the original rules at 0.75R, $1,300.

## Addendum E (2026-12-03, before any combination's result was read): plateau tie-break, and forward logging
- **Plateau check in step 1:** for each shortlisted combination, its one-step neighbours among the 1,000 (combinations
  differing in exactly one setting by one grid step) are listed, with their mean VALIDATE score (minimum over firms).
  A shortlisted combination whose neighbours average below the benchmark's VALIDATE is flagged "lone peak" and moves
  after the non-flagged ones in the vetting order. Nothing is removed for lack of neighbours.
- **Forward logging:** whatever the verdict, the top 3 vetted combinations are added to the daily forward log
  (`forward_822`) as paper variants, so unseen evidence accumulates from the next session.

## Addendum F (2026-12-03, Jx's decision, before any combination's result was read): list every qualifier
Jx: select on all of 2021–Nov 2026, vet on 2016–20, and show **every** combination that meets the criteria, not
only the top 3. Jx then decides.
- **Jx's list:**
  - every combination whose 2021-01..2026-10 $/yr (VALIDATE and HOLDOUT together, time-weighted) is ≥ the
    benchmark's at **both** firms;
  - and whose SEARCH (2016–20) $/yr is ≥ the benchmark's at both firms.
  - Sorted by the minimum over firms of the 2021–26 $/yr; every window printed.
- **Stated cost:** with 2024–26 used for choosing, no unseen backtest years remain; the forward log is the only
  judge for this list.
- **Flag per listed combination: "held-out pass"** if it also meets the stricter rule (VALIDATE ≥ benchmark and
  HOLDOUT ≥ 1.20 × benchmark at both firms). This shows which ones are more than a recent fit.
- **Also reported:** the plateau flag (addendum E), and EARLY 2010–15 as information for the top 20 of the list.
- Addendum D's procedure is still printed (the stricter view) for comparison.

## Addendum G (2026-12-03, Jx's idea, before any combination's result was read): learn after 250, then guided sampling
- **Combinations 1–250:** the original random sequence (seed 1), unchanged.
- **After all 250 are done, automatically (no human looks first):**
  - each setting value gets a score: the mean, over the 250, of min over firms of (SEARCH 2016–20 + VALIDATE 2021–23)
    $/yr for combinations using that value;
  - **HOLDOUT (2024–26) is never used for learning**, so the held-out flag keeps its meaning.
- **Combinations 251–1,000** (deterministic, seed 2): each new combination is drawn 70% "guided" and 30% uniform random
  (exploration).
  - Guided means each setting's value is drawn with probability ∝ exp(z), where z is that value's score
    standardised across the setting's values.
  - Duplicates are skipped.
- Selection and reporting rules (addenda C–F) are unchanged. Every listed combination states whether it came from the
  random or the guided phase.
