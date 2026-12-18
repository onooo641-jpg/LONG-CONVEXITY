# PREREG CFDFILLS 2026-12-18: real-tick fills and the EA's clock for the CFD shortlist

Written before any tick file is read. Closes CFD gap items 4 (fills/slippage) and, as far as possible without a firm
login, 3 and 6 (EA run, time zones). Item 5 (each firm's own price feed) needs a login at the firm and is not covered.

## Part 1: tick replay (item 4)

**Question.** The CFDIMPROVE figures use 1-minute bars: entry at the bar close, stop and target filled exactly at their
price, cost 0.015% of price per round trip. How much of each account's $/yr survives when the same trades are filled
the way the MT5 EA fills them, on real ticks?

**Data.** Dukascopy US100 CFD (USATECHIDXUSD), free public: 1-minute BID bars (cached on Actions since CFDVERIFY) to
build the trades; hourly tick files (ask, bid, millisecond time) for every hour from entry to the 15:55 flat, every
trading day 2024-01-02 .. 2026-10-30. Run on GitHub runners (Dukascopy rate-limits the sandbox). Only the per-trade
derived table and text output are committed (`data/public/cfdfills_us100_ticks.csv`, `docs/jx_runs/cfdfills_ticks_20261218.txt`).

**Trades.** OD575 plain (Finotive x2, Hola, FundingPips, FunderPro), OD575 H2 (WSFunded), OD590 H2 (Funded Squad), built
on US100's own bars with the forward-log code (`scripts/forward_cfd.py`, proven equal to the backtest legs 21/21):
stop S = 0.125 x median 09:30-15:55 range of the 20 previous sessions, target 8 x S, flat 15:55 close.

**Tick fill rule (the EA's behaviour, `mt5/OpeningDriveScaled.mq5` v1.21).**
- Entry: market order sent at the entry bar's close (09:36:00 / 09:51:00 NY) plus latency L; fill = first tick at or after
  that time, at ASK for buys and BID for sells. SL and TP are set from that fill price.
- Stop (server-side): long triggers on the first tick with BID <= SL, short on ASK >= SL; fill = that tick's price
  (so gaps through the stop are paid in full).
- Target (limit): long when BID >= TP, short when ASK <= TP; fill at TP.
- H2: no SL/TP for the first 60 s; at the first tick 60 s after entry, close at market if beyond SL or TP, else set them.
- Flat: first tick at or after the 15:55 bar close plus L, at BID for longs and ASK for shorts.
- L = 0 s and 1 s. Headline L = 1 s.

**Timing of inputs.** Direction and S: known at the entry bar's close (prior 20 sessions + the 09:30..entry bars). Fill,
stop, target, flat: each uses only ticks at or after its own trigger time. No selection or exclusion by outcome; a day
whose tick files Dukascopy never answers is dropped from the tick statistics and listed.

**Pricing the accounts (executable book).** The CFDAUDIT harness (`scripts/cfdaudit_20261218.py`, day-by-day legs and
`firm_sim2`) gets one more variant: on each NQ trade whose date and rule exist in the tick table with the same side,
add dR x S_NQ to the trade's points, where dR = (tick pts - bar-model pts) / S_US100 at L = 1 s; open loss is
widened to at least the new loss. Days without a match keep dR = 0. Two versions:
- **TK (headline):** dR added and the model cost (0.015% round trip) kept. This double counts the spread (the ticks
  already pay it), so it is deliberately conservative.
- **TX (context):** dR added, model cost removed (the tick spread is the only cost).

**Reading (same scale as CFDAUDIT), per account, on TK 2024-26 $/yr vs the adopted figure:** >= 60% and 2016-20 not
negative = robust to real fills; 30-60% = fill-sensitive (start with the smallest account and compare the first 20 live
fills with this table); < 30% = OUT until a demo shows better fills. Also reported: entry spread, stop slippage
distribution (median/p90/p99/max), share of trades whose exit kind changes, mean dR by year.

## Part 2: EA in MT5's Strategy Tester on the same prices (items 3 and 6, attempt)

**Question.** Does the compiled EA, inside MetaTrader 5, take the same trades as the Python replay, across US DST
changes and with a server clock that is not New York time?

**Method.** On a GitHub Windows runner (no broker login): create a custom symbol `US100DK` from the Dukascopy 1m bars
(BID, spread from the ask) shifted to broker server time = UTC+2, UTC+3 while US daylight saving is on (the common
"New York close = midnight" server clock). Run the EA in the Strategy Tester (1-minute OHLC model, OD575 plain, fixed
risk, `InpServerGmtOffsetMin` = 120, `InpServerUsDst` = true) over 2024-01..2026-10, then once more with the bars shifted
on the EU DST calendar instead (UTC+3 during EU summer time) and `InpServerUsDst` = false, which is the other server
convention brokers use. Export the EA's trades and compare with the Python replay of the same bars.

**Pass criteria.** Per day: same trade/no-trade, same side, same exit kind on >= 98% of days, and every mismatch
explained (listed by date). Separately, the days within the two weeks around each US and EU DST change must match at
>= 98% (this is the time-zone check). If the tester cannot run without a broker login, Part 2 is recorded as
**not possible headless** and items 3 and 6 stay open until Jx's MT5 demo.

## Not covered
- Item 5: the firm's own feed (spread, server clock, symbol specs) needs the firm's MT5 login.
- Real execution at the firm (requotes, partial fills, max-deviation rejects): only a demo or live account shows it.

## Addendum A (before Part 2 runs, 2026-12-18)
- The custom-symbol bars carry **spread 0**: Part 2 checks the EA's logic and clock, and spread effects are measured
  by Part 1 on ticks. With spread 0 the EA and the Python BID replay see the same prices.
- The EA had no setting for a server on the EU summer-time calendar (it could only follow US DST or none, so an EU-DST
  server would be read 1 hour wrong from late March to the US change and from late October to early November, and
  its historical bars would be misdated in the 20-day range). Mechanical fix before the run: v1.22 adds
  `InpServerEuDst` (true = the server shifts on the EU dates). The EU run uses it; the US run is unchanged v1.21 logic.
- Tester settings: OD575 plain (`InpEntryHHMM` 935, K 8, F 0.125), funded risk 1%, `InpMaxSpreadPts` 1000 (off),
  1-minute OHLC model, 2024-01-01 .. 2026-10-31, deposit 100,000, leverage 1:100. Mismatches from the 1-minute OHLC
  model's own tick order inside a bar (stop and target in the same bar) are listed, not excused, in the 98% count.

## Addendum B (item 12, before running, 2026-12-18): FundingPips leverage from the official page
FundingPips' 1-Step Flex article (help.fundingpips.com, render cfd63) gives indices 1:20 on the Standard challenge
account; Master (funded) accounts have temporary dynamic leverage by lot size since 16 Mar 2026, down to 1:5 at
0.50 lots and above. The model used 1:5 in both phases. Re-price FundingPips 1-Step Flex 100K with the CFDIMPROVE engine
and adopted settings (OD575, challenge risk 1.5%), challenge leverage 20, funded leverage 5 (our funded size is far
above 0.50 lots, so 1:5 applies). Report 16-20 / 21-23 / 24-26 / 2013-15 $/yr and cash vs the adopted 22,896.
Adopt if 2016-20 and 2013-15 stay >= 0 (the CFDIMPROVE bar); it is a rule-fact correction, not a parameter search.
`scripts/cfdfplev_20261218.py`.

## Part 2 result (run 50230375807): NOT POSSIBLE HEADLESS
The custom symbols imported (1,037,856 bars each, US and EU server clocks) and EA v1.22 compiled with 0 errors and
0 warnings on MetaTrader build 6414, but the Strategy Tester refuses to start: "tester not started because the account
is not specified". MT5 needs a logged-in account even to test on a custom symbol. Items 3 and 6 stay open until Jx's
MT5 demo login exists. With it, the same workflow runs unchanged (add the login to the tester ini).
Output: `docs/jx_runs/cfdfills_mt5_20261218.txt`.

## Addendum C (2026-12-18, before any tick result was seen)
Run 1 (8 slices) hit the 150-minute job limit (Dukascopy rate-limits each machine) and was cancelled with no output.
Mechanical change only: 20 slices; tick hours fetched per day from the entry hour onward and only until every trade of
the day has exited on ticks (a trade still open at the end of the fetched hours is never scored early); progress written
as it goes; tick cache saved even when a job stops. The fill rule, trades and reading are unchanged.

## Addendum D (2026-12-18, before running): Part 2b, the EA's own code with a simulated broker (no login)
Jx asked for a way that needs no login from him. MT5 runs **scripts** without a login (the import script ran in run
50230375807), so the EA's unchanged source is compiled into a script (`mt5/EaHarness.mq5`) that replays the same
server-time bars as Part 2 and drives the EA's own `OnInit`, `OnTimer` and `OnTradeTransaction`. Only the broker is
simulated (`mt5/SimBroker.mqh`, via `#define` of the platform calls the EA makes): clock = the bar's server time, quote
(bid = ask, spread 0) = the previous bar's close at the start of each minute (the Python replay's entry price), one
timer call per minute, stop checked before target on each bar's low/high from the entry minute on (the Python leg's
order), flat at the EA's own 15:56 timer call at the last close. Symbol spec: tick size 0.01, tick value 0.01 ($1 per
point per lot), lot step 0.01, leverage 1:20. Inputs as Part 2 (OD 935, K 8, F 0.125, risk 1% funded, offset 120,
US-DST then EU-DST run); they are set by writing a copy of the EA with those input defaults (each replacement asserted),
the repo file is not changed.
What it checks: signal, side, 20-day median stop S, size, entry/stop/target prices, server-clock and DST handling,
flat timing, and the journal. What it does not check: real fills, spreads, broker rejections (Part 1 and Jx's demo).
**Pass criteria (unchanged from Part 2, plus):** same trade/no-trade, side and exit kind on >= 98% of days and on >= 98%
of DST-change-week days, every mismatch listed; and on shared days median |S_EA/S_py - 1| < 0.1%, entry price equal to the
Python px within 0.01, lots = floor(1000 / S / 0.01) x 0.01 on >= 98% of days, and exit R equal to the Python R within
0.01 on >= 98% of days.
- Addendum D, extra run (added before any harness output): **h2** = OD 09:50 with `InpMinHoldSec` = 60 (WSFunded,
  Funded Squad), US-DST bars, vs the Python OD590 H2 leg (a hold-end exit counts as kind "close", since the EA closes it
  itself). Same criteria. The simulated catastrophe stop (5 x S) during the hold is not in the Python leg; any day it
  fires is listed as a mismatch.

## Part 2b result (run 50254122429) and Addendum E (written after the result, before the fix is run)
Result, US-DST / EU-DST / hold runs: same trade, side and exit kind 99.32% / 99.32% / 98.77% (bar 98%); DST-change weeks
100% / 100% / 99.40%; S median |EA/py - 1| 0.0068%; entry price within 0.01 on 100%; exit R within 0.01 on 99.45% /
99.45% / 99.18%. Lots: 73.6% on the exact formula with the journal's S, which is printed to 2 decimals; with that rounding
(any S within +-0.005 of the printed value) 775/775 = 100% (checked on `data/public/cfdfills_harness_journal_us.csv`).
**All Part 2b criteria pass.** Mismatches: 4-5 days per run are US half-day / holiday sessions (2024-11-29, 2024-12-24,
2025-11-28, 2025-12-24, 2026-06-19, 2026-07-03): the market stops near 13:00-13:15 New York, the Python leg closes at the
last bar, but the EA's 15:56 flat never comes that day, so it **held the position into the next session (over the
weekend after Fridays)**. 2026-04-28 (EA-only trade), 2024-04-09 and 2025-08-27 (hold run) are missing-bar days in the
data (EA used the next bar; live the timer runs every second).
**Addendum E (mechanical fix, EA v1.23):** input `InpEarlyCloseFile` (MQL5/Files csv, "YYYY.MM.DD HH:MM" New York): on a
listed date the EA flattens at that minute instead of 15:56 and takes no entry at or after it. Live file
`mt5/early_close_2026_27.csv` (US holiday sessions and half days, flatten 12:55). Re-check: the harness re-runs with a
file built from the data (each day whose last RTH bar is before 15:50, flatten at that bar + 1 minute, which equals the
Python leg's last-bar close); pass = the same Part 2b criteria with the half-day mismatches gone.
- Addendum E harness detail (before the re-run): when bars have a gap, the harness also fires one timer call 60 s after the last bar (quote = its close), as the live 1-second timer would; nothing else changes.

## Addendum E result (run 3 = 50261506111, repeat run 4 = 50262717064: IDENTICAL)
EA v1.23 with the early-close file: same trade, side and exit kind 99.86% (US-DST), 99.86% (EU-DST), 99.73% (hold);
DST weeks 100% / 100% / 100%; exit R within 0.01 on 100%; total R EA 207.54 = Python 207.54 (hold 89.98 = 89.98);
lots 100% once the journal's 2-decimal S is allowed for. Remaining mismatches: 2026-04-28 (EA trades, Python reference
has no setup that day; cause not checked) and 2025-08-27 in the hold run (EA short vs Python long; cause not checked,
likely a missing 09:50 bar). **PASS: items 3 (EA logic on a broker-style server clock) and 6 (EU-DST) are closed for the
EA's logic.** Not covered: real fills, broker rejections and contract size (first live week).
Outputs: `docs/jx_runs/cfdfills_harness_run3_20261218.txt`, `docs/jx_runs/cfdfills_harness_rerun_20261218.txt`.

## Part 1 result: tick replay and firm pricing (2026-12-18, run 50247543835; re-run of the pricing identical)
- Tick replay, Dukascopy US100 2024-01..2026-10, 726 of 730 days per rule (4-5 days without tick files):
  - OD575 at 1 s latency: mean R +0.205 on ticks vs +0.285 bar model (mean dR -0.080, median -0.011); exit kind same
    98.5%.
  - OD590 H2 at 1 s: +0.097 vs +0.124.
  - Entry spread median 1.38 pts (p90 1.51).
  - Stop fill beyond the stop: median 0.40 pts, p90 1.6, p99 6.2, max 88 pts (one gap).
  - The loss is spread plus a few large stop gaps, spread evenly across 2024, 2025 and 2026.
- Per account, TK (ticks + model cost, spread counted twice) 2024-26 $/yr vs adopted, with the verdict:

| Account | Adopted | TK | Share kept | Verdict |
|---|---|---|---|---|
| Finotive 1-Phase Pro | 39,806 | 28,125 | 71% | robust |
| Finotive 1-Phase | 36,102 | 26,021 | 72% | robust |
| Hola Prime 1-Step Fly | 29,080 | 21,370 | 73% | robust |
| FundingPips 1-Step Flex | 22,896 (1:5 basis) | 13,220 | **58%** | **fill-sensitive** |
| FunderPro Classic | 29,233 | 25,556 | 87% | robust |
| WSFunded Ultra (H2) | 37,646 | 29,344 | 78% | robust |
| Funded Squad 1-Step Lite (OD590 H2) | 20,220 | 17,595 | 87% | robust |

  - 2016-20 is unchanged (the tick table covers only 2024-26) and positive for every account.
  - TX (tick spread as the only cost) keeps 77-110%.
  - FundingPips at its adopted 1:20 figure (31,583) was not re-priced on ticks. Scaling by the same 58% gives about
    $18K/yr. That is an assumption, not a run.
  - Fill-sensitive rule for FundingPips: start with the smallest account and compare its first 20 live fills with
    `data/public/cfdfills_us100_ticks.csv`.
- Outputs:
  - `docs/jx_runs/cfdfills_ticks_20261218.txt`
  - `docs/jx_runs/cfdfills_firms_20261218.txt`
  - command: `VMODE=ticks uv run python -u -m scripts.cfdaudit_20261218`
