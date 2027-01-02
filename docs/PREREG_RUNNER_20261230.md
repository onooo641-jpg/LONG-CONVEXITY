# RUNNER (30 Dec 2026): what happens to a trade that is already winning, all eleven $10K accounts

**Question (Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too").**
All size rules, filters, other entries, stops, second trades, programmes, extras and payout cycles are closed (list in `docs/PREREG_TWOTRIES_20261229.md`, `docs/PREREG_EXTRAS_20261229.md`, `docs/PREREG_CFDADAPT_20261230.md`). TWOTRIES' exact limit says that sizes and targets of 2 to 8 stops can add at most 1.5% (challenge) to 8% at plan C. So only something **outside** that set can add more. Of 2,990 trades 80% are stopped, 8% reach the target, 11% are still open at 15:55; the last two groups make all the money. Checked by grep: never tested are
- **A. a closing minute later than 15:55** (11:00, 12:00, 13:30 and 15:55 were compared in CFDDEEP2; overnight in CFDEVE / CFDHOLD);
- **B. a target beyond 8 stops in the challenge only.** Plan C: 8 stops x 1.4% = 11.2% but the pass needs 12%: the target ends the trade just short of the pass. 12 stops or no target were only judged per trade (CFDCLEAN2 C2: no better on average), never by passing;
- **C. moving the stop into profit on the funded account only until the first payout ever.** Break-even and trailing stops were tested for every trade (CFDMORE-A: fail); closing the trade at a level four times (BANK, CFDLOCK, TWOTRIES D, SPAREDAYS C: sooner, but less money because the big winners are cut). The stop keeps the winner running;
- **D. the same in the challenge** (protect progress towards the pass);
- **E. messy mornings in the challenge when only a little is missing** to the pass (accounts that skip or shrink messy mornings).

## Part A, one arm: close at 16:00:00 (after the 15:59 bar)
Reason to expect something: hedging and closing-auction flows push in the direction of the day until 16:00 (Gao, Han, Li, Zhou 2018; Baltussen, Da, Lammers, Martens 2021). Costs nothing: the spread is paid anyway. The bot can do it by a setting (`InpFlatHHMM` 1559).
- Data: NQ 1-minute futures, June 2010 to Nov 2026, the bot's rule (signal 09:35 close against 09:30 open, entry 09:36 open, stop 0.125 x median range of 20 days, target 8 stops, flat at the close of the 15:55 bar). Days that end early are left out.
- Measured: trades still open after the 15:55 bar: result at 16:00 minus result now, in stops, stop and target stay active.
- **Goes on if** the extra is above 0 in each of 2010-15, 2016-23, 2024-26 and the pooled t is at least 1.65 (one arm, one look at all periods).
- For information only, never adoptable from this run: 15:57, 16:04, 16:09, 16:14, 16:29, 16:44.
- Then all eleven accounts (rule below) with the trade table changed only at the trades open at 15:55.
- Known at the decision: the clock.

## Model for B to E
The simulators behind the tables (`scripts/twotries_20261229.py` for plan C, `scripts/sparedays_20261229.py` for the others, COSTLIM=1), 57% edge and 1 point worse. For every trade its 1-minute path (futures bars, scaled so that its best price equals the trade table's, winners' haircut included).
- **B:** challenge target 10, 12 stops or none instead of 8; the trade still closes at the pass level. The original stop stays. Everything else as now.
- **C:** funded account, until the first payout has been requested: when closed balance + open profit (after costs) reaches T, the stop moves to the price that leaves the balance at B. T = 2, 3, 4% of the account; B = the smallest payout + 0.2% (at least 1.2%), or 2%; T above B by at least 0.8 points. After a trade that leaves B or more: pause as now, or no trade until the payout. 10 arms.
  In the minute of the trigger the new stop counts as hit if the minute closes at or below it; afterwards if a minute's worst price reaches it (at the open if it opens beyond). Fill 1 point worse. A profitable stop inside 09:40-09:50, 09:55-10:05 (and on Fed days 13:55-14:05, 14:25-15:35) counts as 0 at firms that deduct news profits.
- **D:** in every challenge phase: at 1/2, 2/3 or 5/6 of the target the stop moves to 1/6, 1/3 or 1/2 of the target. 3 arms.
- **E:** a messy morning is traded at the normal size when at most 1.5, 3 or 4.5% of the account are missing to the pass. 3 arms; only accounts with a smaller or no size on messy mornings.
- Known at each decision: closed balance, live open profit, the clock, the opening move. No rule uses a later price.
- **Checks before any result:** every switch off = today's figures (0 differences); a switch on must change histories; one trade of each kind followed by hand; stop moved to a level that is never reached = no change; with the stop moved at once to -1 stop (where it already is) = no change.

## Pass rule (each part and account on its own; same histories for both sides)
Two tries (budget two fees, FXIFY two times $5 + $79): average money after 60, 90, 120, 180, 270, 365 days and the share of histories paid by those days. Long run: profit a year with every failed account bought again.
- **Stage 1** (2016-23, slow times, 57%, seeds 2601-2604: 4,000 one-year histories and 800 long ones): money at no date lower by more than $10, share paid at no date lower by more than 1 point, long run at least -0.5%; and year 1 at least +3%, or the typical day at least 5 sooner, or at least 3 points more paid within a year. The arm with the highest year 1 goes on, one per part and account.
- **Stage 2** (fresh seeds 2611-2616; 2016-23 and 2024-26, slow and quick): the same limits in all four cells, year 1 not lower in any, and on average year 1 at least +4%, or 5 days sooner, or 4 points more paid. Full edge and bad stops (slow): year 1 at least -1%.
- **Part A:** `cfdfair.worse()` empty and profit not lower in all four cells, average profit at least +1%; plan C also money and share paid as above.
- **Together:** if two or more parts pass at an account, they are run together on seeds 2621-2626 against today and must meet stage 2 again.
- The first payout may get smaller in C; it is always shown. A pass is repeated identically, then bot code or settings file, MT5 replay, and only then use.
- A failure is closed. No other levels.

Commands: `uv run python -W ignore -m scripts.runner_20261230 minute`; `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.runner_20261230 check | s1 | s2 | both` -> `docs/jx_runs/runner_*_20261230.txt`

## Result, part A and stage 1 (30 Dec 2026)
- **A: FAIL.** 398 of 3,511 trades are open at 15:55; holding them to 16:00 gives +0.013 stops each (t 0.5), and -0.061 in 2024-26. No minute up to 16:45 is better by more than noise. Closed (`docs/jx_runs/runner_minute_20261230.txt`).
- **Engine checks:** all switches off = today's figures at all eleven accounts, 0 of 50 histories differ; levels never reached and a stop below the present one: 0 differ. Two mistakes in the new hook found by them and fixed before stage 1 (pass level at firms with profitable days; FXIFY's buffer in the challenge) (`runner_check_20261230.txt`).
- **Stage 1 (`runner_s1_20261230.txt`), go on:** B at Blueberry Prime (no target), Blueberry Flex (none), WSFunded (none), BrightFunded (12), FTMO (none), FundingPips (12); C at Blueberry Prime (4% to 2%, then wait); D at BrightFunded (2/3 to 1/3). Out: everything else, C and E at all other accounts, B at Finotive, FXIFY, AIFO, CMC, Audacity (their target lies below 8 stops: nothing to gain).

## Amendment 1 (30 Dec, after stage 1, before stage 2; only takes passes away)
The gain of B should come from the firm's pass line, not from days that happened to run on after 8 stops (about 240 of 2,990 trades reach them). So B is also run with the path after the 8-stop minute **mirrored** around the 8-stop level (every further gain becomes the same loss). Real and mirrored together have no drift. B passes only if the average of both gives a year 1 not below today's in each period (slow times, 57%, stage 2 seeds).

## Result, stage 2 (30 Dec 2026, `docs/jx_runs/runner_s2_20261230.txt`)
- **B at Blueberry Flex (no 8-stop target in the challenge, the trade closes at the pass price or 15:55): PASS.** Average of the four cells: year 1 +12.3%, first money 11.5 days sooner, 1.7 points more paid within a year, long run +10.1%. Now -> new, slow times: typical day 120 -> 113 / 121 -> 105, year 1 $357 -> $418 / $798 -> $873, long run $1,263 -> $1,398 / $1,992 -> $2,202, own cash $605 -> $589 / $426 -> $436, first payout $271 -> $285 / $242 -> $232. Full edge +8.6 / +4.7%, bad stops +23.0 / +15.3%, mirrored path +8.5 / +6.0%.
- **B elsewhere: FAIL.** FundingPips plan C (12 stops): year 1 +-0%, 2016-23 better, but 2024-26 paid within a year 88.4 -> 84.0% and year 1 $3,906 -> $3,705. Blueberry Prime -2.0%, WSFunded +1.8%, BrightFunded +2.0%, FTMO +0.1%: each worse in 2024-26.
- **C (Blueberry Prime) FAIL:** nothing worse, but only +2.5%. **D (BrightFunded) FAIL:** -0.6%, long run -3.4%.
- After the 8-stop minute the 233 trades ended at 8.2 stops on average (8.4 in 2015-23, 7.6 in 2024-26, mirrored 7.8, closed at the target 8.0): days do not run on in any useful way.
- A failure is closed; no other levels.

## Repeat and Amendment 2 (30 Dec, before use; can only take the pass away)
- The stage 2 block of Blueberry Flex was repeated: identical to the last digit.
- In stage 1 and 2 the later account after a payout (Blueberry Prime, EXTRAS) also ran without a target. B failed at Prime on its own, so as adopted **only the Flex challenge changes**; Prime keeps its files. This narrower version (`s2first`) must meet the same stage 2 limits on the fresh seeds 2671-2676, otherwise nothing is adopted.
- Settings file: `InpK` 50 in the Blueberry Flex $10K challenge file. Must equal "no target" in the simulator (0 differences, `tests/test_runner_files.py`).

## Result of Amendment 2 (30 Dec 2026, `docs/jx_runs/runner_s2first_20261230.txt`, `runner_file_20261230.txt`, `runner_table_20261230.txt`)
- **PASS, adopted.** Average of the four cells on fresh seeds: year 1 +13.9%, first money 14 days sooner, 0.7 points more paid within a year, long run +9.7%. Own cash on average $617 -> $592 (2016-23) and $419 -> $422 (2024-26). Full edge +14.1 / +5.0%, bad stops +31.8 / +25.4%, mirrored path +13.1 / +5.2%.
- Settings file: 0 of 120 histories differ between `InpK` 50 and "no target"; `InpK` 8 against "no target" differs in 119 (so the check can fail).
- New row on Jx's pages (seeds 311-314): $1,484 / $2,077 a year (was 1,327 / 1,980), first money day 164 / 149 (186 / 168), first payout $297 / $234. Typical own cash $465 / $394 (474 / 333): on that draw 2024-26 is $61 higher, on the test's own draws the average is level.
- With one try only ($158): paid 27.6 / 39.6%, first year $258 / $604 (before 26 / 44%, $238 / $672): with a single try 2024-26 is a little worse.
- Own cash on 1,200 histories per period (seeds 2681-2686, `runner_flexcash_20261230.txt`, description only): average $603 -> $576 (-27 +- 8) and $433 -> $433 (-0.5 +- 7), middle $465 -> $465 and $312 -> $310, 1 in 20 $1,492 -> $1,418 and $1,081 -> $1,085. The $61 above is chance.
- Repeats: `s2first` and `table` identical.

## Correction (2 Jan 2027): part C was faulty, its FAIL is replaced by GUARD
Part C (stop into profit until the first payout, all eleven accounts) had three faults: (1) the exit at the moved stop was filled one index point worse whatever the price level, which in 2016-19 was 0.1 to 0.27% of the account, so "+1.2%" became less than the smallest payout of 1%; (2) "then wait" was compared with the floor itself, so the bot never waited; (3) every moved-stop exit at 09:39 to 09:50 and 09:54 to 10:05 counted as news profit and was set to zero on every day, not only on news days. Found because the chance of a payout did not rise although it had to. Repaired and tested again for plan C in `PREREG_GUARD_20270102.md`: the chance does rise (+1.2 to +3.6 points), but the first year earns 0.6 to 2.7% less, so it still fails. Parts A, B (the one adopted at Blueberry Flex), D and E do not use this code. The ten other accounts were repeated in `PREREG_GUARDTEN_20270102.md`: FAIL at all ten. The part C figures of 30 December should not be quoted.
