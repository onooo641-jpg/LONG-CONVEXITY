# PREREG #866 (2026-12-02): stop/target variants of the friend's strategy, judged on prop results (test only)

**Asked by Jx** ("better stop loss, TP and etc"). CLAUDE.md forbids changing the strategy's parameters for live use.
This is a **test**: the original (1R target, 1-point stop buffer) stays live unless a variant wins below **and** Jx
decides to switch.

Earlier tests (CANDIDATES #9, #19, #27, #28) judged target / stop buffer / scale-out / time stop on own-money profit
factor, never on prop results.

**Grid:**
- `target_r` ∈ {0.75, 1.0, 1.25, 1.5, 2.0} × `stop_buffer_points` ∈ {0.5, 1.0, 2.0}: 15 configs, original included;
- every other `LTFSweepConfig` field unchanged;
- NQ, $1,300 risk;
- one account at Lucid (scaling plan, DLL on open loss, 40% evaluation consistency) and at Topstep 50K Consistency.

**Rule:**
- **pick** the config with the best VALIDATE (2021–23) $/yr summed over both firms;
- **adopt only if**, at **both** firms, its HOLDOUT (2024–26) ≥ 1.15 × the original's HOLDOUT and its SEARCH
  (2016–20) ≥ the original's SEARCH.
- All 15 are reported.

**Command:** `uv run python -m scripts.friend_sltp_866_20261202 | tee docs/jx_runs/friend_sltp_866_20261202.txt`; re-run
once, identical.

## Addendum A (2026-12-02, written while the main grid was running, before any of its output was read)
Jx asked about "1 to 9" (reward-to-risk up to 1:9). Extension run with the same rule and benchmark:
- `target_r` ∈ {3, 4, 5, 7, 9} × `stop_buffer_points` ∈ {1.0} (the original buffer);
- picked and judged exactly as the main grid, against the original 1R / 1.0 at both firms.

`uv run python -m scripts.friend_sltp_866_20261202 --wide | tee docs/jx_runs/friend_sltp_866_wide_20261202.txt`

## Addendum A result (`docs/jx_runs/friend_sltp_866_wide_20261202.txt`): 1:3 to 1:9 all lose; keep 1:1
Per account, HOLDOUT $/yr:
- Lucid: 1R +$13,012; 3R +$550; 4R −$469; 5R −$1,318; 7R −$2,096; 9R −$1,473.
- Topstep: 1R +$11,369; 3R −$1,609 to 9R −$2,521.

Larger targets cut the win rate, so the accounts breach in losing runs before the large wins arrive.

## Main-grid result (`docs/jx_runs/friend_sltp_866_20261202.txt`): 0.75R target, 1.0-point buffer PASSES the rule
- **VALIDATE pick:** 0.75R / buffer 1.0.
- **Lucid:** HOLDOUT $15,796 vs $13,012 (+21%); SEARCH $3,659 vs $3,174.
- **Topstep:** HOLDOUT $14,192 vs $11,369 (+25%); SEARCH $2,379 vs $2,059.
- The whole 0.75R row beats 1.0R at every buffer. 1.25R and up fall away, consistent with CANDIDATES #9 (own-money PF
  falls as the target rises).

## Addendum B (written after the main-grid result; robustness only, no re-selection)
1. **Grid edge:** information rows at 0.5R and 0.6R (buffer 1.0). The pick stands only if the curve does not keep
   rising steeply below 0.75; if it does, that is reported as a warning.
2. **Coin flip and worst dip** (`M.single`, 200 runs, seed 1, full 2016–26) at 1.0R and 0.75R, both firms. The pick
   stands only if its real net exceeds its coin-flip median at both firms.
3. **Stacked selection:** the $1,300 size (#863) and the 0.75R target were both chosen on this history. Reported
   plainly; the forward log is the out-of-sample check.

`uv run python -m scripts.friend_sltp_866_robust | tee docs/jx_runs/friend_sltp_866_robust_20261202.txt`

## Addendum B result (`docs/jx_runs/friend_sltp_866_robust_20261202.txt`)
- **Plateau, not an edge spike.** HOLDOUT $/yr:
  - Lucid: 0.5R $16.2K, 0.6R $14.4K, 0.75R $15.8K, 1.0R $13.0K.
  - Topstep: $14.9K / $11.4K / $14.2K / $11.4K.
- **Coin flip (full 2016–26):**
  - 0.75R: Lucid real $97.2K vs flip $24.7K; Topstep $74.2K vs $8.8K.
  - 1.0R: $72.2K vs $35.9K; $57.7K vs $15.7K.
- **Dips:** 0.75R −$962 / −$2,092 vs −$1,604 / −$2,960.
- **Win rate:** 63.4% at 0.75R (breakeven ≈ 57%).

## Addendum C (before running): the target-fill assumption
`backtest/engine.py` warns that "smaller targets are better" may be measuring the fill assumption: targets fill on a
**touch** by default. Re-run 1.0R and 0.75R with `exit_fill_mode="through"` (the target fills only if price trades one
tick beyond it).
- **The 0.75R pick stands only if it still beats 1.0R at both firms in HOLDOUT with "through" fills.**

## Addendum C result (`docs/jx_runs/friend_sltp_866_through_20261202.txt`): 0.75R still wins with "through" fills
| Per account, HOLDOUT $/yr | 1.0R (original) | 0.75R |
|---|---|---|
| Lucid | $12,984 | **$15,156** (+17%) |
| Topstep | $11,247 | **$13,745** (+22%) |

- **Full 2016–26:**
  - 0.75R: Lucid $93.0K (flip $25.3K), Topstep $71.1K (flip $8.9K).
  - 1.0R: $72.4K (flip $35.8K), $57.0K (flip $15.5K).
- **Dips:** −$1,042 / −$2,239 vs −$1,604 / −$2,960.

**Verdict #866: 0.75R target (original 1-point stop buffer) passes every registered check.**
- **Caveats:** chosen on the same history as the $1,300 size (stacked selection), and a change to the friend's
  frozen rule, which CLAUDE.md reserves to Jx. Live switch only on Jx's word; the forward log then tests it.
