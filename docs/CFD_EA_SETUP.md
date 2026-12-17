# CFD bot: what it does, settings per account, and the steps before money

Bot: `mt5/OpeningDriveScaled.mq5` (MetaTrader 5, v1.21: OD + ORB modes, never-opposite link, first-minute hold, challenge/funded risk, leverage cap, news-window day skip). Compiles with MetaTrader's own compiler: 0 errors, 0 warnings
(`docs/jx_runs/mt5_compile.txt`). Rule tested in `docs/PREREG_CFDSCALE_20261217.md` (PASS) and re-priced on official firm
rules in `docs/PREREG_CFDVERIFY_20261217.md` Addendum B.

## Settings after CFDIMPROVE (2026-12-17, newest; supersedes the table below for these programs)
Source: `docs/PREREG_CFDIMPROVE_20261217.md` (run + Addendum A, both re-run identical); program settings from
`docs/jx_runs/cfdfirms3_choice.txt`. All OD mode, `InpF` 0.125, `InpK` 8, `InpM` 1, funded risk `InpRiskPct` 1.0.
Set `InpIsFunded` = false on the challenge, true once funded. `InpMinHoldSec` = 60 only where the firm bans trades closed
inside 60 s; then the bot places no stop/target for 60 s (a broker stop at 5 x the stop distance stays on as a crash
guard, `InpCatStopMult`), and at 60 s it closes if price is past the stop or target, else places them.

| Account (100K) | InpEntryHHMM | InpEvalRiskPct | InpMinHoldSec | 2024-26 $/yr | Cash |
|---|---|---|---|---|---|
| Finotive 1-Phase Pro | 935 | 0 (= 1.0) | 0 | 39,806 | 3,656 |
| WSFunded Ultra 2-Phase (ONE account only: copy-trading rule) | 935 | 1.5 | 60 | 37,646 | 3,174 |
| Finotive 1-Phase | 935 | 0 (= 1.0) | 0 | 36,102 | 3,250 |
| FunderPro Classic (no Swing; funded: `InpMaxLev` 6, `InpNewsHold` true + ISM/FOMC news file) | 935 | 1.5 | 0 | 32,810 | 2,695 |
| Hola Prime 1-Step Fly | 935 | 0 (= 1.0) | 0 | 29,080 | 3,132 |
| FundingPips 1-Step Flex | 935 | 1.5 | 0 | 22,896 | 1,332 |
| Funded Squad 1-Step Lite (low priority) | 950 | 0 (= 1.0) | 60 | 20,220 | 8,019 |

Journal check: set `RISK` to the risk in force (e.g. 1.5 in the challenge). With the hold on, the journal shows a
"hold" row (stop/target placed, seconds held) or a "flat" row "hold end: beyond stop/target" about 60 s after each entry.
FXIFY Pro 2-Step is out (CFDRULES6: its $4,000 daily profit cap). Rule facts: `docs/NOTES_JX.md` (renders cfd68-cfd72).

## Earlier settings (2026-12-17 morning): steady per-account choice + never-opposite link
The $15K book is 6 accounts: FundingPips x3, Funded Squad, TFW, Goat (Finotive is priced but not in it).
Source: `docs/PREREG_CFDBEST_20261217.md` Addendum A (each account's own setting, chosen on 2016-23 by the mean of its
3 worst years; re-run identical) and `docs/PREREG_HEDGE2_20261217.md` rule C (PASS, re-run identical): $15K book +
Z on 5 LucidFlex = $122,446 / $180,274 / $191,409 a year (2016-20 / 2021-23 / 2024-26), 0 opposite overlaps.
The older single setting (09:50, K 6) is kept below the table for reference only.

### What it does (one trade a day, New York time)
1. **OD mode** (`InpMode=0`): at the close of the signal bar it compares the price with the 09:30 open. Up -> buy; down -> sell.
   **ORB mode** (`InpMode=1`): range = the 09:30 bar up to the bar before `InpEntryHHMM`; it enters at the close of the
   first bar from `InpEntryHHMM` to 11:59 whose close is above the range (buy) or below it (sell). No breakout: no trade.
2. Stop = F x the median 09:30-15:55 range of the last 20 days. Target = K x stop.
3. Size: loses `InpRiskPct`% of the account size at the stop (capped by the account's leverage / free margin).
4. Closes anything still open after the 15:55 bar.
5. Writes every decision to `MQL5/Files/opening_drive_journal.csv`. Check it with
   `JOURNAL=... MODE=OD|ORB ENTRY=... F=... K=... RISK=... uv run python -m scripts.cfd_ea_journal_check`.

### Settings per account (inputs)
| Account | InpMode | InpEntryHHMM | InpK | InpF | InpM | InpRiskPct | InpEngineId |
|---|---|---|---|---|---|---|---|
| FundingPips 1 Step Flex 100K (x3) | 0 (OD) | 935 | 8 | 0.125 | 1 | 1.0 | cfd:fundingpips1 / 2 / 3 |
| Funded Squad 1 Step Lite 100K | 0 (OD) | 950 | 8 | 0.125 | 1 | 1.0 | cfd:fundedsquad1 |
| Finotive 2-Phase Pro 100K (optional, **not** in the $15K book) | 0 (OD) | 950 | 8 | 0.10 | 1 | 1.0 | cfd:finotive1 |
| TFW Rapid PRO 100K | 1 (ORB) | 1015 | 4 | 0.15 | 1 | 0.75 | cfd:tfw1 |
| Goat Premium 2-Step 100K | 1 (ORB) | 1015 | 3 | 0.15 | 1 | 1.0 | cfd:goat1 |

Notes from the official pages (unchanged): FundingPips: own EA allowed with proof of ownership, no VPN/VPS, copying between
your own accounts allowed, profit within 5 min of high-impact news may be deducted on Master, funded index leverage not
confirmed (1:5 cuts the book to $110,650 in 2024-26). Funded Squad: EAs allowed, 8% target, 3% daily, 7% static, on-demand
payouts. TFW: instant account, 1% max floating loss, first two payouts capped at $5K. Goat: $4,000 max daily profit on
funded, own EA only, no VPS; the smallest earner in the book (steady choice: 3-worst-year mean $2,244). Finotive:
floating-drawdown / notional / concentration limits not stated in numbers.

Other inputs: `InpAccountSize` = 100000, `InpFlatHHMM` = 1555, `InpOrbLastHHMM` = 1159, `InpMaxSpreadPts` = 6,
`InpServerUsDst` = true for GMT+2/+3 servers (check the "server offset" in the first journal line: it should be 420 or
480 minutes ahead of New York). Use a different `InpMagic` per chart.

### Never-opposite link (Z at Lucid + the CFD accounts on one PC)
Lucid bans opposite positions across a trader's accounts and firms, whatever the reason. All bots on the PC share one
folder, and the rule is: **the CFD side goes first, and nothing is ever held opposite another account.**
- Every MT5 chart: `InpLinkOn` = true, `InpLinkFolder` = `lc_positions`, `InpEngineId` as in the table (unique per account).
  The folder is MT5's common folder, `%APPDATA%\MetaQuotes\Terminal\Common\Files\lc_positions`, so every terminal sees it.
- Z bridge (each Lucid account): set `BRIDGE_POSLINK_DIR` to the same folder, written out in full, e.g.
  `C:\Users\<you>\AppData\Roaming\MetaQuotes\Terminal\Common\Files\lc_positions`.
- What happens:
  1. A CFD bot does not enter if any other account holds (or has just claimed) the opposite side.
  2. Before entering it writes a claim and waits 2 s (10 s when a Z order rests on the opposite side), then re-reads.
     Two CFD claims at once: the earlier one wins.
  3. Z does not place an order opposite a CFD position/claim; it cancels its resting order when a CFD claim appears
     (and does not re-place it); if its order filled first, it publishes "open" and the CFD bot backs off.
  4. Safety net: if a CFD position opens opposite a filled Z position anyway, Z closes its own position at once.
  5. A file nobody can read means "do not enter" on both sides. Rows expire at 16:00 New York, so a crashed bot
     cannot block the next day.
- Cost (modelled in HEDGE2): ~120 Z orders cancelled a year, 2-3 CFD entries skipped for an open Z position,
  ~12 CFD entries skipped for another CFD account. Not modelled: the 2-10 s claim delay at entry, Z's ~5 s reaction time.
- Tested: `tests/test_poslink.py` (Python side). EA compiled 0 errors, 0 warnings (`docs/jx_runs/mt5_compile.txt`);
  the EA side is checked on the demo (step 1 below: run two charts on one demo with opposite settings and read both journals).

### Old single setting (reference only)
09:50 OD (09:35 for TFW), K 6 (4 TFW), F 0.125, M 1 (1.5 Goat, 09:45), risk 1% (0.75% TFW): $140,709/yr in 2024-26.

## Fast checks on the firm's own prices (an afternoon instead of weeks)
Do these in the MT5 demo terminal of the firm (FundingPips trial) or any broker with US100:
1. **Export the price history (5-10 minutes).** Copy `mt5/ExportM1.mq5` into `MQL5\Scripts`, compile it in MetaEditor
   (F7), open a US100 chart, drag the script onto it, press OK. It writes
   `%APPDATA%\MetaQuotes\Terminal\Common\Files\<SYMBOL>_m1.csv` (every 1-minute bar plus the broker's spread). Zip it and
   send it. I convert it (`scripts/mt5_m1_to_parquet.py`) and run the whole book on it (`VMODE=steady`,
   `docs/PREREG_CFDVERIFY_20261217.md` Addendum C): the answer to "does it hold on CFD prices" within the hour.
2. **Strategy Tester (about 1 hour).** View > Strategy Tester. Expert: OpeningDriveScaled; symbol US100; period M1;
   dates 2024.01.01 to today; model "Every tick based on real ticks" (or "1 minute OHLC" if the broker has no ticks);
   deposit 100000; inputs as in the table above, plus `InpServerGmtOffsetMin` = 120 (the server's winter offset; GMT+2/+3
   servers) and `InpLinkOn` = false. One run per account setting (3 settings: OD 935 K8, OD 950 K8, ORB 1015 K3/K4).
   Send the report (right-click > Report > HTML) and the journal from
   `MQL5\Tester\Agent-*\MQL5\Files\opening_drive_journal.csv`. This checks the bot itself on the broker's prices and
   fills, not only the rule.
3. Then the forward demo below can be shorter: 1 week signals only, then 1-2 weeks trading (with the link and Z's bridge
   in dry-run), mainly to check timing, restarts and the link on a live clock.

## Before any purchase (in order)
1. Demo: any MT5 demo with US100 (or the FundingPips free trial). Run with `InpTradeEnabled=false` for 1 week (signals
   only), then `true` for 2-4 weeks. Run the journal checker each week: every row must follow the rule, and direction
   should match NQ on ~97%+ of days.
2. Compare the demo fills with the backtest: average slippage at entry and at the stop (the model assumes 1.5 points round trip).
3. Keep it on your own PC (no VPS at FundingPips or Goat). The PC must be on from 09:30 to 16:00 New York
   (22:30-05:00 Malaysia time from November to March, 21:30-04:00 from March to November).
4. Proof of ownership: keep `mt5/OpeningDriveScaled.mq5` and the repo history; FundingPips and Goat may ask for source code.
5. Only then buy, smallest first (one FundingPips 1 Step Flex 100K), and add accounts only after the first payout.
