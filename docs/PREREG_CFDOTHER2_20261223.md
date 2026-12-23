# CFDOTHER2: search for a strategy built for the other prop-firm types (Jx, 23 Dec 2026)

Jx: "you didn't try good enough like the first time I mentioned cfd". Correct: CFDOTHER only ran the existing bot. The CFD firms also passed only after a search.

## Why something may exist (arithmetic, before any run)
For a trade with no edge and no cost, a static-floor account is worth split x D once funded (D = loss limit), and passes with probability D/(D+target).
Value per fee before costs: Propr Classic 1-Step 100K 0.8 x 6,000 x 6/16 = $1,800 vs $999; Turbo 0.8 x 3,000 x 3/12 = $600 vs $450; Max 50K 0.8 x 2,500 x 1/3 = $667 vs $495;
CFT 2-Phase 0.8 x 10,000 x 10/18 x 10/15 = $2,963 vs $660; CFT Pro 0.8 x 5,000 x 5/17 = $1,176 vs $689.
The existing bot's stop is ~0.15% of price, so 4-5 points of cost eat ~11% of every trade's risk. These firms allow overnight and weekend holds, so wider stops
(0.5-3% of price) cut the cost share to ~1%. That is what is searched here.

## Data
NQ and ES 1-minute futures to 5-minute bars, back-adjusted at each quarterly roll (jump at 00:00 UTC, days 6-22); BTC and ETH 5-minute spot bars (Binance public archive).
Gold if the free download completes. Warm-up from 2015-06 (crypto 2017-08). Choice years 2016-23 (crypto 2018-23). Test 2024-01..2026-10-28.

## Strategies (every input known at the entry bar's close; entry at that close; one position at a time per account)
- 21 signals x follow/fade: DRIVE (move from the anchor to 5/15/30/60/120 minutes after it; anchors NY 09:30 and NY 18:00; crypto 00:00 UTC), BREAK (5-minute close beyond the
  prior 0.5/1/3/5/10/20-day high/low, any hour), MOM (at 09:35 NY: sign of the 1/5/20/60-day change), LONG (every day at 09:35 NY; its fade is short).
- Stop f x median 24h range of the previous 20 days, f = .1 .2 .35 .5 .75 1 1.5. Target k x stop, k = 1 2 3 5 8 20. Longest hold 6.5h, 1, 3, 10, 30 days.
- Stop before target when both are in one bar; a bar that opens beyond the stop fills at its open.
- = 8,820 settings per market. Challenge risk .5/1/1.5% x funded risk .5/1/1.5% (never above 1.5%: Propr bans repeated maximum-risk bets; CFT bans all-in trading).

## Programs (official pages; assumptions marked)
Propr Max 50K $495 (10/3/5 static), Classic 1-Step 100K $999 (10/3/6), Turbo 100K $450 (9/3/3), Pro 100K $699 (12/3/5), Classic 2-Step 100K $749 (5 then 10, 5% daily,
8% trailing equity high, locks at start); 80%, on demand, full sweep; payout requested at 2% or 5% profit. Pass on equity touch (official).
CFT 2-Phase 100K $660 (8 then 5, 5% daily, 10% static; every 30 days), CFT 1-Phase Pro 100K $689 (12/3/5; every 10 days after 7 traded days; or 30 days).
CFT bot permission: its FAQ bans only HFT, tick-scalping and arbitrage bots; an older third-party note says trade managers only -> "risk".
Vanta is left to Addendum A of CFDOTHER unless this search shows a market where it matters.

## Costs (round trip, of notional) and leverage
Index: Propr Max 2.5 bp, other Propr 11 bp (standard taker fee on this market unread, assumed 4.5 bp a side), CFT 2.5 bp. Crypto: Propr 10.5 bp, CFT 7.5 bp. Gold: Max and CFT 2.5 bp, other
Propr 11 bp. Holding: 3 bp of notional a day, both directions. Leverage: Max 40 index / 20 gold / 10 crypto; other Propr 10 / 8 / 10; CFT 20.

## Choice and pass
Per program x market: setting + risks with the best mean of the 3 worst choice years (fresh account every year). Then 2024-26, not used for the choice:
C1 $/yr >= $10K, $/yr / cash >= 2; C2 all choice years pooled (2016-20, 2021-23) >= 0; C3 still > 0 at double cost; C4 the **median of the 20 best choice-period
settings** also makes >= $10K/yr in 2024-26 (one lucky cell is not a pass). Context: same-entry coin flip (200 runs).
A pass here goes to Stage 2: a separately written replay on 1-minute bars, then the rules gate. No program is called PASS to Jx before Stage 2.

## Amendment 1 (after the first NQ run, before any other market)
The "3 worst fresh calendar years" score is degenerate here: a setting that hardly trades loses only one fee a year and wins the ranking (Propr Classic chose 2 accounts in
three years, score -$1,000). New score: **the smaller of the two continuous $/yr figures, 2016-20 and 2021-23**. All else unchanged. The degenerate cells' 2024-26 figures were seen;
the new choice still uses only 2016-23. First run kept: `docs/jx_runs/cfdother2_NQ_20261223_v1.txt`.

## Amendment 2 (after seeing the first four markets, `docs/jx_runs/cfdother2_{NQ,ES,BTC,ETH}_20261223.txt`)
All 28 cells failed. The ETH Propr cells earn $32-48K/yr in 2024-26 but at $/yr / cash 0.9-1.3 with ~85 accounts a year: the score ignored cash. Changes:
- Score = smaller of the two choice windows of $/yr x min(1, ($/yr / cash) / 2), the pass bar itself.
- Drive anchors 08:00 and 16:00 UTC (perp funding times) for crypto, and a 240-minute drive. New market PAIR: the same drive signal on BTC and ETH together, half risk each,
  worst losses added, holds up to 3 days. New program: Vanta 60/40 100K (crypto cost 3 bp a side + 1.5 bp spread, leverage 10; Grow model of CFDOTHER, Pro not credited).
- **Limit on the evidence:** 2024-26 results of related ETH cells have now been seen, so a 2024-26 pass on crypto is weaker proof than planned. A Stage 1 pass must also hold in
  2024, 2025 and 2026 separately at Stage 2 (each year's $/yr reported, 2 of 3 positive) and on forward days after 28 Oct 2026 (Binance data to 30 Nov) with positive mean net R.

## Addendum B (written before its run): two trades a day in one account, and a gold pilot
- **COMBO**: one Nasdaq trade (DRIVE0930 +5/15/30/60, follow, f .1/.2/.35, k 5/8/20, flat after 6.5h) and one crypto trade (fade of the first 30/60/120 minutes after 00:00 UTC,
  f .1/.2/.35/.5, k 5/8/20, flat after 11h, so the two never overlap) on ETH or on BTC+ETH at half risk each. 36 x 36 x 2 = 2,592 combinations x the risk cells. Each trade
  pays its own market's cost and leverage cap. Same score, windows (choice 2018-23) and pass rule. Nothing about 2024-26 enters the choice.
- **Gold pilot**: Dukascopy rate-limits this machine (HTTP 429), so the download was stopped. Pilot on Binance PAXGUSDT (gold token, from 2020-09), kill-only: gold is dropped if no
  program's top-20 median reaches $5K/yr in 2024-26; otherwise real gold bars are fetched and the search is repeated on them.

## Results (23 Dec): no program passes Stage 1 on any market; the control passes
- About 68,000 market x strategy settings (NQ, ES, BTC, ETH, BTC+ETH pair, PAXG gold pilot, NQ+crypto combos), each with 9-18 risk cells, x 7-8 programs. 0 passes.
- Best 2024-26 $/yr among chosen settings: ETH at Propr Pro $48,202 (cash $37,047, 1.3x, ~88 accounts a year) and Propr Classic $32,042 (cash $34,965, 0.9x). Fail on cash, and the
  account count is close to Propr's ban on repeated maximum-risk purchases. Closest on ratio: BTC MOM20 at Propr Pro $13,008 on $7,689 (1.7x), but its top-20 median is -$538 (one lucky cell).
- Real effect found: fading the first 30-120 minutes after 00:00 UTC on ETH and BTC is positive gross in most years 2018-26 (ETH +60 min: t = 5.9 over 3,333 days, ~0.15 R before cost at
  a 1.9% stop) but taker fees leave +0.025 R in 2024-26. Not enough for these rules.
- **Positive control** (`scripts/cfdother2ctl_20261223.py`): the same search on CFD programs passes Finotive 1-Phase ($42,925, 3.7x), 1-Phase Pro ($38,684, 3.0x) and Venus ($55,697, 11.3x);
  FundingPips' chosen cell fails (C1, C3) though its top-20 median is $12,310. So the search can find passes; the difference is the rule shape: those firms' loss limit is 75-190% of
  the target, the perp firms' is 33-60% (CFT 2-Phase 77% over two phases, with higher cost and monthly payouts).
- Gold: pilot only (PAXG). Its best program (Vanta) has a top-20 median of $6,118, above the $5K kill line but under the $10K bar. Real gold bars were not fetched (source rate limit; no
  workaround), so gold is **not fully tested**.
- Lead, not a result: in the control, a 10:30 New York entry held up to 3 days beats the current bot's figure at Finotive and Venus on this simpler engine (no ticks, no floating-loss strike).
  Needs its own pre-registration on the main engine and a check of the firms' overnight rules.
