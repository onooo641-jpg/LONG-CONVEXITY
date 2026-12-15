# PREREG TTRADES (2026-12-15): the friend's "TTrades Fractal A+" pack, out of sample

**Why.** Jx (2026-12-15): "My friend found a new idea he said it has a high chance of being better than my current lucid
strategy investigate and research." The pack is `TTrades_Fractal_APlus_PropFirm_Pack.zip`. It holds:
- a Python backtest, `strategies/ttrades_fractal_aplus.py`;
- a Pine script;
- two CFD prop-firm simulators;
- a Chinese-language report.

The report's claims:
- **Window:** 2024-12..2026-12 (2 years), on one-minute bars.
- **Bare model, net of 0.1R:**
  - CL 4H/15m: +20.5R over 55 trades.
  - GC 1H/5m: +18.6R over 174 trades.
  - MNQ 1H/5m: −23.3R. The model loses on Nasdaq.
- **Prop results, 3 accounts at 100K risking $2,000 a trade, over 2 years:**
  - GC 1H/5m at FundingPips (CFD): +$13,626.
  - CL 4H/15m at E8 One: +$14,202.
  - "LTF Sweep v6 (MNQ)" at Topstep 100K: +$26,601.

The Python file is not committed here. It is the friend's code from an uploaded zip, and the repo records the rule, not
the file. The rule is reproduced in `scripts/ttrades_20261215.py`. Only the data loader changes.

## Search gate (desk, before any data)
- **G1 New:** in our candidates list, no gold or oil prop stream and no TTrades/CISD/fractal model.
- **G3 Payer:** prop-firm fees, as for Z.
- **G4 ROI arithmetic, from the pack's own table:**
  - The best A+ cell earns $14,202 per 2 years on 3 CFD accounts, about $7,100/yr.
  - In the same table, the friend's LTF sweep at Topstep earns $26,601, about $13,300/yr.
  - Z on 5 LucidFlex in the 2024–26 headline earns $31,321/yr on $12,012 cash.
  - So the pack does not show A+ beating Z, even by its own numbers.
  - The test is still run, for two reasons:
    1. A+ trades gold and oil, which are uncorrelated with Z's NQ trades. It could be an extra stream on the same
       accounts.
    2. Its edge is claimed from a 2-year window chosen after the fact: the best 2 of 10 symbol/timeframe cells. Only
       data outside that window can show whether the edge is real.
- **G2 Access, third-party only (the official help pages on intercom.help are blocked from this sandbox):**
  - FundingPips reportedly allows only the trader's own EA, with proof of ownership. A third-party EA is not allowed
    unless it only manages trades. The friend's code would be third-party for Jx.
  - E8 reportedly bans the same EA or strategy run by multiple users or across multiple accounts.
  - Both are "risk" until read on the firm's own pages.
- **G6 Data probe:** Dukascopy one-minute BID and ASK candles for XAUUSD and LIGHTCMDUSD (the WTI CFD). These are the
  instruments a CFD firm trades. Fetched day by day from datafeed.dukascopy.com, 2016-01..2026-11.
- **G7 Replay:** the model is already a bar-by-bar replay. Decision times are listed below.

## Decision times (G7)
| Decision | Inputs | Known at |
|---|---|---|
| Daily bias (C2 closure, C3 engulf), EQ | last 3 daily candles, session day ending 18:00 New York | that day's close (bias applies to the next day) |
| HTF C2 closure at a POI | C1, C2 high/low/close; HTF FVGs formed in the 30 bars before C2 | C2 close |
| LTF CISD | extreme of C2's LTF bars; a later LTF close beyond the open of the run of candles that set it | that LTF bar's close |
| Entry (C3 continuation) | an LTF pullback that taps an LTF FVG, then a close beyond the pullback's open | LTF bar close; filled from the next minute |
| Stop / target | stop = the pullback extreme; target = +2R, kept only if inside the 20-bar HTF high/low | entry |
| Exit | one-minute high/low; stop first if both are hit in one minute; 48 h time stop | each minute |
| One trade at a time per cell | entry must be after the previous exit | entry |

## Data and periods
- **Gold:** Dukascopy XAUUSD one-minute BID; ASK for the spread.
- **Oil:** Dukascopy LIGHTCMDUSD one-minute BID and ASK. CFD price, no contract rolls. Any roll gaps the series
  carries are kept as they are; this is a limitation.
- **Nasdaq:** NQ one-minute futures in the repo, for the MNQ row.
- **IN window** (the friend's): 2024-12-01..2026-11-30.
- **OUT window:** 2016-01-01..2024-11-30. This is the test.

## Costs
1. **The pack's flat 0.1R per trade.** Shown for comparison only.
2. **Realistic, judged:**
   - Signals use BID, as the model's charts do.
   - Spread: a long enters at ASK (BID close plus that minute's spread) and exits at BID. A short enters at BID and its
     exit pays the exit minute's spread.
   - Commission per round trip, in price units: gold $0.07/oz ($7 per lot), oil $0.02/bbl ($20 per 1,000 bbl lot).
   - Cost in R = (spread paid + commission) / stop distance.

## Stage 1: kill-only
Cells judged: the two cells the pack promotes, **GC 1H/5m** and **CL 4H/15m**. The other 8 cells are reported only.

A cell is **killed** if its OUT-window mean R after realistic cost is ≤ 0.

- If both cells die, the verdict is **FAIL**. A+ is not better than Z, and Stage 2 is not run.
- If a cell survives, **Stage 2** is pre-registered separately before any figure. It will price A+ on LucidFlex 50K
  micros (MGC/MCL) as an extra stream next to Z, on the Lucid pipeline. Its bar: Z + A+ beats Z alone on 2024–26 $/yr
  per cash dollar.

A Stage 1 survival is never a pass.

**Reported with it:**
- trades per year;
- win rate;
- mean R and t-stat by window;
- R by year;
- the IN-window figures (to check the replication matches the pack).

## Addendum A (2026-12-15 06:45 UTC, before any gold/oil figure): data source switched to Databento futures
- **Why:** Dukascopy throttled both the sandbox and the GitHub runners. One fetch chunk of 16 finished in about 50 minutes.
  Jx approved up to $40 of Databento credit ("40usd left credit use them").
- **Data:** GC.v.0 and CL.v.0 one-minute bars from GLBX.MDP3, 2016-01..2026-11 (front month by volume).
  - These are the contracts traded at a futures prop firm (as MGC/MCL micros), so they match the pack's own symbols.
  - The purchase runs only if the quote is ≤ $36, which leaves credit for the monthly jobs. Licensed data is never
    committed.
- **Rolls:** the pack's rule is restored.
  - A roll happens where `instrument_id` changes.
  - A setup is skipped if C1, C2 or C3 contains a roll.
  - An open trade exits at the previous minute's close before a roll.
- **Realistic cost (futures):**
  - Slippage: one tick (GC 0.10, CL 0.01), in place of the quoted spread.
  - Commission per round trip: GC 0.07, CL 0.02, as registered.
- **Unchanged:** the rule, the windows (IN 2024-12..2026-11, OUT 2016-01..2024-11), the promoted cells, and the kill
  criterion.
- The Dukascopy CFD path is dropped. Its one finished chunk is not used.

## Result (2026-12-15; `docs/jx_runs/ttrades_20261215.txt`, RE-RUN identical): FAIL
- **Replication:** the port matches the pack's own 2-year window within 1–2 trades per cell:
  - CL 4H/15m: 54 trades / 50.0% / +27.0R, against the pack's 55 / 49.1% / +26.0R.
  - GC 1H/5m: 172 / 38.4% / +26.0R, against 174 / 40.2% / +36.0R.
  - MNQ: 161 / 32.9%, against 163 / 31.9%.
- **OUT 2016-01..2024-11, after realistic cost:**
  - GC 1H/5m: −0.330R per trade over 631 trades, t −6.0. It is negative even gross (t −2.5), and negative in every
    year 2016–24.
  - CL 4H/15m: −0.176R per trade over 223 trades, t −1.8. Gross is +0.044R, which costs erase.
- **Both promoted cells are killed. Stage 2 is not run.**
- **Why the pack looked good:** both cells were picked from 10 on a 2-year window. In the by-year table, gold is
  positive only in 2025–26, which is that window. (The table's 2025 and 2026 rows are IN-window rows printed with the
  OUT years.)
- **Data:** Databento GC.v.0 + CL.v.0 ohlcv-1m, 2016-01..2026-11, $27.86 of credit (Jx approved up to $40). Databento
  flagged a few degraded days; they are kept.
