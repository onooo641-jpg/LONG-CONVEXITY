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
