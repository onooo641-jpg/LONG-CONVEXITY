# CFDBANK1 (24 Dec 2026): bank the first payout at the five cheapest $10K accounts

Jx: "Find a way to speed up firdt payout without losing profit or increase capital? Again" (primarily the five $10K accounts).
**New lever: rules that apply only on the funded account and only until its first payout.** Afterwards the bot trades as now. Tested before and not repeated: request rule and later payouts, challenge risk, pause for all payouts, day finisher for all payouts, exits for all trades, second trades.
Base = the adopted rules (request any day once due, first from 1%, later from 3%; FundingPips pause 5%; FTMO challenge 1.0%, pause 3%; WSFunded 8x; FXIFY as now).
- **BANK L:** until the first payout, close the trade as soon as closed profit would reach L, then do not trade until the payout. L = 1.05 / 2 / 3 / 5%.
- **STOP L:** no early close; after a trade that ends at L or more, do not trade until the payout. Same L.
- **FXIFY (7 days of at least 0.5% profit):** until the first payout, close a trade at +0.55% on every day while the 7 days are not complete, once closed profit is at least 0 / 1 / 2% (or always).
**What is known when:** balance, open profit, days since the funded start and whether a payout was made: all visible to the bot at the time. Order inside a trade: a stopped trade reached its best price before the stop, so an early close at L is possible if the best price reached it; the worst price of the whole trade is still charged (pessimistic).
**Data and costs:** as CFDSPEED5 (200 shuffles, +1 point, list price, payouts under $500 cost $15).
**Choice** per account, 2016-23 seeds 1-2: $/yr, losing share and money paid in (typical, 4 in 5) not worse than base; fewest typical days; ties to $/yr.
**Pass** in each of three confirmation cells (2024-26 seeds 1-2; fresh seeds 7-8 on both markets): at least 10% fewer typical days, 4-in-5 days not more, money paid in not more, $/yr not lower, losing share at most +1 point.
Also printed for information: how the days split between challenge attempts, the funded wait and lost funded accounts.
A pass would need an EA setting (a first-payout-only pause and close), tested before use.
