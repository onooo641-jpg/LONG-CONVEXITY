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
