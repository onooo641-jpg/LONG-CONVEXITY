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

## Addendum A (2026-12-21, written after run 50786228403, before the re-run)

**Run 1 result (kept on record): FAIL on the original criteria.** Market entry (a1) passes every criterion (mean R
diff +0.0001). The limit runs miss criterion 2 (fill type same 84-91%, need 95%) and some miss 3 (exit kind 92-93%);
FunderPro's limit + soft stop (lb30c15) also misses 4 (EA -0.036 R/trade vs the model). Safety: no position left open
in any run, one trade a day, every position carries the magic; the fault runs (123 and 92 injected faults) and the
restart run (100 restarts) finish every day.

**Diagnosis (traced by hand on 2024-01-26, `lb30c15`):** the harness fires the EA's timer exactly on the second, so it
decides at 09:36:00 on the quote then; the Python model (`replay3`, LAT = 1 s) uses the first tick at or after
09:36:01. On that day the anchors differ by 0.135 points; the 10:27 minute closed at 17457.002, just beyond the EA's
soft stop (17456.914) and just inside the model's (17457.049), so the EA exits at 10:28 (-1.00 R) and the model a minute
later (-1.43 R). That is timing, not a code fault. Live, the timer fires at a random point inside each second and
the order reaches the broker some 0.1-0.5 s later, so both timings are plausible.

**Added runs (same EA source, same 100 days):** `a1p`, `lb60p`, `lb30c15p`, `lb60h2p` = a1, lb60, lb30c15, lb60h2 with
`#define PHASE_MS 1000` (harness: the timer fires 1 s into each second; ticks up to s + 1 s are applied first; the
EA's clock still reads s). Mechanical harness option; the EA is unchanged.

**Addendum A pass criteria (all must hold):**
- A1: each of the four +1 s runs passes the original criteria 1-5 against the Python model (EA logic = model when the
  timing is the same).
- A2: each fault/restart run against its no-fault twin (lb60h2f and lb60h2r vs lb60h2; lb30c15f vs lb30c15): same days
  and side, |mean R diff| <= 0.02, criteria 1 and 5. (These twin numbers were already visible in run 1; A2 is stated
  here so that the safety part has an explicit bar, and is not counted as new evidence.)
- A3: no position left open at any window end in any run.

**Reported, not pass/fail:** the timing sensitivity (EA at +0 s minus EA at +1 s, mean R per trade, per variant) and
the limit gain lb60p - a1p. If FunderPro's limit + soft stop loses more than 0.02 R/trade at +0 s, the dashboard says
its figure depends on order timing and that the demo's first 20 fills decide it.

If A1 fails, the gap is not only timing: the limit and soft-stop settings go back to market entry until it is found.

## Addendum B (2026-12-21, written after run 50802444556, before CFDQUOTE runs)

**Run 2 (Addendum A) result, kept on record: FAIL.** Market entry at +1 s matches the model (a1p diff -0.001 R). The
limit runs at +1 s match the model's money for LB60 (diff -0.003 / -0.006 R) but miss criterion 2 by one day (94%)
and lb60h2p misses 3 (93%). FunderPro's lb30c15p is still -0.030 R/trade (criteria 2-4 fail). A2 (fault and
restart runs vs their twins) and A3 (nothing ever left open, all 11 runs) pass.

**Cause found:** the +1 s timer still is not the model's quote rule. The model takes the FIRST tick at or after each
decision time (+1 s); the EA (and a real terminal) uses the LAST tick at or before it. A Python replay with the EA's rule
(`CFDLEVER_QUOTE=prev`: 0 s delay, last tick at or before every decision: entry quote, limit expiry, hold end, soft
exit, flat) reproduces the MT5 EA exactly on the days traced by hand: 2024-01-26 FunderPro setting -1.004 R (EA
-1.004), 2024-03-19 LB60 market fallback -1.120 (EA -1.120) and FunderPro setting -1.071 (EA -1.071). With a stop that
acts on a 1-minute close, a one-tick anchor difference flips knife-edge days (2026-10-05: model +4.16 R, EA -0.98 R).

**CFDQUOTE (new run):** the CFDLEVER tick replay (all 15 variants, 2024-26, same trades, same tick cache) with the EA
quote rule -> `data/public/cfdlever_us100_eaquote.csv`, `docs/jx_runs/cfdquote_ticks_20261221.txt`.

**Decisions (fixed now):**
- **B1, logic check:** the run-2 EA outputs at the EA's own timing (a1, lb60, lb30c15, lb60h2) against the EA-rule
  replay on the same 100 days pass the original criteria 1-5
  (`docs/jx_runs/tickharness_eaquote_20261221.txt`). If B1 fails, every limit and soft-stop setting goes back to plain
  market entry until the cause is found.
- **B2, limit entry:** the CFDLEVER L4 selection (`l4()`, rule unchanged: pick on 2024, keep only if it beats market
  in 2025-26, account adopts at >= 1.05x real-fill $/yr) is re-run on the EA-rule replay
  (`CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdlever_20261219 --l4`). An account
  keeps `InpLimitSec` only if it is adopted again; otherwise its preset goes to 0.
- **B3, soft stop (FunderPro C1.5, Finotive 1-Phase C1.25):** on the EA-rule replay, the market-entry soft-stop
  variant's 2024-26 mean R per trade for the firm's rule and hold must be >= the intrabar-stop A1's. Otherwise
  `InpSoftStopH` goes to 0 for that firm. (Weaker than the original 1.10x $/yr bar; it only asks whether the soft stop
  still does not lose under the EA's quote rule.)
- Changed settings are re-priced with the same firm simulator before the dashboard changes; re-run once for
  identical output.

### Addendum B results (CFDQUOTE run 50805963778, written before the v1.27 harness re-run)
- **B1:** the MT5 EA (run 50802444556, the EA's own timing) equals the EA-rule replay: a1, lb60, lb30c15 100% same fill
  type and exit, mean R diff 0.0000; lb60h2 fills 100%, R diff -0.0014, exit kind 93%: the 7 differing days are the
  60 s hold end, where v1.26 compared whole seconds and could end the hold up to 1 s early (59.x s after the fill).
  **Bug fixed in v1.27** (milliseconds; the hold now lasts a full 60 s, which is what WSFunded/Funded Squad's rule needs).
  The v1.27 harness re-run must show lb60h2 >= 95% exit kind against the EA-rule replay.
- **B2 (`docs/jx_runs/cfdquote_l4_20261221.txt`):** LB60 re-adopted at WSFunded (1.06x) and Finotive Pro (1.15x).
  FunderPro: no limit variant chosen for C1.5 (LB30_C1.5 2025-26 +0.087 vs market +0.111) -> `InpLimitSec` 0.
  The same rule would now also adopt LB60 at FundingPips (1.07x) and LM60_C1.25 at Finotive 1-Phase (1.17x); B2 only
  allowed keeping or dropping, so these are NOT adopted (candidates for a later pre-registered test).
- **B3:** OD575 h2=0 on the EA-rule replay: A1 +0.2234, A1_C1.5 +0.2351 (FunderPro keeps C1.5), A1_C1.25 +0.1999
  (Finotive 1-Phase: soft stop off). Note: by the original CFDTICK2 measure ($/yr) C1.25 would still be 1.15x
  (30,533 vs 26,561); the pre-registered proxy decides, and the cost is stated.
- **Prices (`docs/jx_runs/cfdquote_20261221.txt`, re-run identical):** EA-rule real-fill $/yr 2024-26 at the final
  settings: WSFunded 40,985, Finotive Pro 37,553, FunderPro 31,875, Hola 30,762, FundingPips 26,836, Finotive 1-Phase
  26,561.
- **v1.27 re-run (harness run 50808795510), B1 final: PASS.** Against the EA-rule replay, every run at the EA's own
  timing passes criteria 1-5: a1, lb60, lb30c15 identical; lb60h2 exit kind 99% (was 93% on v1.26), R diff -0.0004;
  fault runs and the restart run also pass; nothing left open in any of the 11 runs; the live EA compiles 0/0. (The +1 s
  runs differ from a 0 s replay by design and are not part of B1.)

**Overall verdict:** the bot's logic equals the backtest on real ticks (on the bot's quote rule) and survives broker
errors and restarts. Settings changed by Addendum B: FunderPro `InpLimitSec` 0, Finotive 1-Phase `InpSoftStopH` 0.
