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

## Result 1 (`docs/jx_runs/cfdbank1_20261224.txt`): FAIL at all five as registered
- FTMO (close at 1.05%): 19-23% faster, but $/yr -6% / +0% / -4%. WSFunded (stop at 1.05%): 18-22% faster, $/yr +0% / -1% / -2%. Blueberry Flex (close at 3%): 6-13% faster, $/yr -0 to -1%. FundingPips: every faster setting earns 2-10% less. FXIFY: 15-30% faster but 29-56% less profit.

## Amendment 1 (written after Result 1, before looking at any other setting on 2024-26)
The rule chose the fastest setting; Jx's condition is no lost profit. New choice from the same 2016-23 table: **highest $/yr among settings at least 10% faster** that meet the other conditions: **FTMO BANK 2%** and **WSFunded STOP 2%** (Blueberry gives the same setting as before, so it stays FAIL).
Confirmation on settings not yet looked at in 2024-26 and on fresh seeds 9-10, pooled per market to cut noise: 2016-23 seeds 7-10, 2024-26 seeds 1-2 and 7-10.
**Pass** if in both markets: typical days at least 10% fewer, 4-in-5 days not more, money paid in (typical, 4 in 5) not more, $/yr not lower, losing share at most +1 point. Then the same check at +3 points and one repeat run.

## Result 2: FAIL (`docs/jx_runs/cfdbank1_20261224.txt`)
- **Correction:** the first WSFunded runs counted paused days as trading days; WSFunded needs 4 trading days before a payout. Fixed (the pause only starts once they are done) and every WSFunded run repeated; Result 1's WSFunded line above is superseded. The other four accounts have no such rule. With the fix the rule chooses "close at 5%": 12-16% faster, $/yr +0% / -1% / -1%: FAIL.
- **Amendment 1:** FTMO close at 2%: 131 -> 108 and 120 -> 103 days, $/yr +41 (2016-23) but -79 (2024-26): FAIL. WSFunded stop at 2%: 95 -> 79 and 94 -> 80 days, $/yr +28 but -104: FAIL.
- Repeat of one run identical. No further amendment.
- **Trade-off (information, both markets):** FundingPips 10K, pause at 1.05% until the first payout: 52 -> 45 days, first payout $232 instead of $341, $2,303 instead of $2,337/yr (-1.5%). Possible with the present EA: `InpPausePct` 1.05 until the first payout, then back to 5. WSFunded pause at 2% (only after 4 trading days): 95 -> 80 days, -1.5%.
- Closing the trade early (BANK) is not in the EA and is not being built.
