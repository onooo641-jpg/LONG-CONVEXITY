# PREREG #833 (2026-12-01): two more time windows for the Lucid streams

**Why.**
- #832 showed that streams separated in time beat high-scoring ones that trade at the same time.
- #829's P5 has two weak streams (ES LONDON about $0.8K/yr, NQ ASIA about $2K/yr per account in 2021–26) and two pairs of
  simultaneous streams (NQ and ES in LONDON, and in NY).
- Two windows overlap no existing session:
  - **GLOBEX:** opening range from 18:00 New York (the day's reopen), entries until 19:00, flat 19:55 (before ASIA at 20:00).
  - **PREMKT:** range from 08:30 (US data time), entries until 09:10, flat 09:25 (after LONDON's 08:30 flat, before NY's
    09:30 open).
- The times are fixed now, from the session calendar, not from any result.

**Streams.** `strategies/session_orb.py` with the two windows added. NQ and ES; 1.25R; range limits as #829 (NQ 20–150,
ES 8–60).
- GLOBEX L ∈ {15, 30}; PREMKT L = 15 (the window is short).

**Product.** LucidFlex 50K DLL ON, 40% rule.

**Selection (SEARCH 2016–20 only).**
1. Candidates: P5's five streams plus the best L of each new (market, window) with SEARCH real > 0 and coin-flip median > 0.
2. Pick 5 by SEARCH real, with **at most one stream per time window**, so no two accounts are ever in a position at once.
3. If two candidates share a window, the higher SEARCH real wins.

**PASS (#833), against P5 (2021–26 $14,951/yr; holdout $14,875/yr)** — all of:
1. net/yr ≥ $16,951;
2. HOLDOUT > $14,875;
3. cash ≤ $10,000;
4. VALIDATE coin-flip median > 0 for each new stream;
5. replay gate for each new stream (60 days, ≥ 98%).

If #833 fails, P5 stays.

```
uv run python -m scripts.new_windows_833_20261201 | tee docs/jx_runs/new_windows_833_20261201.txt
```

## Result (2026-12-01; re-run identical; `docs/jx_runs/new_windows_833_20261201.txt`): FAIL; P5 stays
- **The new windows are quiet.** GLOBEX and PREMKT ranges rarely reach the 20-point (NQ) or 8-point (ES) minimum, so they trade
  only 28–73 times a year, and SEARCH real is negative for every one of them.
- **With one stream per window,** only 3 accounts are filled: $6,946/yr against P5's $14,951.
- **Conclusion:** for Jx's own strategies at Lucid, #829's P5 (5 streams in 3 sessions) is the best found. Its simultaneous
  NQ/ES pairs cost less than the quiet windows give.
