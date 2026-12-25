# CFDCLEAN2: what else does a clean or messy opening allow? (25 Dec 2026)

**Question (Jx):** more profit and a shorter payout time on one $10K account, no extra own cash. The baseline is the plan adopted today (CFDAGREE version A: funded trades only on mornings with cleanness at least 0.5; 1.4 / 1.1 / 1.4%; challenge 1.7% every morning). New here: earlier tests of size, stops, second trades and other times never knew whether the morning was clean.

Clean = |09:30 open to the 09:35 bar's close| / (high - low of 09:30-09:36), known at 09:36. S = 0.125 x median 20-day range. Bars: NQ/ES 1-minute. All raw results in stops, after 1 point worse at a 44-point stop (1/44 stop; ES the same share).

## Stage 1a, raw screens
Period 2016-23. **Pass: average at least +0.25, t at least 2.0, both halves (2016-19, 2020-23) positive, and positive on NQ (ES for M5) 2010-15.** 2024-26 is not printed.
Messy mornings (the funded account has no trade then; also in challenges instead of the messy opening trade). Same stop S, target 8 S, flat 15:55 unless stated. One trade. Entries inside 09:40-09:50 and 09:55-10:05 are allowed (opening is not restricted by the profit rule).
- **M1** first 1-minute close outside the 09:30-10:06 range, 10:06 to 12:00; enter next open in that direction.
- **M2** first 1-minute close outside the 09:30-09:36 range, 09:37 to 10:30.
- **M3** at 15:00 in the direction of the move since 09:30, flat 15:55.
- **M4** at 12:00 in the direction of the move since 09:30 if that move is at least 0.5 clean over its range.
- **M5** the normal opening trade on ES when ES itself is clean (at least 0.5) and NQ is messy.
Clean mornings:
- **C1** after a stop-out: first 1-minute close back beyond the original entry before 12:00; enter again, same direction, same stop and target.
- **C2** other stops and targets for the one opening trade: stop 0.08, 0.10, 0.125, 0.15, 0.20 x median range; target 5, 8, 12 x stop or none. A cell is only interesting if its average in units of its own stop is at least 15% above 0.125/8 on 2016-23 and also above it in both halves and on 2010-15, and its neighbours are not worse than 0.125/8.
9 ideas (C2 counts as several). At these bars less than one false pass is expected.

## Stage 1b, account (2016-23, seeds 801-802): size by cleanness
- Challenge: messy mornings at 0.5 or 0.75 of the size.
- Funded: cleanness at least c2 (0.7, 0.8) trades bigger (x1.2, x1.4 of its file), 0.5 to c2 smaller (x0.6, x0.8, x1), never above 1.65% (2.4% on the 3% version).
Checks against the baseline: profit at least +5%, typical days not higher, typical and bad-case own cash not higher, first year not lower, red at most +1 point.

## Stage 2 (at most two versions)
Seeds 811-822, both markets, 57% / full / bad stops, slow and quick, checks as in CFDAGREE stage 2 (profit +5% in both markets at slow, not lower at quick; full edge and bad stops not below -1%; days and own cash not higher). A passing raw screen is first turned into account trades with the same 57% haircut. The new part's own raw result must be positive in 2024-26. Then a placebo, bot code and MT5 replay before use.

Known when: cleanness at 09:36; every breakout on a closed bar, entry at the next open; stop-out known when it happens; no choice uses the rest of the day.
