# HATAROUTE (30 Dec 2026): the confirmed way from a USDT payout to ringgit, and what it is worth in the first year at all eleven $10K accounts

**Why.** About half of plan C's first payouts are under $500; FundingPips sends those only by card or crypto (USDT or USDC on ERC20). Until today no source confirmed that an exchange open to Malaysians takes either. The tables count $10 + 2% for every payout.

**Facts, read today on Hata's own pages** (saved copies outside the repo):
- Hata Global (Labuan licence) lists USDT on Ethereum (ERC20), Tron and BNB chain, USDC on Ethereum (ERC20) and Arbitrum: smallest deposit 5, deposits free (`api.hata.io/wallet/api/cryptolist`, fees page). Hata Malaysia (Securities Commission licence) lists neither (`my-api.hata.io/wallet/api/cryptolist`), and 88 other coins.
- "How to Convert USDT to MYR on Hata" (explore.hata.io, 14 Sep 2026): sell USDT for XRP on Hata Global, internal transfer to the own Hata Malaysia account, sell XRP for ringgit, withdraw to the bank.
- Malaysian residents start with Hata Malaysia and then sign up for Hata Global (support.hata.io 610573, 618971). "Send to my own account" needs both accounts verified and a coin both sides support.
- Fees: instant button 0.2% on Global and 1% on Malaysia, plus 0.3% in the quoted price each time (token lists of both sides); order book 0% for a waiting order, 0.25% / 0.40% for a direct one. Global's order book is nearly empty (246 USDT in a day), so the button is the right way there. XRP sent as a normal transfer costs 0.24 XRP ($0.18). Ringgit withdrawal from RM10, "fees apply", amount not published.
- Travel rule: Hata may ask who sent the coins (support.hata.io 607826). A wrong network loses the money.
- Not known: what FundingPips itself takes from a crypto payout ("subject to exchange rates and transaction fees").

**Cost used.** Global button 0.5% + direct sale on Malaysia's order book 0.4% + 0.2% for its spread (my estimate) = **1.1% + $1**. With the button on both sides 0.5% + 1.3% = **1.8% + $1**. Each also with **$5 more** in case the firm charges for sending.

**Description only: no pass or fail, no setting change.** Same program, random histories (seeds 2791-2794, 2,000 per cell) and own money as the dashboard's first-year table; 57% edge, slowest official times. Arms: as counted; the four costs above. The first arm must equal the dashboard's table. The gain counts only where the firm pays in USDT or USDC on a network Hata lists; that is looked up per firm on its saved official page and stated next to the figure.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.hataroute_20261230` -> `docs/jx_runs/hataroute_20261230.txt`

## Results (30 Dec 2026, run twice with identical output; `docs/jx_runs/hataroute_20261230.txt`)
The first arm equals the dashboard's first-year table at all eleven. First-year money, 2016-23 / 2024-26, against $10 + 2%:

| First account | As counted | Order book | Both buttons | Order book, firm takes $5 | Both buttons, firm takes $5 |
|---|---|---|---|---|---|
| **Plan C (FundingPips)** | 2,815 / 3,736 | +3.6 / +3.1% | +2.6 / +2.4% | +2.4 / +2.2% | +1.4 / +1.3% |
| Finotive | 2,220 / 3,223 | +4.4 / +3.6% | +3.3 / +2.5% | +3.0 / +2.2% | +1.6 / +1.3% |
| Blueberry Prime | 2,025 / 2,753 | +3.6 / +3.3% | +2.7 / +2.5% | +2.3 / +2.0% | +1.2 / +1.1% |
| Blueberry Flex | 1,303 / 1,608 | +4.0 / +4.3% | +2.9 / +3.3% | +2.5 / +2.7% | +1.5 / +1.8% |
| WSFunded | 2,045 / 2,759 | +3.7 / +3.3% | +2.6 / +2.5% | +2.5 / +2.2% | +1.2 / +1.3% |
| BrightFunded | 1,814 / 2,535 | +3.7 / +3.7% | +2.7 / +2.8% | +2.5 / +2.4% | +1.3 / +1.5% |
| FXIFY | 1,832 / 2,255 | +3.4 / +3.0% | +2.5 / +2.0% | +2.4 / +1.9% | +1.2 / +1.0% |
| FTMO | 2,431 / 3,233 | +3.3 / +3.5% | +2.2 / +2.5% | +2.0 / +2.3% | +1.1 / +1.4% |
| AIFO | 2,731 / 3,796 | +2.9 / +2.9% | +1.9 / +2.0% | +2.0 / +1.9% | +1.0 / +1.0% |
| CMC | 2,750 / 3,549 | +3.2 / +3.3% | +2.3 / +2.4% | +2.3 / +2.3% | +1.3 / +1.3% |
| Audacity | 2,576 / 3,709 | +3.2 / +2.7% | +2.1 / +1.9% | +2.1 / +1.9% | +1.2 / +1.0% |

Days, chance and own cash don't change (the waiting time is the same in every arm).

**Exchange rate, checked:** Hata's middle prices of six coins (XRP, BTC, ETH, SOL, LTC, XLM) on both sides imply 4.171 to 4.172 ringgit per USDT at 13:01 UTC; the market stood at about 4.1695 (Pluang, 10:05 UTC). No hidden loss there.

**Who can pay in a coin Hata Global takes** (official pages, saved outside the repo):
- **FundingPips:** USDT or USDC on ERC20, from 1% of the account. Confirmed match.
- **BrightFunded:** USDC on ERC20, no minimum. Confirmed match.
- **Blueberry (both):** "USDC or USDT-TRC20 for amounts up to $8,000", above that Rise (help article 9550906, updated 29 Dec 2026). Confirmed match for USDT on TRC20. This was missing in my notes until today.
- **WSFunded:** USDT, USDC, ETH or BTC under $500, above that Rise. **AIFO:** USDT or USDC, but only if the challenge was bought in crypto. **FTMO:** crypto from $50; its futures page names USDC on ERC20 and USDT on TRC20. The network is shown at the request.
- **Audacity and Finotive:** crypto, coin not named.
- **CMC:** "In each country we serve, at least one payout route carries ordinary sending and processing charges at our cost" and no exchange markup (payout policy 6.3, 6.4). So its cost should be below what the tables count, without crypto.
- **FXIFY:** Rise in Malaysia. A search summary of Rise's help centre says a withdrawal in USDC or USDT on Arbitrum is free, on Ethereum $2.50 plus gas, to a local bank $10. Hata Global takes native USDC on Arbitrum One. **Rise's own page was not reachable from here, so this one is third-party.** The same way would serve everything above $500 at FundingPips, WSFunded and Blueberry's payouts above $8,000.

**Use:** no setting changes. The tables keep $10 + 2% until a real payout shows what the firm takes off.
