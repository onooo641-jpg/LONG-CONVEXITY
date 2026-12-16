# PREREG CRYPTOSTOCK (2026-12-16): crypto / perp and stock prop firms, full list

**Why (Jx, 2026-12-16):** "U didn't investigate enough for crypto prop firm and stock firm." Earlier coverage:
#55 Breakout/Kraken Prop (dropped, no API), #56 HyroTrader (crypto-only), #377 crypto prop desk sweep (manual-only or
Bybit), #856 Trade The Pool (Stage 0 kill). No full list was ever built. New since then: Hyperliquid-priced
perp prop firms (Propr, Hypernova, E8 Perpetuals and others) that list a **Nasdaq-100 perp (XYZ100)**, which Z can trade.

## Sources (decision inputs; all read before any pricing)
- Directories rendered on GitHub Actions (key `cry35`): PropFirmMatch perpetuals/crypto lists, edgeable, HyroTrader and
  Velotrade comparison blogs, damnpropfirms, defiprime, CoinGecko, FXEmpire stocks, ForTraders, BabyPips directory.
- Then each named firm's **own** pages (second render). Third-party pages only list names; rules come from the firm.

## Stage 0 (desk, per firm). KILL if any fails
1. Firm alive: no closure or payout-suspension news; newest dated content on its site within 60 days.
2. Malaysia not restricted (firm's own list).
3. Own fully automated trading (API / EA / bot) allowed in evaluation **and** funded.
4. An instrument Z or W can run on: Nasdaq-100 perp or CFD (XYZ100, NAS100, US100, USTECH) or QQQ/NQ-tracking ETF,
   tradeable during 09:30–11:00 ET. Crypto-only firms (BTC/ETH/alts) are out: Z/W are NQ strategies and porting them
   to BTC would be a new strategy search.
5. No clause banning the same strategy at other firms, or identical bots across users (Propr reportedly flags this).
6. Rules published (target, loss limits and their basis, daily limit, consistency, payouts, price).

## Stage 1 (pricing)
- A survivor is priced on its own rules with the CFDSWEEP engine (same books, 1.5-point cost unless the firm's own fee
  is higher, e.g. Hyperliquid taker fee + spread; worse of on-time and late; 5 accounts or the firm's cap).
- Its rule shape is first located in the CFDSWEEP grid. If CFDSWEEP shows no passing cell near that shape, the firm is
  KILLED without separate pricing (same rules → same result).
- PASS: same bar as CFDSWEEP / PROPSEARCH10 (2024-26 ≥ $3,000/yr, 2021-23 ≥ 0, ROI ≥ Topstep's 49%, 2× cost > 0).

All decisions above use only facts published before the run. No firm is added to a plan figure without the rules gate
(22 categories).
