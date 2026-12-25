# CFDZERO (25 Dec 2026): is the FundingPips profit a bug?

Jx: "How do I know it isn't a miscalculation bug or failure on figure or hallucinations making it look like its profitable".

**A second program written from zero** (`scripts/zero_20261225.py`): imports only numpy, pandas and the standard library, reads only the raw NQ one-minute files, and shares no code with the engine that made the figures. It walks day by day and decides each trade from bars that had already closed.
- **Trade:** 09:30 open against the 09:34 bar's close gives the side; entry at the 09:35 open; stop 0.125 x the median 09:30-15:55 range of the previous 20 days; target 8 stops; out at 15:55; stop first if one bar holds both.
- **Costs:** 0.0075% of price + 1 point (at today's price level), stop fills 6.6% beyond the stop (average seen on ticks).
- **Account:** FundingPips 1-Step Flex $10K, 2% daily limit, $77, 12% target, 12% loss limit, open losses count, 80% every 14 days from 1% profit, $15 payout fee under $500, winners closed 09:55-10:05 count zero on funded accounts, always buy again after a fail. Challenge 1.5% risk (20x cap), funded 0.9% (5x cap); also the new file (0.8%, 15x after payout 1). Lots in 0.01 of a 20-contract. FX 0.985.

**Checks, fixed now**
1. **Same trades?** Against the engine's own list: same side on at least 99% of shared days; average result per trade within 0.03 of a stop distance in 2016-23.
2. **Same account profit?** Full edge, 200 shuffled histories of the same length, no pause: within 15% of the engine's $2,254 / $2,311 (2016-23 / 2024-26).
3. **Does the program make money out of nothing?** 40 runs with coin-flip sides (same stops, targets, costs). Coin flips must average a loss per trade, and the real rule must beat at least 95% of them on account profit in both markets. Report what coin flips earn at account level honestly, even if it is above zero.
4. **Does it use the future?** Yesterday's side used for today must lose the edge.
5. **Real calendar order**, no shuffling: buy on the first trading day of every month, follow one year; share of starts in profit.

Any failed check is reported to Jx as such and the figures are put on hold.

## First run and correction (25 Dec, written before the second run)
First run (side from 09:30 to 09:35, entry 09:35): $2,092 / $2,138 a year, inside 15%; **check 1 FAILED**: same side on only 89% of days. Traced: `InpEntryHHMM=935` means the bot's signal is the **close of the 09:35 bar**, so bot, engine and paper log all decide and enter at **09:36**. This specification was one minute early; the engine was not wrong. (Old code for bar tests, `cfdluck2.trade`, given the same early minute and the same data, matches the new code on 100% of 2,697 days.)
Second run: the same program and the same checks with the signal at the 09:35 bar's close and entry at the 09:36 open. The first run stays in the record as "one minute earlier".

## Second run (repeated identically) and what it uncovered
Signal at the 09:35 bar's close, entry 09:36: same side as the engine on 100.0% of 2,804 shared days (99.4% against US100 ticks), $10K account $2,188 / $2,245 a year against $2,254 / $2,311 (-3%). Coin flips lose per trade and the bot beats 100% / 98% of them on account profit, but coin flips still average $1,395 / $968 a year. Yesterday's side: per trade +0.038 / -0.023 (bot +0.079 / +0.150); in 2016-23 its account profit is close to the bot's.
**Error found in our own later work:** `cfdluck2.trade` / `cfdphase.build` used the early minute. The engine, the bot and all account figures at the full edge are unaffected. The surviving share measured with it is affected: corrected 57%, was 66%.
**Rule for the correction (before re-running the account tables):** same scripts, same seeds, same rules; only the share changes to the corrected headline of `cfdsurvive`. All pages move to the new figures whatever they show. CFDTIER must pass its own Addendum C bar again at the new share, or it is withdrawn.

## Verdict
Checks 1, 2, 3 and 5 pass. Check 4 (yesterday's side must lose the edge) is clear in 2024-26, not in 2016-23. No calculation bug in the engine. Corrected share 57% (`cfdsurvive`), all dependent tables re-run and replaced (`*_before_fix.txt` keep the old output). CFDTIER passes again at 57%. Weaker evidence after the fix: NQ 2010-15 +0.034 (was +0.187), all unused sets +0.032, t 0.9 (was +0.075, t 2.1), best of 210 empty settings matches the bot in 4.0% (was 1.6%), one minute late keeps 44% / 58% (was reported as "barely matters").
