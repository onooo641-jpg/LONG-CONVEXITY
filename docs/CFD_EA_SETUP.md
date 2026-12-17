# CFD bot: what it does, settings per account, and the steps before money

Bot: `mt5/OpeningDriveScaled.mq5` (MetaTrader 5). Compiles with MetaTrader's own compiler: 0 errors, 0 warnings
(`docs/jx_runs/mt5_compile.txt`). Rule tested in `docs/PREREG_CFDSCALE_20261217.md` (PASS) and re-priced on official firm
rules in `docs/PREREG_CFDVERIFY_20261217.md` Addendum B.

## What it does (one trade a day, New York time)
1. At the close of the signal bar (09:50, or 09:35 for TFW), it compares the price with the 09:30 open. Up -> buy; down -> sell.
2. Stop = 0.125 x the median 09:30-15:55 range of the last 20 days (about 30-45 US100 points in late 2026). Target = 6 x stop (4 for TFW).
3. Size: loses 1% of the account size at the stop (0.75% for TFW).
4. Closes anything still open after the 15:55 bar.
5. Writes every decision to `MQL5/Files/opening_drive_journal.csv`. Check it with
   `JOURNAL=... uv run python -m scripts.cfd_ea_journal_check`.

## Settings per account (inputs)
| Account | InpEntryHHMM | InpK | InpF | InpM | InpRiskPct | Notes from the official pages |
|---|---|---|---|---|---|---|
| FundingPips 1 Step Flex 100K (x3) | 950 | 6 | 0.125 | 1 | 1.0 | Own EA allowed with proof of ownership; VPN/VPS not allowed; same IP region; copying between your own accounts allowed; $400K max allocation; Master: profit from trades opened/closed within 5 min of high-impact news may be deducted; index leverage on Master not confirmed (1:5 assumed in the quoted figure) |
| Funded Squad 1 Step Lite 100K | 950 | 6 | 0.125 | 1 | 1.0 | EAs allowed (official table); 8% target, 3% daily, 7% static, on-demand payouts |
| TFW Rapid PRO 100K | 935 | 4 | 0.125 | 1 | 0.75 | Instant account; 1% max floating loss; payouts capped $5K for the first two |
| Goat Premium 2-Step 100K | 945 | 6 | 0.125 | 1.5 | 1.0 | **Leave out**: $4,000 max daily profit on funded cuts it to ~$5K/yr; own EA only; no VPS |
| Finotive 2-Phase Pro 100K | 950 | 6 | 0.125 | 1 | 1.0 | Flagged: floating-drawdown / notional / concentration limits not stated in numbers |

Other inputs: `InpAccountSize` = 100000, `InpFlatHHMM` = 1555, `InpMaxSpreadPts` = 6, `InpServerUsDst` = true for
GMT+2/+3 servers (check the "server offset" in the first journal line: it should be 420 or 480 minutes ahead of New York).
Use a different `InpMagic` per chart.

## Before any purchase (in order)
1. Demo: any MT5 demo with US100 (or the FundingPips free trial). Run with `InpTradeEnabled=false` for 1 week (signals
   only), then `true` for 2-4 weeks. Run the journal checker each week: every row must follow the rule, and direction
   should match NQ on ~97%+ of days.
2. Compare the demo fills with the backtest: average slippage at entry and at the stop (the model assumes 1.5 points round trip).
3. Keep it on your own PC (no VPS at FundingPips or Goat). The PC must be on from 09:30 to 16:00 New York
   (22:30-05:00 Malaysia time from November to March, 21:30-04:00 from March to November).
4. Proof of ownership: keep `mt5/OpeningDriveScaled.mq5` and the repo history; FundingPips and Goat may ask for source code.
5. Only then buy, smallest first (one FundingPips 1 Step Flex 100K), and add accounts only after the first payout.
