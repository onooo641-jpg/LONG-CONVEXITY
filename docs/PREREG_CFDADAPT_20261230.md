# CFDADAPT (30 Dec 2026): an entry time that adapts

**Question (Jx):** "there must be something better, it doesn't make sense that something that does one thing and doesn't adapt is the best setting." The bot's stop, target and size adapt every day (0.125 x median 20-day range); its entry time (09:36 New York) never does.
Tested before and not repeated: waiting until the move is clean (CFDAGREE W), range breakouts and noon entries (CFDCLEAN2 M1-M5), faster-adapting stop, day-picking model (4_WHAT_FAILED line 112), other fixed minutes (CFDLUCK2), trailing-year choice of a whole setting (CFDWF). **New: the entry time itself reacts to the day or to recent results, or the entry is spread out.**

**Data:** NQ 1-minute futures bars, sessions with a 09:30 bar. **Common to all:** side = price against the 09:30 open at the decision, stop S = 0.125 x M (median range of the 20 previous sessions), target 8 S, out at the end of the 15:54 bar, stop before target inside a bar, cost 1 point + 0.0075% of the price per full trade. One unit of risk a day at most.
**Two books:** every morning; and clean only (|move| at least half of the range since 09:30, both at the decision). The plan uses clean only.

**Versions (19).** Every input is a bar that has closed before the entry minute's open.
- **A 250/500/1000, recent results:** on the first session of each month take the minute with the highest total after costs over the last 250/500/1000 sessions, out of 09:33, 09:35, 09:36, 09:40, 09:45, 09:50, 10:00, 10:30. Known: the closed sessions before that month.
- **E .10/.15/.20, sooner when it is obvious:** from 09:32 on, enter at the first minute where the move is at least half clean and at least x M; otherwise 09:36 as now.
- **D .15/.25/.35, wait for distance:** the first minute from 09:32 to 10:30 where the move is at least x M; no trade if it never is.
- **L .10/.15/.20, later when it is quiet:** 09:36 if the move is at least x M, else the first of 09:40, 09:45, 09:50, 10:00, 10:30 where it is; no trade if never.
- **S, spread the entry (same total risk):** S1 half at 09:36 and half at 09:50; S2 a third each at 09:35, 09:36, 09:37; S3 a quarter each at 09:36, 09:40, 09:45, 09:50. Each part decides its own side; if a later part would be opposite to an open or earlier part it is skipped (the firms' hedging rule).
- **P, a better price:** limit order .25 S or .5 S better than the 09:36 open, valid to 09:50 (filled only if the price goes 1 point through it; stop and target from the fill). P1/P2: unfilled = enter at the 09:50 open in the same direction. P3/P4: unfilled = no trade.

**Stage 1 (2016-23), kill only.** Against 09:36 in the same book: total after costs at least +10%, day-by-day difference t at least 2.0, better in both 2016-19 and 2020-23, and better on 2010-15 (thin data). 38 cells, so about one lucky t is expected; that is what the halves and 2010-15 are for.
**Stage 2 (at most the two best):** 2024-26 not below 09:36, and still better than 09:36 when everything is one minute later (both). Honest note: 2024-26 of the fixed minutes was seen today (entrytimes_20261230), the versions' was not. 2024-26 totals are printed only for versions that pass stage 1.
**Stage 3:** the plan's account simulator ($10K FundingPips, 57% edge): profit +5%, days and own cash not worse, slow and quick; then bot code and an MT5 replay. No PASS before that.
**If nothing passes stage 1:** closed, the bot keeps 09:36. No second round with other numbers.

## Result (30 Dec 2026): FAIL at stage 1, closed
0 of 38 cells pass (`docs/jx_runs/cfdadapt_20261230.txt`, repeated identically). 2024-26 was not looked at for any version.
- **Clean only (the plan's book):** now +261.9 stops in 2016-23. Best: A1000 +337.3 (t +1.1, worse in 2020-23), A500 +303.7 (t +0.6). E, D, L and spreading over later minutes are at or below today. A better price by limit order loses 219 to 368 stops (t -3.0 to -4.1): the big winners never come back to the limit.
- **Every morning:** now +112.4. Best L.20 +227.1 and D.35 +224.8 (t +1.2 and +1.0), both still below the clean-only book the plan already uses.
- **Reassuring:** a third each at 09:35, 09:36 and 09:37 on clean mornings gives +263.4 against +261.9, so there the result does not hang on the exact minute.
Check note: "L with no distance" differs from the base only on days without any move at 09:36, where L may still enter later.
