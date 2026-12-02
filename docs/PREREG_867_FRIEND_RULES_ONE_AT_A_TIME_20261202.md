# PREREG #867 (2026-12-02): each of the friend's rules varied one at a time, judged on prop results (test only)

**Asked by Jx:** vary each of the strategy's nine rules. Rules 5–6 (stop buffer, target) are in #866; rule 9 (size)
in #863. Fixed here:
- the 09:30–15:00 sweep window (CLAUDE.md: the 11:00 cutoff must not be reinstated);
- one trade a day (the prop model is exact only then).

The live strategy stays the original unless a variant passes **and** Jx decides to switch.

**Variants (one field changed at a time, everything else original):**
1. `lookback_candles` ∈ {2, 3, 6, 8} (original 4)
2. `min_penetration` ∈ {1.0, 2.0} points (original 0.25)
3. `confirm_within_bars` ∈ {10, 20, 45, 60} (original 30); `require_choch` = False (original True)
4. `min_fvg_size` ∈ {0.25, 1.0, 2.0} (original 0.5); `entry_at` ∈ {shallow, deep} (original mid; new test-only option,
   default unchanged and verified identical)
7. `entry_deadline` ∈ {14:30, 15:00} (original 15:30); `exit_minute` = 15:30 (original 16:00)
8. `max_risk_points` ∈ {60, 90, 200} (original 120); `min_risk_points` ∈ {5, 10} (original 1)

**Model:** NQ, $1,300 risk, one account at Lucid (scaling plan, DLL on open loss) and Topstep 50K Consistency
(`better_865.evaluate`).

**Rule (per rule family):**
- pick the variant with the best VALIDATE (2021–23) $/yr summed over both firms;
- **adopt only if**, at both firms, its HOLDOUT (2024–26) ≥ 1.15 × the original's and its SEARCH (2016–20) ≥ the
  original's.
- With ~25 variants, a lone pass in one family is reported as "possible", not as an edge, unless it also passes when
  combined with every other family's original (it is one-at-a-time already).

**Command:** `uv run python -m scripts.friend_rules_867_20261202 | tee docs/jx_runs/friend_rules_867_20261202.txt`;
re-run once, identical.

## Result (2026-12-02; `docs/jx_runs/friend_rules_867_20261202.txt`): keep every original rule
- None of the 6 families passes; each VALIDATE pick fails the HOLDOUT or SEARCH test at one firm or both. Examples:
  - `entry_at=deep`: VALIDATE Lucid $10.8K / Topstep $9.2K, but HOLDOUT $9.7K / $7.6K vs the original $13.0K / $11.4K.
  - `confirm_within_bars=20`: HOLDOUT $8.8K / $3.3K.
  - `lookback 6`: HOLDOUT $7.8K / $6.6K.
- The typical pattern is a variant strong in one window and weak in the next: noise, not a better rule.
- Together with #866, the friend's original rules hold up, except the target, where 0.75R passed every check.
- Identical on re-run (2026-12-02).
