# PERPBOOK: a proper second try at crypto / perpetual prop firms (Jx: "maybe it's because of you doing it sloppily", 23 Dec 2026)

Fair criticism. CFDOTHER2 and OTHERTYPES (1) traded one idea on one or two coins at a time, (2) froze the settings on 2018-23 although the ETH effect then faded, (3) never adapted to best-day rules, (4) used only BTC and ETH.

## Data
Binance spot 5-minute bars 2017/18..2026-10 (public S3, git-ignored): BTC ETH SOL BNB XRP DOGE ADA LINK AVAX LTC = the largest non-stable coins at the end of 2023 that perp firms list, fixed before the 2024-26 test (choosing them helps the early years, so 2021-23 is weaker evidence).
Nasdaq (NQ bars) only for firms with an index perp.

## Rules traded (each rule is applied to ALL coins at once, equal risk per coin; signal at a closed bar, entry at its close)
- DRIVE: move from an anchor (00, 08, 13:30, 16 UTC) over 30 / 60 / 120 / 240 minutes, follow or fade.
- BIG: at 00, 08, 16 UTC, if the last 8 or 24 h move exceeds 0.75 / 1.25 x the 20-day median daily range, follow or fade.
- RANK: at 00 UTC rank coins by the last 1 / 3 / 7 / 28 days' return; long the top 3, short the bottom 3, or the reverse.
- TREND: at 00 UTC sign of close against the close 10 / 20 / 60 days before, follow.
- NQ: 09:30 drive of 5 / 15 / 60 minutes (follow).
Stops 0.2 / 0.35 / 0.7 x median daily range, targets 2 / 5 / 20 x stop, exits after 8 h or 24 h (RANK, TREND: 24 h or 72 h).

## Walk-forward (all inputs known when used)
For each test year 2021..2026: choose on the previous 3 calendar years only, per program: best single rule per family (DRIVE, BIG, RANK, TREND, NQ if available), then the best book among each family alone, all pairs, and all together (equal risk), with total risk per trade slot, daily profit cap and payout buffer from the grid. The account runs continuously through 2024-01..2026-10; the settings change on 1 January.
Risk per coin trade: 0.1 / 0.2 / 0.4 / 0.7% of the account; daily profit cap none / 1% / 2% (positions closed at the hourly mark, no new profit that day; only books whose trades end within 24 h).
Score: $/yr x min(1, ratio / 2), as before.

## Programs and exact rules (sources in OTHERTYPES, CFDOTHER, CFDOTHER2)
E8 One dd6 / dd10 / dd14, E8 Pro, E8 Classic 50K; Velotrade 2-Step and 1-Step (5 days >= 0.8% per phase and payout, first two payouts <= 20 x fee, 14 days then weekly); Propr Classic 1-Step, Pro, Turbo; Crypto Fund Trader 2-Phase and 1-Phase Pro; HyroTrader 2-Step 200K (payout <= 5% per request, one challenge day counts at most 40% of the target); DojiFunded 2-Step.
Costs per round trip as used there plus 2 bp extra for coins other than BTC and ETH; holding 3 bp of notional a day. Equity marked hourly; the worst price of every open coin inside the hour is summed (pessimistic). Leverage: BTC/ETH per firm, other coins 2x; positions above it are cut.
New account after a breach: open positions are re-entered at cost.

## Pass (per program): stage 2 only, nothing is told to Jx as a pass before a separate 5-minute replay
C1 2024-26 >= $10K/yr and >= 2x cash; C2 2021-23 walk-forward >= 0; C3 2024-26 > 0 at 2x cost; C4 the median of training on 2, 3 and 4 years >= $10K; C5 beats random directions (same signals, 100 runs) at the 95th percentile.
About 14 programs are tried, so one lone pass is weak evidence.

Details fixed before the first run: the NQ leg risks 3 x a coin's risk (one market against ten coins). Book weights 1 / number of families. The "payout buffer" grid 2 / 4 / 6% is the buffer left in E8 One and the profit level at which on-demand firms are asked. Phase targets, floors and payouts are judged at the end of each UTC day; losses every hour.

## Result, first run (23 Dec): 0 of 14 programs pass C1-C4
Closest: Velotrade 2-Step $16,127/yr on $11,535 (1.4x; $12-16K whichever of 2/3/4 years it trains on), CFT 2-Phase $17,273 on $11,880 (2021-23 negative), HyroTrader $13,343 on $7,752 (2021-23 negative, training window decides). `docs/jx_runs/perpbook_20261223.txt`.

## Addendum A (written before its run; 2024-26 of the first run has been seen)
Omission: one risk was used for both stages, while every CFD test chose challenge and funded risk separately, and no daily loss stop was offered. Added for all 14 programs, chosen in the same training years: challenge risk x funded risk (4 x 4), and a daily stop at -1.5% or none (hourly mark, books that end within 24 h). Everything else, including the bar C1-C5, unchanged. This is the last refinement of this search.
Two checks that cannot create a pass:
- Bound: the same chosen books with the worst price inside the hour ignored. If a program fails even so, the pessimistic hourly sum is not the reason.
- Engine check: Velotrade 2-Step on ETH alone with the settings of `scripts/velotrade_eth_20261223.py`, against that 5-minute replay.

## Result, Addendum A (23 Dec): 0 of 14 pass
Separate risks and the daily stop change little (Velotrade 2-Step picks the same book: $16,127 on $11,535). Ignoring the intra-hour worst price does not create a pass either (Velotrade 2-Step $17,134 on $9,997). Engine check on ETH alone: the book engine is GENEROUS, not strict (2024-26 $21,160 against $10,270 in the separate 5-minute replay; 2018-23 close), so failing here is not an engine artefact.

## Addendum B (written before its run): Velotrade 2-Step, ten coins, separate 5-minute replay with its exact rules
Why: the only program positive in every window. Its settings are frozen from the walk-forward: at 01:00 UTC fade each coin's 00:00-01:00 move, stop 0.7 x 20-day median range, target 2 x stop (2024, 2025) / 20 x (2026), out after 24 h, 0.4% risk per coin in both stages.
Rules as in OTHERTYPES C (day starts 00:30 UTC, daily limit 5% from the higher of balance and equity, 10% static, 5 days >= 0.8% per phase and payout, 14 days then weekly, first two payouts <= 20 x fee, taker + slippage 4 bp a side, +1 bp a side for coins other than BTC/ETH, funding 3 bp a day). All open coins are valued at their worst price of the same 5-minute bar.
Verdict at the list fee $769 with C1 (>= $10K, >= 2x cash), C3 (2x cost > 0) and C5 (random directions, 200 runs, 95%). The firm's own 20% code ($615) is reported; if only that passes it is "conditional", not a pass. Settings were chosen without 2024-26 data for 2024, but this firm was singled out after seeing 2024-26.

## Result, Addendum B (23 Dec): FAIL (C1), and the profit is one year
List $769: $18,436/yr on $12,304 (1.5x), 27 accounts, 10 payouts, 2x cost $4,514, random directions beaten 200 of 200 (median -$4,086). Own 20% code $615: $18,594 on $9,840 (1.9x).
Diagnostics run afterwards (cannot create a pass): over 18 start months the ratio is 1.3 at the median and never reaches 2; $/yr $4.5-23.4K. Book R per day after costs: 2024 -0.01, **2025 +0.63 (t 2.0)**, 2026 -0.31, unseen November 2026 +0.16 (33 days, t 0.2). The whole gain is 2025. Not worth a paper record ahead of the CFD accounts.
Perp / crypto firms are now closed for this data: 1,260 rules, 14 programs, 10 coins plus Nasdaq, walk-forward.
