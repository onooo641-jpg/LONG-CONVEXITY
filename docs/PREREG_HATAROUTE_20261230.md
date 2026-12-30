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
