# PREREG CFDVERIFY (2026-12-17): verify the CFD numbers before trading

**Question (Jx: "how can we verify CFD numbers, random, make it nearly ready to trade").** Do the CFDDEEP4 rules-read
books hold up under (V1) an independent replay, (V2) random-direction trades, (V3) years never used for selection,
(V4) real US100 CFD prices instead of NQ futures, (V5) the firms' own rule pages? And (V6) build the MT5 bot.

**Book under test** (CFDDEEP4 Part L, 3d; configs as chosen there, risk per trade % of 100K):
- $15K book: FundingPips 1-Step Flex x3 (OD0950 S20 k6, 1%), Funded Squad 1-Step Lite (OD0950 S20 k6, 1%),
  TFW Rapid PRO (OD0935 S20 k4, 0.75%), Goat Premium 2-Step (OD0945 S30 k6, 1%).
- $20K book: same, Finotive 2-Phase Pro (OD0950 S20 k6, 1%) instead of Goat Premium.
Rule ODhhmm Sxx kK: at the close of the bar stamped hh:mm New York time, go in the direction of (that close - open of the
09:30 bar); stop S NQ points, target K x S, else flat at the close of the 15:55 bar. One trade a day. Risk $ = risk% x
100K over S points; notional capped at leverage x 100K; cost 1.5 points round trip; FX 1.5% off yearly profit.

**Decision times:** direction and entry at the close of the hh:mm bar (known then); stop/target fixed at entry; exit at
first touch (stop first if both in one bar); account state (breach, pass, payout) updated only from trades already closed;
payout reviews on fixed calendar dates. No selection or merging by later outcomes. Program configs were chosen on
2016-23 in CFDDEEP2/4 and are frozen here.

## V1 Independent replay (`scripts/cfdverify_replay_20261217.py`)
New code that does not import any cfddeep/cfdnew module: reads NQ 1m bars through `ict.data`, builds each day's trade
from the rule above, and runs each firm's account day by day from that firm's written rules (FundingPips 1-Step Flex,
Funded Squad 1-Step Lite, Goat Premium 2-Step, Finotive 2-Phase Pro; TFW already has an independent match in the
firm-simulator self-test). **Pass:** each program's $/yr in 2016-20, 2021-23 and 2024-26 within max(2%, $300) of the
CFDDEEP4 figure, and buys/payouts per year within 0.5. A mismatch is investigated and reported; the CFDDEEP figures are not
adopted until it is resolved.

## V2 Random direction (coin flip)
Same days, entry times, stops and targets, direction drawn at random (200 runs, seed 1), exits re-simulated, each program
through its firm model, book summed. Report, per window: median book $/yr, share of runs > 0, and the real book's
percentile. **Reading (fixed now):** coin-flip median > 0 means the firms' structure pays by itself (expected);
real percentile >= 90 means the signal adds on top. Neither result kills the plan; a real book below the coin-flip
median in 2024-26 is reported as "signal hurts" and the plan's figure is then quoted at the coin-flip median.

## V3 Years never used (2010-06 .. 2015-12)
The frozen book on NQ 2010-06-07 .. 2015-12-31 (never used for any choice). **KILL** if the book's $/yr < 0 there.
Reported with each program's figure.

## V4 Real US100 CFD prices (Dukascopy USATECHIDXUSD 1m, via GitHub Actions; raw data not committed)
Same frozen book on Dukascopy US100 BID 1m bars 2016-01 .. 2026-10 (New York time). Cost 1.5 points; also run with cost =
median measured ASK-BID spread at 09:30-10:00 + 0.5 point if that is larger. Report trade-level agreement with the NQ
book (same direction share, same exit type share). **KILL** if 2024-26 book $/yr < 50% of the NQ figure or 2016-20 < 0.

## V5 Rules from the firms' own pages
FundingPips 1-Step Flex (target, daily, max loss, payout cycle), Funded Squad Lite, Goat 2-Step Premium, Finotive 2-Phase
Pro, TFW Rapid PRO: render their official pages. Any rule that differs from the model gets an addendum and a re-price
before the book is quoted again.

## V6 MT5 bot (no result to score; build only)
`mt5/OpeningDrive.mq5`: the rule above for one account, with guards (risk % of initial balance, one trade a day, no new
trade if today's loss limit or max loss would be within one stop, flat 15:55 NY, news blackout list, journal CSV).
Settings per firm in a table. Plus `scripts/cfdverify_journal_check.py` to compare a demo journal with the replay
signal day by day. Demo forward test on an MT5 demo/free trial before any purchase.

Costs, windows, gates and books are those of CFDDEEP4. Failures are recorded once; passes are re-run once.

## Addendum A (2026-12-17, after V3 ran, before any re-run): the 2010-12 NQ file is incomplete
V3 as written ran and printed KILL ($15K book -1,818 $/yr; $20K book -1,881). But the raw Databento file
`NQ_v_0_1m_2010_2017.parquet` has 09:30-15:55 bars on only 33 days in 2010 (from June), 73 in 2011, 112 in 2012, then
212 / 211 / 231 in 2013 / 2014 / 2015 (258 in 2016). Most 2010-12 days have evening bars only, so that V3 run mostly scored
missing days, not the rule. It stays on record as run; it is not a valid test of the book. Replacement, fixed before running:
- **V3a:** the same frozen book on NQ 2013-01-01 .. 2016-01-01 (the years with near-full coverage). Days with no 09:30 bar are
  skipped (no trade), as everywhere else. **KILL** if either book's $/yr < 0.
- **V3b:** the V4 Dukascopy fetch starts at 2012-01-01 instead of 2016-01-01, and the book is also run on US100 CFD prices
  2012-01-01 .. 2016-01-01. **KILL** if either book's $/yr < 0 there. If the Dukascopy US100 history starts later than 2012,
  the run uses what exists and says so.

## Addendum B (2026-12-17, V5 rules read from official pages, render cfd60; written before the re-price)
Differences from the model, and how the book is re-priced (CFDSCALE rule, f = 0.125; nothing re-chosen):
1. **Goat 2-Step Premium** (help.goatfundedtrader.com/2-step-premium.html, 80% margin article): funded indices leverage 1:10
   and margin use <= 80% of equity -> leverage cap 8 (was 10); funded "Max Daily Profit $4,000" on 100K -> only 4% of a
   day's profit counts (day_cap .04); 3 profitable days per evaluation step (model had none: adds min_days 3 to both
   steps); funded 7 profitable days of >= 0.5% (as modelled). "Goat Guard" applies on funded and is not explained on the
   pages read -> flagged. Own EAs only (proof of ownership), VPS/VPN banned, copying only between own Goat accounts.
2. **FundingPips 1 Step Flex** (official Compare and 1 Step Flex articles): 12% target, daily 2% or 3%, 12% static, 80%
   bi-weekly / 100% on demand, no minimum days, $400K max allocation (3 x 100K fits), copying between own accounts
   allowed, own EA with proof, VPS restricted: as modelled. Index leverage not shown on the pages read (a search snippet
   shows "Indices 1:20 1:5") -> priced both ways; the 1:5 figure is the one quoted.
3. **News (FundingPips Master, ±5 min of high-impact news and speeches):** profit from trades opened or closed in the
   window may be deducted. No calendar is used here, so the upper bound is priced: for every program, every winning trade
   that exits 09:55-10:05 New York time on any weekday gets zero profit (losses stay).
4. **Funded Squad 1 Step Lite** (fundedsquad.com/1-step): official target 8% (model 10%), 100% split (model 90%), on-demand
   rewards (model 14-day), fees refundable: the model is more conservative; kept as is.
5. **Finotive 2-Phase Pro**: the pages read list "floating drawdown", "notional volume" and "one-sided position
   concentration" controls without numbers -> flagged; the $15K book (no Finotive) is the one quoted.
The re-priced book is reported on NQ 2016-26 and on the four never-used sets. It is a re-price on stricter rules, not a
test: no pass/kill is attached beyond CFDSCALE's own judge, which is re-applied to the re-priced figures for information.

## Addendum C (2026-12-17, before any US100 data is seen): the steady book on real CFD prices
The book now proposed is the CFDBEST steady per-account choice (`docs/jx_runs/cfdbest_steady_choice.txt`, $15K book =
FundingPips x3, Funded Squad, TFW, Goat). `VMODE=steady` of `scripts/cfdverify_us100_20261217.py` runs it on any US100
1-minute file with the same code (`scripts/cfdbest_20261217.py` family_setups / walk / size / book, official rules,
rule-based news calendar) and, for comparison, on NQ futures.
- Data: Dukascopy USATECHIDXUSD (workflow), or a broker/firm MT5 export (`mt5/ExportM1.mq5` ->
  `scripts/mt5_m1_to_parquet.py`, `US100_PATH=...`). Both are reported separately if both arrive.
- Costs: the CFDBEST cost (0.0075% of price) and a second run with cost = the larger of that and the median measured 09:30-10:00 spread
  (2016-26, or the years the file has) + 0.5 points, expressed as a multiple of the first.
- Windows: 2016-20, 2021-23, 2024-26 where the file has data; 2012-15 when present.
- KILL (the CFD plan is not bought) if, at the measured-spread cost: the 2024-26 book is below 50% of the NQ figure from
  the same code, or 2016-20 (when present) is below 0, or 2012-15 (when present) is below 0. A file that covers only part
  of a window reports that window as partial and judges only full windows. There is no PASS from this check alone: the
  demo (journal checker) is still required.

### Addendum C note (2026-12-17, mechanical, before any US100 result)
MT5 run 50066015645 produced no bars: the symbol filter also matched Nasdaq-listed stocks and the export (oldest first,
unflushed) was killed at 60 min with an empty ND100m file; the analysis step also imported a module that needs the
friend's files. Fixes: index symbols ranked first (ND100/NAS100/USTEC/US100...), newest data first in 91-day pieces,
flushed per piece, 45-min self-stop, chart bar limit raised; NQ comparison falls back to the recorded same-code figures
when NQ data is absent. One context line added: the confirmed-rules book (FP 1:5, FP x3 + FS x2 + Goat). Kill rules unchanged.

### Addendum C partial run (2026-12-17 ~17:30 UTC, before any US100 result is seen)
The full Dukascopy fetch needs ~14 more hours (Dukascopy rate limits; 4 chunks at a time). Addendum C already says a
file covering part of the windows judges only full windows, so the finished chunks (2023-07..2026-10) are merged and
`VMODE=steady` is run on them now (`.github/workflows/cfdverify_us100_partial.yml`). Only 2024-26 can be judged; it can
only KILL (2024-26 at measured-spread cost < 50% of the NQ same-code figure). The full run still follows.
Mechanical fix (17:45 UTC, before any result): `scripts/fetch_duka1m_20261215.py` build() reused the name `out` for its
BID/ASK dict, so chunk mode never wrote its file (the first partial run failed on it; the main run would have ended with
no chunks). Renamed; the main run was cancelled and restarted on the fixed code (finished day files resume from the
Actions cache).

### Addendum C full result (run 50114019814, `docs/jx_runs/cfdverify_us100_v4_v3b_scale_scale_oos_steady_20261217.txt`, re-run identical)
Dukascopy US100 2012-01..2026-10, steady $15K book at measured spread + 0.5 pts: 12-15 113,400 (partial) / 16-20 131,676 /
21-23 174,434 / 24-26 167,414 (NQ same code 16-20 121,141 / 21-23 177,863 / 24-26 161,503). Same direction as NQ 98.4-99.5%.
**Survives** every kill rule (2024-26 104% of NQ, 2016-20 > 0, 2012-15 > 0). Context: the old fixed-20-point book loses on
US100 2012-15 (-2,206/yr, as on NQ; already replaced by the scaled stop, which makes +27,213 there).
