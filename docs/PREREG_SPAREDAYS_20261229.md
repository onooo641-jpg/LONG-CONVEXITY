# SPAREDAYS (29 Dec 2026): faster payouts and more money for the same fee, without a cost elsewhere

Jx: "Did you only improve profits? What about the other 2" (payout time and own cash), all $10K accounts.

## Part A: fill the minimum trading days at weekends and on skipped mornings
**Where it comes from.** One win often passes a phase on day 1 or 2; the rest of the 3 or 4 trading days is waiting. So far the simulator (and the setup page) fills them only on the next stock-market mornings.
**Official pages (29 Dec 2026):** FTMO: "A Trading Day is defined as any day (00:00:00 to 23:59:59 CE(S)T) during which at least one position is opened"; its example counts 18 and 24 January 2026, a Sunday and a Saturday; "We do not have any restrictions on executing trades on weekends". WSFunded: "you may hold and open trades over the weekend". Audacity: weekend trading allowed, 4 days per phase, crypto offered. AIFO: 3 days per phase, weekend holding allowed, crypto offered. CMC: "How many separate days you need to place at least one trade on", 3 per phase, crypto offered.
Not said outright that a weekend day counts at WSFunded, AIFO, Audacity and CMC ("risk": if it does not count, one more day is traded; nothing is lost).
**Rule.** In a challenge phase one smallest trade by hand (crypto such as BTCUSD at weekends, anything on other days), stop set, closed after a few minutes.
- W1: only once the profit target is reached: one on each following calendar day until the days are complete.
- W2: also before, on weekend days and on mornings the bot skips, while days are still missing.
- Both: WSFunded's 4 trading days on the funded account are filled the same way on skipped mornings.
**Known at the decision:** balance, number of days traded, calendar. Cost: inside the 0.05% ($5) the bot goes above the target.
**Accounts:** FTMO, WSFunded, AIFO, CMC, Audacity 2-Step ($10K, today's settings and later versions, `scripts/extras_20261229.py`). The others ask for profitable days, or none: nothing to fill.
**Test:** seeds 2401-2406 (1,200 histories a cell), both markets, slow and quick official times, 57% / full / bad edge.
**PASS (each account):** `cfdfair.worse()` empty and the average first-money day lower in all four 57% cells, at least 1 day on average over them; average profit not lower in any cell at any edge. W1 is taken unless W2 is at least half a day better on average.

## Part B: FTMO's account in pounds
**Official page data (29 Dec 2026):** the 2-Step price list has one fee per position (EUR 1,080 / 540 / 345 / 250 / **89**), always in euros; the smallest account is 10,000 in USD, EUR, **GBP** and CHF. FAQ: "Our accounts can be denominated in USD, EUR, GBP, CHF, CZK, CAD or AUD. The chosen account currency does not determine the currency in which we send you a reward." So GBP 10,000 costs what USD 10,000 costs.
Finotive asks the same number in each currency (GBP 110 for GBP 10,000), Audacity converts the fee only, FundingPips, CMC, AIFO: accounts in USD. Nothing to gain there.
**Rule:** buy GBP 10,000 instead of USD 10,000. All percentages unchanged. Rate 28 Dec 2026: 1.277 (tradingeconomics, ECB cross 1.278), EUR/USD 1.067 (EUR 89 = $95; $98 stays in the tables). Priced at 1.277 and, as a bad case, at **1.15** (10% lower).
**PASS:** at both rates `worse()` empty in all four cells and profit not lower at any edge. FTMO only, on top of part A if that passed.
Known at the decision: the price list. The rate at each payout is not known: shown as a risk.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.sparedays_20261229 check | a NAME | b` -> `docs/jx_runs/sparedays_*_20261229.txt`

## Amendment 1 (written after FTMO's part A, before looking at the other four accounts and before part B)
FTMO's first run (kept: `sparedays_a_1200_20261229.txt`): average -0.7 days, profit +3.4%, but the cells swing between -3 and +1 days. Reason: moving a phase by a day changes which trades follow, so the two sides are no longer the same histories. The average first-money day then has an error of about 3 days with 1,200 histories, larger than the gain itself (about 1 to 3 days), and `worse()` with limits of 1 day, 0.5 point and 1 to 3% flags noise.
**Changed, for all five accounts:** the days, own cash and first year are measured on 24,000 separate two-year histories per cell and side (`paths_y`-style draws, seeds 2431-2436, error about 0.7 day); profit on the registered full histories of both seeds sets 2401-2406 and 2441-2446, averaged over the four 57% cells.
**PASS (each account):** in all four cells the average and the middle first-money day not later, on average over the cells at least 1 day sooner; average own cash not higher by more than 1% in any cell and not higher on average; losing first years not up by more than 0.5 point; profit on average not lower. The rule itself is unchanged. Part B keeps its rule (the account is the same history with bigger dollars, so it stays paired).
**Details fixed before the run:** the 24,000 histories stop at the first payout (days and own cash up to then); losing first years and profit come from the full histories. Only W1 is judged: the check run showed W2 saves just 0.1 to 0.3 day more a phase and needs more hand work.
**Fault in the first start of amendment 1 (FTMO only):** a history without a payout counted as "infinite" days, so the average was not a number and the printed PASS is void. Now such a history counts as 730 days. Same seeds, same limits; all five accounts run anew.

## Part C (written before running): what sooner and cheaper would cost
TWOTRIES part D (closing the funded trade once the first payout is safe) failed because the money at every date was lower. It did get more accounts paid by every date. Jx now asks for time and own cash, so its price is measured directly, for all accounts at once: average day of the first money, own cash until then, first payout, profit a year in the long run.
**Rule, only until the first payout ever:** on the funded account the trade is closed when closed balance + open profit reaches the lock; then no trade; ask for the payout before trading on the first possible day. Lock = smallest request + 0.2% of the account ("small"), or 3% ("middle", at least the small one). Risk as today. After the first payout nothing changes.
**Accounts:** all except FXIFY (its 7 profitable days: already shown to break the rule). Baseline = today's table. FTMO also with the pound account.
**Measured** as in amendment 1: 24,000 two-year histories up to the first payout (seeds 2451-2474), profit and first year on full histories (seeds 2481-2488), both markets, slow and quick, 57% edge.
**PASS:** in all four cells average day and own cash lower, profit and typical first year not lower. Otherwise **a choice for Jx** if on average the first money comes at least 5 days sooner and own cash falls at least 5% while profit falls at most 2%; else FAIL. For FTMO the pound account with the lock is also compared with today's dollar account.

## Amendment 2 (after part C at FTMO, before the confirmation): what is adopted at FTMO, once more on fresh histories
Adopted candidate: GBP 10,000 account + lock 3% until the first payout, exactly as the bot does it with an existing function (challenge mode on the funded account: `InpPassPct` 2.95, closes at +3.0%, no trade from +2.95% on; messy mornings no trade; no change of the bot).
Confirmation on seeds 2501-2506 against today's dollar account, at 1.277 and at 1.15, 57% / full / bad edge: `worse()` empty in all four 57% cells, first-money day not later on average in any of them, profit not lower at any edge. Then the table rows (seeds of the other rows), the transfer costs, the same $158, and the 3% daily limit counted separately.

## Amendment 3 (fault in part C at accounts with day conditions on the funded account)
WSFunded (4 trading days), Blueberry Prime and BrightFunded (3 profitable days): my program let the bot stop at the lock although those days were still missing, so it waited forever (first payout "never"). Those results are void. Now: the bot only stops at the lock when nothing but the date is missing; with days missing it trades on as today. At WSFunded the missing trading days are filled by hand (part A, W1, funded account only). Same seeds, same limits. These accounts run anew; the others have no such condition and stay as they are.

## Amendment 4 (after part C at CMC, before its confirmation)
Part C passed at CMC with the small lock: 0.825% (= smallest request, 0.625% profit = $50 payout, + 0.2%), only until the first payout ever, on the Direct account. Confirmation on fresh seeds 2511-2516: `worse()` empty in all four 57% cells, first-money day earlier on average in each, profit not lower at 57% / full / bad edge; the bot's own limits (no new trade from the lock minus 0.05%). Then table row, transfer costs, the same $158, the bot's replay. The 3% lock at CMC failed and gets no confirmation.

## Amendment 5 (after CMC's confirmation, FAIL, and the own-cash table over whole histories; before the run)
CMC: FAIL (own cash over the whole history up to 1.1% / 4.8% higher in two cells). Its bot change is taken back, kept as `docs/cmc_lock_first_payout_20261229.patch`.
"Own cash until the first payout" hides what is paid afterwards, so own cash is judged on whole histories (`sparedays cash`). There the 3% lock is not worse in any of the four cells at **Blueberry Prime** only; part C called it a choice because of profit -0.2% (noise is about 1%).
**Confirmation, Blueberry Prime + 3% lock, one time only:** 16 fresh seeds 2521-2536 (3,200 histories a cell and side). PASS = `worse()` empty in all four 57% cells, first-money day earlier on average in each, profit averaged over the four cells not lower, and not more than 1% lower at full or bad edge. This profit condition is the one of amendment 1. No other account gets this second look.
