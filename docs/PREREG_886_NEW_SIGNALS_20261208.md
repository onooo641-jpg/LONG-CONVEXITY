# PREREG #886 (2026-12-08): new signal families for Jx (not derived from the friend's sweep)

**Why.** Across 3,000 settings, the sweep family tops out near W (#868/#872/#873). A large gain needs a new signal. Jx
asked for one. Two classic, fully specified families not yet in the repo, coded in `strategies/gap_overnight.py`
(docstring = exact rules):
- **GAP:** fade the RTH opening gap.
  - Threshold: % of the prior close.
  - Limit at the 09:30 bar's close, live 09:31–10:00.
  - Target: fill × gap. Stop: stop_k × gap. Flat 15:55 ET.
- **ONB:** overnight-range (18:00–09:29 ET) breakout after the open.
  - The first close beyond the range between 09:30 and 12:00 signals; the limit sits at the broken edge (retest).
  - Stop at the midpoint or the far edge. Target r × risk. Flat 15:55. Range filter 0.3–2.5% of price.

## Grid (fixed now; 36 candidates)
- **GAP** × {NQ, ES}:
  - min_gap_pct {0.25, 0.5, 0.75};
  - fill {0.5, 1.0};
  - stop_k {0.5, 1.0}.
- **ONB** × {NQ, ES}:
  - target_r {1.0, 1.25, 1.5};
  - stop_at {mid, edge}.

**Fills:** through entries and exits, `certain_only` (#875 FILLS), micro sizing as `SP.cfg_for`. Risk $1,300 (scaled
from $900).

## Account model
- One LucidFlex 50K, exactly as #883.
- Lucid #850 commission, DLL $1,200, move-to-live.
- CrossTrade $49/mo, FX 1.5%.
- Topstep 50K single-account figures are printed for information.

## Selection (SEARCH 2016–20 only)
1. Rank candidates by SEARCH $/yr on one Lucid account.
2. The best candidate of each family with SEARCH > 0 goes forward. VALIDATE and HOLDOUT are never used to choose.
3. **Kill-only:** a forwarded candidate with VALIDATE < 0 or HOLDOUT < 0 is dropped.

## Plan test (does it add money?)
- For each surviving candidate, replace each of the 5 #829 Lucid streams in turn, with the anti-hedge as #879.
- The replacement with the best SEARCH plan value is chosen.

**PASS** if that plan, against #879 S50 ($4,476 / $13,104 / $19,123 / $16,370), has:
1. SEARCH and VALIDATE ≥ S50;
2. HOLDOUT ≥ S50;
3. cash ≤ $10,000.

A pass is a forward-logged variant, not a live change.

## When each input is known
- The gap needs the prior close (known the day before) and the 09:30 bar's open and close (known at 09:31).
- The overnight range is known at 09:29. The break is known at the signal bar's close.
- Selection uses SEARCH only.

`uv run python -m scripts.new_signals_886_20261208 | tee docs/jx_runs/new_signals_886_20261208.txt`. Re-run once, identical.
