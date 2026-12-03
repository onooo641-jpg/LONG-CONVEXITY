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

## Addendum H (2026-12-03, Jx: "not random, based on what we have"; written before any combination's result was read)
Replaces addendum G's sampling plan. Selection and reporting (C–F) are unchanged.
- **Already run (kept, labelled `random`):** the 138 seed-1 combinations with index 0–132, 134, 135, 136, 138, 139.
- **Rest of 1–250 (labelled `prior` / `explore`):** drawn from what we already knew before this search.
  - Each setting value gets a prior score: min over Lucid/Topstep of (SEARCH 2016–20 + VALIDATE 2021–23) $/yr, taken
    from the one-at-a-time tests #867 (`docs/jx_runs/friend_rules_867_20261202.txt`) and #866
    (`docs/jx_runs/friend_sltp_866_20261202.txt`).
  - Values never tested one at a time (min_penetration 0.5, target 0.5 and 0.6) get that setting's mean, i.e. neutral.
  - HOLDOUT figures are not used.
  - Each value is drawn with probability ∝ exp(z), where z is its score standardised across the setting's values.
  - Each combination is 70% prior-drawn and 30% uniform (`explore`). Seed 3.
- **251–500 and 501–750 (labelled `guided` / `explore`):** re-learned from all results so far, as in G.
  - Each value's score is the mean, over the evaluated combinations using it, of min over firms of
    (SEARCH + VALIDATE); never HOLDOUT. Sampling is 70% guided, 30% explore.
  - Seeds 2 and 4. Learning is repeated, so early luck cannot lock the search in.
- **751–1,000:**
  - First, `refine`: every not-yet-evaluated one-step neighbour (one setting moved to the adjacent value) of the top 10
    combinations by the same 2016–23 score. Taken in parent-rank order, up to 250, so the best areas are mapped
    thoroughly and nothing better is missed right next to a good one.
  - Any remaining slots are guided/explore, re-learned from 0–749. Seed 5.
- Every result records its phase. The report shows phase counts in Jx's list.

## Addendum I (2026-12-03): where it runs (speed only, no rule change)
- **Where:** rounds 1–3 run on GitHub Actions (`.github/workflows/combo868.yml`): 20 runners × 4 processes each.
  - The repo is public, so this costs nothing.
  - Same code, same `data/raw` shards. Results are committed to `data/combo868/`.
- **Why the data is the same:** CI data ends 2026-12-01, the local run's 2026-11-27. Every window ends by 2026-10-29
  (`HI`), so no result can change.
- **Extra input:** CI needs `data/processed/ideas_orders_NQ.parquet` (read at import by a helper module). The identical
  file is committed at `data/public/combo868_ci/`.
- **Identity check:** combinations computed both locally and in CI must be byte-identical in their `ev` figures. Any
  difference stops the CI path.
- **Identity check result (round 1):** 56 combinations computed both locally and in CI. All 56 have the same `kw`,
  `phase` and `ev`. The CI path stands.

## Addendum J (2026-12-03, after the verdict line, before any robustness figure): robustness of the passing combination
The merge printed one registered PASS:
- **W** = lookback 6, penetration 2.0, confirm 45, FVG 0.5, entry mid, buffer 0.5, target 0.5R, max risk 60.
- **B** = the original rules at 0.75R.

These checks can only kill W; they cannot add a new pass. Each runs on the executable book (`simulate` on
`generate_orders`), $1,300 risk, both firms.

| Check | Rule for W to survive |
|---|---|
| R1 exit fills "through" (target needs one tick beyond) | W ≥ B (B under the same stress) in VALIDATE and HOLDOUT at both firms |
| R2 entry fills "through" | same |
| R3 both "through" | same |
| R4 entry 1 minute late (each order's `valid_from` + 1 min) | same |
| R5 coin flip, full 2016–26, 200 runs, seed 1 | W real > coin-flip median at both firms |

- **Kill rule:** W fails robustness if any of R1–R5 fails. Absolute $/yr is reported for every row.
- **Information only:** the same checks for the next two held-out-pass rows of Jx's list (#2 and #3).

Command: `uv run python -m scripts.robust_868_20261203 | tee docs/jx_runs/robust_868_20261203.txt`; re-run once.
- **Addendum E done (2026-12-03):** the top 3 vetted combinations are in the daily forward log as paper variants:
  `ltf_sweep#868W` (the pass), `ltf_sweep#868a` and `ltf_sweep#868c` (`bridge/signals.FRIEND_VARIANTS`,
  `scripts/forward_822.py`).
  - The live-engine replay equals the whole-day replay on 26 Nov, 30 Nov and 1 Dec.
  - Never traded live unless Jx chooses.
- **Robustness re-run (2026-12-03):** identical output.
- **Replay gate for W (2026-12-03):** over the last 60 sessions (2026-09 to 2026-12-01, Databento), the live engine
  (`forward_822.run_model`) sent exactly the whole-day replay's orders on **60 of 60 days**, for W and for his
  original rules. W does not repaint.
