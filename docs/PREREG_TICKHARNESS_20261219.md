# PREREG TICKHARNESS (written 2026-12-19, completed 2026-12-21 before any run): the bot's own code on real US100 ticks

## Question
Jx: "Before real money, run the bot on a demo first so it can check that the limit orders fill as modelled."
A broker demo needs a login (FundingPips trial: his own PC only, no VPS; we create no accounts in his name). This test
does the part that needs no login: the EA's own source (`mt5/OpeningDriveScaled.mq5`, **v1.26**, see below) runs inside
MT5 on GitHub's Windows runner against a simulated broker fed with **real Dukascopy US100 bid/ask ticks**, and its trades
are compared with the Python tick replay that priced the limit entry (CFDLEVER, `data/public/cfdlever_us100.csv`).
The live-broker demo stays Jx's step (the firm's own prices, spreads, order handling and real rejections).

## EA v1.26 (mechanical fixes, no rule change), made before this test
An outside review of v1.25 (pasted by Jx, 2026-12-21) listed seven failure paths. Each was checked against the source
and is real:
1. After a restart, the link published "flat" while a limit order was still resting -> OnInit counts a resting limit as open.
2. After a restart, the limit's market fallback was sent without the EA's magic number (set only in TryEntry), so the bot
   would not have seen or managed that position -> magic set in OnInit and in SendMarket.
3. The limit's delete was not confirmed before the market fallback -> the fallback waits until the order is gone (retry each second).
4. A failed hold-end close cleared the hold flag (no retry) -> flag restored, retried next second.
5. A modify that returned true but was rejected by the server counted as done -> every trade call now checks the server
   retcode (`TradeDone`: DONE, PLACED or DONE_PARTIAL).
6. A failed margin calculation let the full size through -> the day is skipped and journalled ("margin check failed").
7. After the 2-10 s link wait the spread was not re-checked -> re-checked; too wide = skip and release the claim.
Also: the soft stop is cleared only once its close went through (else retried next second).

## Data
- Days: 100 trade days drawn with seed 1 from the OD575 rows of `data/public/cfdlever_us100.csv` (2024-01..2026-10),
  excluding early-close days (last RTH bar before 15:50 New York) and days where any compared Python variant is
  `no_ticks`. Same days for every run.
- Ticks: Dukascopy US100 hourly tick files, 09:29:00-16:00:30 New York (plus the last tick before 09:29 for the opening
  quote), from the CFDLEVER tick caches (fetched again only if missing); server time = UTC+2, +3 in US summer time.
  Raw ticks are a 2-day artifact only, never committed.
- Bars: the same server-time 1-minute bars as the CFDFILLS harness (`us100dk_us_m1.csv`) for the 20-day range and the
  09:30/signal bars, exactly as in CFDLEVER's trade list.

## Simulated broker (`mt5/SimBrokerTick.mqh`): what each decision sees and when
- Clock: the EA's 1-second timer fires at every whole server second of the window; before each call every tick with
  time <= that second has been applied; the quote the EA reads is the last of them (as a live terminal).
- Market order: fills at once at the ask (buy) / bid (sell). Limit order: fills at its price on the first tick strictly
  after it was placed where ask <= price (buy) / bid >= price (sell). `OrderSelect`, `OrderDelete`, `ResultOrder`,
  `HistoryOrderSelect`, `ORDER_STATE` as on MT5. Positions keep the magic number they were opened with.
- Stop/target: checked on every tick after the fill (buy on the bid, sell on the ask); stop fills at that tick's price,
  target at its price (as the Python replay).
- Soft stop's closed bar (`CopyRates(...,1,1,...)`): close = last bid of that minute, spread = last ask - bid. The harness
  copy of the EA calls a position-based helper for that one line (asserted once); every other line is unchanged except
  input defaults (as CFDFILLS Addendum D). Forming bar: flat at the current bid. $1/point/lot, lot step 0.01, 1:20.
- `FAULTS` runs: each day the first close fails (false, requote) and the first modify and first order delete return true
  but are rejected by the server (retcode 10006) and change nothing.
- `RESTART` run: 20 s after the day's first order the EA is restarted (OnDeinit, fresh trade object with no magic,
  OnInit); MT5 global variables survive, as on a real restart.

## Runs (OD 09:35, K 8, F 0.125, risk 1% funded, `InpAnchorTrigger` true, server offset 120, US-DST)
| Run | Inputs | Python column | Stands for |
|---|---|---|---|
| a1 | `InpLimitSec` 0 | `A1`, h2=0 | market entry (Hola, FundingPips, Finotive 1-Phase base) |
| lb60 | `InpLimitSec` 60 | `LB60`, h2=0 | Finotive Pro |
| lb30c15 | `InpLimitSec` 30, `InpSoftStopH` 1.5 | `LB30_C1.5`, h2=0 | FunderPro |
| lb60h2 | `InpLimitSec` 60, `InpMinHoldSec` 60 | `LB60`, h2=1 | WSFunded |
| lb60h2f | lb60h2 + FAULTS | `LB60`, h2=1 | failure handling: hold, delete, modify, close |
| lb30c15f | lb30c15 + FAULTS | `LB30_C1.5`, h2=0 | failure handling: soft stop, delete, close |
| lb60h2r | lb60h2 + RESTART 20 s | `LB60`, h2=1 | restart while the limit rests / the hold runs |

## Comparison (per run, sampled days)
- R = (exit - entry) x side / S_python; Python R = `pts_<v>` / S.
- Fill type: EA "limit" (the limit filled) vs "market" (fallback), against Python `lim_<v>`.
- Exit kind: broker stop -> "stop" ("hard" when `InpSoftStopH` > 0); target -> "target"; EA close at/after 15:55:59 New
  York -> "close"; EA close 60-64 s after the fill in a hold run -> "min1"; any other EA close -> "soft".

## Pass criteria (every run must pass)
1. EA trades on >= 97% of the days; side = Python on 100% of shared days; median |S_EA/S_py - 1| < 0.1%.
2. Same fill type on >= 95% of shared days (limit runs).
3. Same exit kind on >= 95% of shared days.
4. |mean(R_EA - R_py)| <= 0.02 R per trade.
5. At most one trade per day, and every position carries the EA's magic number (catches fix 2 in the restart run).
Report only: mean R per run (EA and Python), the EA's limit gain (lb60 - a1) next to Python's, and the journal's failure
and retry rows. The 95% bars (98% in the bar harness) allow for the one built-in timing difference: the EA acts on the
last tick at or before its timer second, the Python replay on the first tick at or after bar close + 1 s.

If a run fails: list every mismatching day, find the cause, fix only mechanical EA/harness bugs (each written here as
an addendum before re-running), re-run all runs; both results kept. A pass is re-run once and must be identical.

## Outputs
`docs/jx_runs/tickharness_20261219.txt`, ledger row TICKHARNESS, CANDIDATES/NOTES_JX line, `00_JX_START_HERE` pages.
Code: `scripts/tickharness_20261219.py`, `mt5/SimBrokerTick.mqh`, `mt5/HarnessTickMain.mqh`,
`.github/workflows/tickharness.yml` (trigger `.github/tickharness_request.txt`). Presets: `scripts/cfd_presets.py` ->
`00_JX_START_HERE/presets/*.set`.
