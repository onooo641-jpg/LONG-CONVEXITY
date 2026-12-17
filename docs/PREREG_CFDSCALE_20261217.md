# PREREG CFDSCALE (2026-12-17): the CFD book with a stop scaled to recent volatility

**Why.** CFDVERIFY V3a killed the frozen book on NQ 2013-15 (-$2,144/yr). The per-year context table
(`docs/jx_runs/cfdverify_years_20261217.txt`) shows the book loses whenever the fixed 20-point stop is a large share of the
day's range (2013-17: 42-75%) and wins when it is small (2018-26: 6-28%). The coin flip (V2) shows most of the profit is the
bracket shape plus the firms' payout rules, not the direction signal. Question: if the stop is set from recent volatility
instead of fixed points, does the book hold up on data never used?

**Rule (decision times).** Same programs, books, entry times, target multiple k, 15:55 flat, risk % and firm rules as
CFDVERIFY. Only the stop changes: S_t = f x m x M_t, where M_t = median 09:30-15:55 high-low range (points) of the 20
previous trading days (known at the previous close; days with fewer than 20 previous days are skipped), m = frozen stop / 20
(1 for the 20-point programs, 1.5 for Goat's 30). Target = k x S_t. Size $/pt = risk x 100K / S_t, capped at leverage x
100K / price. Entry, stop and target are fixed at the entry bar's close; exits as in CFDVERIFY (stop first on a tie).
**Cost:** 0.0075% of the entry price round trip (= 1.5 points at NQ 20,000), for every market. Robustness: 2x cost.

**Choice (in-sample, NQ only).** f from {0.05, 0.075, 0.10, 0.125, 0.15}: the one with the highest mean of the $15K book's
$/yr in 2016-20 and 2021-23, both >= 0. One f for the whole book. Nothing else is tuned.

**Judge.**
1. NQ 2024-26 $15K book >= $50,000/yr, and > 0 at 2x cost.
2. Never-used data, same f: NQ 2013-01-01 .. 2016-01-01; ES and YM 2010-06-07 .. 2016-01-01; RTY 2017-07-10 .. 2026-10-29
   (RTY was never used in any CFD work; ES/YM were used from 2016 in CFDDEEP4 Part S, so only their 2010-15 counts).
   **KILL** if the $15K book is < 0 on NQ 2013-15, or < 0 on two or more of ES 10-15, YM 10-15, RTY 17-26.
3. **PASS** needs 1 and the $15K book >= 0 on all four never-used sets. Otherwise FAIL.
4. Reported, not gating: the $20K book; coin flip (200 runs, seed 1, one coin per day) on NQ per window; US100 CFD prices
   2016-26 and 2012-15 through the CFDVERIFY Actions run (modes `scale`, `scale_oos`).

Executable: `scripts/cfdscale_20261217.py` on the CFDVERIFY replay engine (day by day, trade by trade). Failures recorded
once; a pass is re-run once and must match.
