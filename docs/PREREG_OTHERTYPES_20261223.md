# OTHERTYPES: firm types other than CFD and futures (Jx: "I meant other types of firms", 23 Dec 2026)

## A. Perpetuals firms with bots allowed, never tested with a strategy search
Velotrade was only priced with W at 1.5 points of cost (16 Dec); its own page says 0.02% per side on indices and 0.03% on crypto, no spread markup. DojiFunded and TradoVault were never read.
| Program (100K unless stated) | Fee | Targets | Max / daily | Split, payout | Cost per round trip index / crypto | Source |
|---|---|---|---|---|---|---|
| Velotrade 2-Step | $769 | 10% + 5% | 10% static / 5% | 80%, 14 days, 5 days traded | 4 bp / 6 bp | own llms.txt (9 Dec) |
| Velotrade 1-Step | $1,075 | 10% | 7% / 4% | same | same | own |
| Velotrade PRO 200K | $1,114 | 10% | 3% / 3% | same | same | own |
| DojiFunded 2-Step Classic | $805 | 10% + 5% | 8% / 5% | 80%, on demand | 5.3 bp (Ostium) / 12 bp (GMX) | own price page via search; rules via reviews |
| DojiFunded 1-Step | $899 | 10% | 6% / 3% | same | same | same |
| TradoVault 2-Step | $700 assumed | 8% + 5% | 8% / 5% | 70%, 7 days, 5 days traded | 2.5 / 10 bp assumed | own pages via search |
| TradoVault 1-Step | $700 assumed | 10% | 6% / 3% | same | same | same |
Leverage 20 index / 10 crypto (optimistic where unread). Not modelled, all of which would only lower the result: Velotrade's 20x-fee cap on the first two payouts, 0.5% qualifying days. So this is kill-only.
Search, markets (NQ, ES, BTC, ETH, BTC+ETH), choice on 2016/18-2023 and pass bar C1-C4 exactly as CFDOTHER2. A pass goes to Stage 2 (separate 1-minute replay).

## B. Seed-allocation programmes
- Axi Select: OUT. AxiTrader is on the Securities Commission Malaysia alert list (2 Aug 2024); needs own live deposit up to $20,000.
- Darwinex Zero: monthly fee (about EUR 38), no loss limit to buy cheaply, 15% of profit on notional EUR 30,000 allocations (up to 375,000) lasting 3 months; risk normalised to 3.25-6.5% monthly VaR. Estimate: bot's monthly returns 2016-26 scaled to 6.5% VaR, 15% of high-water profit on (i) 3 stacked minimum allocations every month, (ii) EUR 375,000 x 3 as an upper bound. Pass bar $10K/yr on (i); (ii) is context.

Known when: every entry uses the close of the signal bar; allocation size is fixed in advance.

## Results A and B (23 Dec)
NQ, ES, BTC, ETH, BTC+ETH: 0 of 35 firm x market cells pass C1-C4. Nearest: **Velotrade 2-Step on ETH** (fade the 00:00-01:00 UTC move, stop 0.2 x daily range, target 20 x stop, held at most 1 day): 2024-26 $15,472/yr on $9,228 (1.7x, bar 2x), 2x cost $7,097, top-20 median $14,656; 1-Step $21,470 on $17,200 (1.2x). Darwinex Zero EUR 0.3-1.3K/yr on minimum allocations: FAIL.

## Addendum C (written before running): Velotrade x ETH with the exact rules, separate replay
Stage 1 already failed the 2x bar, and its 2024-26 numbers have been seen, so this can only confirm or remove a "small candidate", not make a full pass.
Rules (velotrade.com pages saved 9-16 Dec; bestprops 2 Dec): ETH leverage 6x challenge / 5x funded; 0.03% a side + 1 bp slippage a side assumed; 0.03% of notional at each 00:30 UTC while open; daily loss 5% (2-Step) or 4% (1-Step) under the higher of balance and equity at 00:30 UTC, checked on live equity (bar extremes, stop assumed before target); floor 10% / 7% static on live equity; every phase needs 5 days closing >= 0.8% net; funded: first payout >= 14 days after the first funded trade and 5 such days, then weekly with 5 new days; whole balance paid at 80%, first two payouts capped at 20 x fee; balance resets, floor stays.
Known at each decision: 01:00 UTC entry uses 00:00-01:00 prices and the previous 20 days' ranges; payout uses the closed balance.
Choice on 2018-23 only (smaller of 2018-20 and 2021-23, scaled as before): stop 0.1 / 0.2 / 0.35, target 5 / 8 / 20, challenge risk 1 / 1.5 / 2%, funded risk 0.5 / 1 / 1.5%.
Small candidate = 2024-26 >= $10K/yr, >= 1x cash, positive at 2x cost, both older periods >= 0, and beating a same-entry coin flip at the 95th percentile (200 runs). Otherwise FAIL.

## Result C (23 Dec): FAIL
2-Step chosen cell 2024-26 $10,270/yr on $9,997 (2x cost -$2,331, coin flip beaten 82%); 1-Step $13,400 on $13,975 (2x cost $760, flip 86%). The Stage 1 cells drop to $1,085 / $3,793 once the 0.8% qualifying days and payout caps are in. 2018-23 was far stronger ($47-54K/yr), so the ETH effect has faded.

## Addendum D (written before running): HyroTrader after its October relaunch, E8 One perps
- **HyroTrader Two-Step 200K** $969 (fee back with the first payout, not credited), 10% + 5%, 5% daily / 10% static, 80%; own bots allowed; now also on BloFin and its own platform (was out because Bybit-only). Taker 0.055% a side + 1 bp slippage a side = 13 bp. Leverage 10 assumed (not binding).
  Not modelled, both lower the result: each payout counts at most 5% of the balance; no day may count above 40% of the target in the challenge. Payout every 14 days assumed.
- **E8 One perps 100K**, drawdown 10% / target 15% and drawdown 14% / target 21%, trailing on closed profit and locked at the start, 4% daily, 80%, on demand; $488 (price of the 4% plan; the wider ones cost more). Taker 0.009% a side + 1 bp slippage a side on the index = 3.8 bp; crypto 6 bp assumed. Best day 40% not modelled. Index leverage 20 assumed, crypto 15.
Same search, choice windows and pass bar C1-C4; kill-only. HyroTrader has no index, so only BTC, ETH and the pair count for it.
Also at the desk: MyFundedCapital OUT (own terminal, no trading API, EAs only by agreement); PropW OUT (1:5 leverage, API unread, published complaint of a Malaysian account frozen at $6K profit); Thaurus Guru, Maven, Sure Leverage Pay Later OUT (bots banned); FTUK Flex OUT (earlier read: no bots; terms conflict);
BrightFunded free $1K: one per person, 10% target on $1,000, so at most about $100 a payout: too small. Free monthly competitions (FundedNext, Goat, FundedFast, OneStopProp): prizes to the top 10-20 of thousands; no edge measured, not a business.

## Result D (23 Dec)
HyroTrader fails everywhere (best ETH $3,114/yr). **E8 One perps passes stage 1 on ETH (10% drawdown: $18,675 on $3,904) and on BTC+ETH (10%: $14,069 on $3,416; 14%: $19,852 on $2,440)** with assumed price, cost and simplified payout rules. Stage 1 is not a pass.

## Addendum E (written before running): E8 perps, exact rules, second replay
Read since (E8 help pages saved in data/public, plus search extracts of help.e8markets.com and the configurator): Malaysia is not on the restricted list for Classic + Perpetuals; own EAs allowed ("one strategy per user"); the E8 Terminal gives API keys and an MCP server (third-party reviews); fee 0.03% a side crypto, 0.005% a side indices; BTC, ETH and indices 1:15.
| Program 100K | Fee (list; 50% promo running) | Target | Drawdown | Daily | Payout |
|---|---|---|---|---|---|
| One dd6 | $488 | 9% | 6%, rises with highest closed balance, stops at start | 4% of start below day-start balance | on demand; best day <= 40% of the profit since the last payout; amount > half the daily limit; 80%; **the loss level does not move back after a payout**, so a buffer must stay |
| One dd10 / dd14 | $680 / $870 (scaled from the $5K price list $48 / $68 / $87) | 15% / 21% | 10% / 14% same type | 6.6% / 9.2% | same |
| Pro | $488 | 8% | 8% static; to the start after the first payout | 2.5% | only 2% profit per day counts (both stages); half of the profit once >= 1%; 80% |
| Classic v2 50K | $405 | 8% | 5% static, never moves | 2% | full profit from $100, daily; 80% |
Costs: crypto 0.06% + 2 bp slippage = 8 bp round trip; Nasdaq perp 1 bp + 2 bp = 3 bp; funding 3 bp of notional per day held, always paid. Worst open loss of a trade is checked against both the day's limit (from the lower of day-start and entry balance) and the loss level. Days = UTC.
Search: DRIVE signals (all anchors and lengths of CFDOTHER2), both directions, stop 0.1 / 0.2 / 0.35 x daily range, targets 3 / 5 / 8 / 20, held to 6.5 h or 1 day; risk 0.5 / 1 / 1.5% per trade each stage (their policy may impose 1%); buffer kept after a payout 2 / 4 / 6%.
Markets ETH, BTC, BTC+ETH, NQ. Choice on 2018-20 and 2021-23 (NQ 2016-20) by the same score; **pass bar C1-C4 unchanged** plus C5: beats a same-entry coin flip at the 95th percentile (200 runs), plus C6: still >= $10K/yr with risk capped at 1%.
Known when: entries use closed bars; payout uses the closed balance after a trade. 2024-26 results of related ETH cells were seen in stage 1, so a pass here still needs a forward record.

## Result E (23 Dec): FAIL, 0 of 20 E8 plan x market cells
Best 2024-26: One dd14 ETH $12,994 on $31,320 (one payout); Classic 50K ETH $9,832 on $5,554, 2x cost -$2,287; Classic 50K NQ $5,410 on $3,251. Stage 1's passes came from ignoring the best-day rule and resetting the loss level after payouts.
Implementation error found after the first ETH run and fixed before the other markets: the coin-flip context mirrored outcomes (losers became +1R, winners -1R), which gave impossible medians near $40K. It now walks the same signals with random direction. The C1-C4 and C6 figures did not change.
