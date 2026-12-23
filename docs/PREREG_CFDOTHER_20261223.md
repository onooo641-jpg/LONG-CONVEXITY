# CFDOTHER: other types of prop firm (Jx, 23 Dec 2026)

Question: does any crypto/perp, stock, options, first-loss or arcade firm pass with the CFD bot (OD575 f0.125 k8, unchanged)?
The 16 Dec crypto/stock test priced W and Z only; the CFD bot was never priced at these firms.

## Stage 0 (desk, official pages unless marked)
- First-loss / capital-backed: out. Losses come from Jx's own deposit, so the loss is no longer capped at a fee (reasoning, not a test).
- Stocks (Trade The Pool): out. Automation is a revocable beta; stocks only, no Nasdaq-100 index.
- Options (Vanquish): out. Long single-leg options only, own platform; the bot's rule does not map. Automation unread.
- HyroTrader (Bybit), Breakout/Kraken Prop (no API), Velotrade (0.02% per side + 4 bps = 10+ points round trip on a ~38-point stop): out.
- HFT-friendly, algo-friendly, drawdown type, A-/B-book are features, not firm types; already covered by the rules gate.
- Survivors: **Propr 1-Step Max, Vanta Classic, Crypto Fund Trader (MT5)**.

## Programs (official pages saved 16-23 Dec)
| program | fee | rules | payout | sizing | base cost added (points round trip) |
|---|---|---|---|---|---|
| Propr Max 50K | $495 | 10% target, 3% daily, 5% static | on demand, full sweep, 80% | 8 (cap 40) | 0.5 (0.001%/fill) |
| Vanta Classic 100K 100/0 | $1,099 | 10%, 3% daily, 5% static | weekly, equity not reduced, 100% | 8 (cap 8) | 0 fee; order-book spread |
| Vanta Classic 100K 60/40 | $549 | same | 60% | 8 | same |
| CFT 1-Phase Pro 100K | $689 | 12%, 3%, 5% static | every 7 traded days, 80% | 8 (cap 100) | 2.5 (0.005%/side) |
| CFT 2-Phase 100K | $660 (16 Dec) | 8% + 5%, 5% daily, 10% static | after 15 traded days, 80% | 8 | 2.5 |

Vanta promotion is automatic with no opt-out. Modelled worst case: at 3% profit on the scaled account it moves to Grow: fresh balance, 5% daily,
8% trailing from the closed-balance high that never locks, reward x1.3 on the Classic size, for ever (Pro is not credited). Breach = new fee.
CFT payout every 7 / 15 traded days is modelled as every 10 / 21 calendar days with min_days 7 / 15.

## Rule and decision times
Entry, stop, target, flat time: unchanged, known at 09:35 New York. Risk grid: challenge 0.5/0.75/1/1.5%, funded 0.5/0.75/1%; Propr also requests a
payout at 2/4/6% profit. **Choice = best mean of the 3 worst calendar years 2016-23** at base cost; 2024-26 is not looked at for choosing.
Engine: challenge and funded both charged; 2024-26 ticks with the bot quote rule, 2016-23 one-minute bars.

## Pass
2024-26 >= $10K/yr, $/yr / cash >= 2, 2016-20 >= 0, at base cost **and** at base + 2 points (Hyperliquid order-book spread and slippage are not measured
for Propr and Vanta). +5 points is context. Passing here is price only: Propr and Vanta also need a new bot connection and Malaysia/API checks.
Regression: FundingPips-type output must not change (engine edits are opt-in): FXIFY 200K 25,212.

## Results, first run (23 Dec): Propr Max and Crypto Fund Trader FAIL; Vanta fails the worst-case model
Propr $3,611/yr on $5,561 cash (1,930 at +2). CFT 1-Phase $6,576, 2-Phase $4,231 (both under $10K; 2016-20 negative). Vanta 100/0 $29,657 on $19,782 (1.5x), 60/40
$19,949 on $9,882 (2.0x; 1.4x at +2). `docs/jx_runs/cfdother_20261223.txt`. Vanta's worst case never credits the 3x Pro account; the opposite bound (straight to Pro,
`cfdotherv_20261223.txt`) gives $27K-$76K, so the answer depends on modelling Grow and Pro properly. Hence the addendum.

## Addendum A (written before its run): Vanta Classic -> Grow -> Pro, official rules (pro, rules, terms-of-service pages read 23 Dec)
- Classic as above. Promotion at 3% profit on the scaled account (3x size), the earliest and smallest track. Outstanding reward is paid first.
- **Grow**: 5% daily, 8% below the closed-balance high, never locks. Weekly reward = % return x Classic size x split x 1.3; equity not reduced; profit paid once.
- **Grow -> Pro** checked after each day with data up to that day: >= 90 days, return >= 6%, days capped at 1.5% also sum to >= 6%, no capped day over 20% of that sum,
  Calmar (annualised return / largest intraday drop below the closed high) >= 1.75.
- **Pro**: fresh start, 3x size, same limits, weekly reward x split only while Calmar >= 1.75, else deferred; unpaid reward is counted as lost on a breach.
- Breach in Grow or Pro: new Classic fee; after passing it, straight back to the same stage (official).
- Costs in points round trip added to the engine's 2: (Classic, Grow/Pro) = (2,4), (3,5), (5,8). The first off-hours Hyperliquid book sample (23 Dec 03:04 UTC) shows about 4.1
  for $500K and 5.7 for $1M round trip, i.e. about (2,4). **The verdict uses the case that covers the median cost measured 09:33-09:45 New York at
  $500K (Classic) and $1M (Grow/Pro)**, sample due 23 Dec 14:20-15:00 UTC.
- Grid: challenge 0.5/0.75/1/1.5%, Classic 0.5/0.75/1%, Grow/Pro 0.35/0.5/0.75% of that account's size. Choice = best mean of the 3 worst years 2016-23 at (2,4), 60/40 plan.
  60/40 ($549) and 100/0 ($1,099) use the same cell. Pass bar unchanged. A pass still needs the contractor agreement (payout terms), the API route and KYC read.
