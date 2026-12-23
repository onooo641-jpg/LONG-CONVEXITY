# Every passing firm, one account each: profit, cash and first payout (2026-12-18)

CFD firms run the CFD opening-drive bot on a 100K account; futures firms run Z at $1,300 risk on a 50K account.
Figures are backtests: 2024-26 $/yr and the most cash needed (deepest hole 2021-26); first-payout stats start the
account cycle on every 2nd trading day 2024-01..2026-04 and count calendar days from the first purchase.

| Firm | Type | $/yr 2024-26 | Most cash needed 2021-26 | $/yr ÷ cash | Days to 1st payout (median) | Unlucky (90%) | Fees paid by then (median) | Typical 1st payout | Never paid by Oct-26 |
|---|---|---|---|---|---|---|---|---|---|
| Finotive 1-Phase Pro ($0 US100 commission confirmed on its own page) | CFD | 39,563 | 10,054 | 3.9x | 55 | 167 | 1,828 | 4,541 | 0% |
| WSFunded Ultra (1 account max; no index commission, official 23 Dec; average of 200 histories $32.4K) | CFD | 24,509 | 11,109 | 2.2x | 60 | 182 | 1,587 | 2,529 | 0% |
| Finotive 1-Phase ($0 US100 commission confirmed on its own page) | CFD | 23,599 | 5,850 | 4.0x | 63 | 179 | 1,300 | 2,285 | 0% |
| **FundingPips 1-Step Flex** ($0 US100 commission confirmed on its own page) | CFD | 26,243 | 2,664 | 9.9x | 65 | 212 | 1,332 | 3,066 | 0% |
| ~~FunderPro Classic~~ OUT (22 Dec: $7/lot commission; −$6.0K/yr in 2016-20) | CFD | 2,616 | 12,397 | 0.2x | | | | | |
| Venus Funded 1-Step (new 22 Dec, audited model; young firm, commission unread, $17.5K if $8/lot) | CFD | 50,308 | 1,350 | 37x | | | | | |
| CMC Funded Direct 100K (new 22 Dec; needs Trader API bot port; commission unread, fails at $5/lot) | CFD | 29,971 | 4,392 | 6.8x | | | | | |
| AIFO 2-Step (re-run 22 Dec on audited model; on hold: index commission unread, $4.7K if $8/lot) | CFD | 25,941 | 3,143 | 8.8x | | | | | |
| **FXIFY Pay Later 1-Step 200K** (23 Dec; $5 entry + $1,029 at pass; $14.4K at $6/lot; $12.5K if every trade closing at news cost the account) | CFD | 25,212 | 4,136 | 6.1x | 107 | 229 | 1,039 | 7,600 | 16% |
| FXIFY Pay Later 1-Step 100K (22 Dec; $5 entry + $569 at pass) | CFD | 12,384 | 2,296 | 5.4x | 107 | 229 | 579 | 3,800 | 16% |
| Audacity Ability One 100K (ON HOLD: $10/lot commission; −$1.6K/yr if US100 lot = $1/pt, $13.9K if $10/pt; Malaysia unread) | CFD | 15,694 at $0 | 4,392 | 3.6x | 106 | 198 | 1,647 | 8,927 | 21% |
| **Blueberry Prime 2-Step 100K** (23 Dec; averages of 200 histories; one funded reset; $30.3K without it) | CFD | 40,435 | 7,308 | 5.5x | 95 | 229 | 2,436 | 8,293 | 0% |
| **Blueberry Flex 1-Step** (23 Dec; averages of 200 histories; $835, one funded reset; $20.9K without it) | CFD | 25,188 | 2,505 | 10x | 124 | 312 | 835 | 2,815 | 0% |
| Blueberry 1-Step Classic (replaced by Flex; 23 Dec: bot approved, per Jx; news days skipped; $8.7K if spread is 1 point wider) | CFD | 15,030 | 3,630 | 4.1x | 122 | 238 | 1,815 | | 0% |
| **FTMO 2-Step Swing 100K** (23 Dec; 0.75% risk; average of 200 shuffled histories, not one history; payout columns with spreads 1 point worse) | CFD | 21,098 | 2,376 | 8.9x | 138 | | 1,188 | | |
| **BrightFunded 2-Step Bright 100K** (23 Dec; 1.5% challenge / 1.25% funded; same basis) | CFD | 28,479 | 6,296 | 4.5x | 107 | | 2,099 | | |
| ~~Hola Prime 1-Step Fly~~ OUT (rules unreadable; $4.1K/yr if the audit's rules are right) | CFD | 28,198 | 12,427 | 2.3x | 36 | 125 | 2,394 | 6,611 | 0% |
| ~~Funded Squad 1-Step Lite~~ OUT (22 Dec re-price) | CFD | 6,418 | 8,019 | 0.8x | 66 | 174 | 2,187 | 1,900 | 3% |
| Lucid Flex 50K | Futures | 5,794 | 2,084 | 2.8x | 74 | 175 | 482 | 1,431 | 0% |
| Elevate X Standard 50K | Futures | 3,877 | 7,551 | 0.5x | 141 | 281 | 1,121 | 1,776 | 0% |
| TTP Prime 50K | Futures | 3,291 | 5,135 | 0.6x | 136 | 300 | 851 | 947 | 0% |
| Topstep 50K (baseline) | Futures | 2,197 | 4,786 | 0.5x | 112 | 241 | 1,184 | 1,822 | 0% |

Notes
- **These are single-history figures (what happened in 2024-26).** Averages over 200 shuffled histories, and what to buy first, are at the top of the dashboard.
- CFD $/yr are quoted fills; the real-tick re-price (CFDFILLS) is running. FundingPips $/yr and cash use the official
  1:20 challenge leverage (CFDFPLEV); its first-payout columns were computed at 1:5 (conservative). FunderPro's $/yr here
  is the CFDAUDIT basis (29,233); with the ISM/FOMC news rule and no Swing (CFDRULES6) it is 32,810.
- Futures $/yr are after FX and platform fees, worse of on-time and 1-minute-late fills; the first-payout columns use
  on-time fills, USD before FX and platform subscriptions.
- Not in the table: TradeDay passes only at 5 accounts (one account loses: -$2,065/yr); FundedHero passes with Jx's own
  session strategies ($7.2K/yr on $4.2K, one strategy per account), first payout not computed.

Sources (all reproducible):
- CFD first payout: `uv run python -u -m scripts.cfdfirstpay_20261218` -> `docs/jx_runs/cfdfirstpay_20261218.txt`
- CFD cash and $/yr: `VMODE=cash uv run python -u -m scripts.cfdaudit_20261218` -> `docs/jx_runs/cfdaudit_cash_20261218.txt`;
  FundingPips leverage: `docs/jx_runs/cfdfplev_20261218.txt`; settings: `00_JX_START_HERE/2_BOT_SETUP.md`
- Futures first payout: `uv run python -u -m scripts.futfirstpay_20261218` -> `docs/jx_runs/futfirstpay_20261218.txt`
- Futures $/yr and cash: `uv run python -m scripts.propsearch10_20261215` -> `docs/jx_runs/propsearch10_20261215.txt`
