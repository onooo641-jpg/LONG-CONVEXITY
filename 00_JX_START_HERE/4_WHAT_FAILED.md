# What failed, and why (updated 2026-12-19)

This page is a short summary. Each idea has its own row in [`CANDIDATES.md`](../docs/CANDIDATES.md), which you can search by
number or name. What works is on [`DASHBOARD.md`](1_DASHBOARD.md).

## Strategies

| What | Result | Why |
|---|---|---|
| **W** (Jx's setting of the friend's strategy) | Withdrawn 7 Dec | 40% of W's trades open and close inside one 1-minute bar. Real NQ trades showed the target usually printed before the fill, so W's profit was overstated (FILLBAR). |
| Searches for a better Z or W setting (#865-#875, ZIDEAS, ZIDEAS2) | Fail | About 3,000 settings were tried. The winners collapsed under a 1-minute-late entry or harsher fills. |
| Z before 2021 (#869) | No edge in 2010-15 | Z's edge exists only from 2021 on. The forward log is the guard. |
| Jx's own session ORB streams | Pass only at FundedHero | Fail elsewhere because of consistency, activity or stacking rules (#822-#847). |
| CFD bot extras: trend-day filters (CFDTREND), break-even/trailing exits and other markets (CFDMORE) | Fail | Trend days can't be picked in advance. Cutting trend days short loses the big winners. S&P/Dow were worse than Nasdaq. |
| CFD levers, 19 Dec (CFDLEVER): withholding payouts until bigger, risk that follows the account's cushion, more risk after wins, an ORB second trade on the same account, higher challenge risk (except Funded Squad) | Fail | Each either lowered profit on real fills or needed much more cash. The ORB second trade doubled losing days. |
| More size after losses ("recover") | **Banned, not used** | It would add 11-29%, but Finotive's terms (§7.26) call "increasing volume after a loss" gambling, FunderPro and WSFunded ban martingale, and FundingPips asks for at most 1% risk per trade idea. |
| FundingPips 1-Step Labs (CFDLABS) | Fail | A 1% daily loss limit that counts open losses doesn't fit a strategy that loses about 80% of its trades. |

## Prop firms that are out

| Firm | Why |
|---|---|
| TFW Rapid PRO | The EA needs approval, and identical trades across accounts count as copy trading. |
| The Trading Pit (TTP) | Site is blocked in Malaysia. Z there was also over the cash bar. |
| DayTraders | Minimum-activity rule (#847). Z's profit there comes from Z, not the firm's rules (#857). |
| TradeDay | Loses with one account; passes only with 5 accounts. |
| Goat | The weakest CFD firm (about $4.7K/yr per account). Kept only as a filler in the book. |
| FuturesElite, Blue Guardian, Alpha Futures, MyFundedFutures, Tradeify, FundedNext Futures | Don't accept Malaysia. |
| Breakout, Trade The Pool, BrightFunded, E8, Legends, BluSky, Purdia, Phidias, NexGen | No API, ban bots, or Malaysia problems. |
| FFN, Bulenox, Traders Launch, Blueberry, Topstep Static and $3K Challenge, LucidDirect/LucidDaily as a second set | Lose, near zero, or blocked by stacking or account caps. |
| FTMO and other CFD firms **with Z** (#862) | Z doesn't fit CFD rules. *(Different from the CFD opening-drive bot, which passes: see the dashboard.)* |

## Non-prop (about 800 ideas)

The lesson from all of them: open-market edges get competed down to 5-15%/yr. Returns above 100%/yr on small capital
show up only where someone else pays, and those spots are gated (approval, KYC, Malaysia access) or fading.

| Area | Examples | Why it failed |
|---|---|---|
| DeFi yields | Stablecoin rotations, lending loops, Pendle PTs, Merkl, small pools, HLP/Gains vaults | Too low after risk, or doesn't last |
| Hedged crypto carry | Funding gaps across venues, basis, hedged staking | Execution costs eat it |
| Wick and new-listing trades | #389, #529 (look-ahead bug found), #397, #522 | Fading since 2025, with crash losses |
| Event trades | Index additions, Coinbase listings, buybacks, unlocks, SPACs, take-privates, reverse splits | Gone after realistic timing, or too few events |
| TradFi factors | Trend, carry, VIX roll, FX carry, option selling, risk parity | 5-15%/yr |
| Market making / quoting | NF40 Lighter, #820 UniswapX | Lost in live sessions; UniswapX profit relied on one quote source |
| Memecoins | #859 Pump.fun | No edge after fees; faster bots win |
| Subsidised schemes | Trading competitions, launchpads, broker bonuses, CEX launchpools | Tiny prize per person, short refund windows, or not allowed in Malaysia |
| Excluded by rule | Prediction markets (gambling law), rule evasion, geoblock bypass | Not pursued |

More detail on the non-prop ideas:
- [`HANDOFF_NONPROP.md`](../docs/HANDOFF_NONPROP.md)
- [`RADAR_RESULTS_SUMMARY.md`](../docs/RADAR_RESULTS_SUMMARY.md)
- [`NOTES_NONPROP.md`](../docs/NOTES_NONPROP.md)
