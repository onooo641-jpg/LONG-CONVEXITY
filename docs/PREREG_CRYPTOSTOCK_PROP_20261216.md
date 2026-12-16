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

## Stage 0 results (2026-12-16; official pages in `data/public/prop7_render_cryoff36.json.gz`, directories in `..._cry35`)
| Firm | Verdict | Reason (firm's own page unless marked) |
|---|---|---|
| **Propr** (Hyperliquid perps) | **→ Stage 1** | Malaysia not on its list; bots + API allowed (terms 8.13); XYZ100 Nasdaq perp, 40× on 1-Step Max; 5% static equity floor, DLL 3% optional; payout on demand from $20, 80%, full sweep resets to start. **Constraints:** identical trades across own accounts banned (1 W account), "repeated maximum-risk binary bets" banned, herd/off-the-shelf bots may be flagged. Changelog last entry Apr 2026 but Max page "checked 10 Dec 2026" and a December promo: alive. |
| **Velotrade** (DXtrade CFD/perps) | **→ Stage 1** (Malaysia list unread: second render) | API on all accounts; indices; static DD all families (2-Step 10/5, 5% day, 10%; 1-Step 10, 4% day, 7%; Pro 10, 3%, 3%). |
| **MyFundedPerps** (MFFU brand) | Stage 1 **as if allowed** (risk) | Direct = instant, 4% static, no DLL, 95%, ≤$25K; Elite 1-step 10%, 5% static. Bots via official API only; VPS/VM banned; "sacrificial accounts / account cycling" and "repeated maximum-risk attempts" banned; Malaysia: list not readable, MFFU parent restricts Malaysia (earlier note). |
| Vest Markets | KILL | API "coming soon" (no bot route). |
| HyroTrader | KILL | USDT crypto perps only (no Nasdaq instrument). |
| Crypto Fund Trader | KILL | EAs limited to size calculators / trade managers (PFM summary of its rules). |
| SizeProp | KILL | No API for third-party automation (third-party; firm footer silent). |
| Breakout | KILL | Acquired by Kraken; Kraken Prop has no API (Kraken's own FAQ). |
| Kraken Prop | KILL | No API, manual orders only (own FAQ). |
| E8 Perpetuals | KILL (not priced) | E8 pages sat behind a bot check in #856; E8 Pro caps daily credited profit at 2% (PFM summary), E8 One trails. |
| 100X Club | KILL | EAs not allowed (FXEmpire). |
| For Traders / Bitfunded | KILL | bots banned / manual only (HyroTrader comparison of their pages). |
| Trade The Pool (stocks) | KILL stays | automation only a revocable beta (SignalStack); 4%/2% of buying power; stocks/ETFs only. |
| Mubite, Iceberg, Hypernova (closed beta), Carrot, Bungee, SuperFunded | KILL (not priced) | no rule pages read / invite-only / crypto-only per third-party lists; re-open only if a page shows API + Nasdaq + Malaysia OK. |
| Vanta Trading | pending render | 100% split, 5% static, equity checked once a day (third-party): close-only-like. |

## Stage 1 rules (registered before pricing; W = verdict, Z = context, 1 account per firm because of copy bans)
- Engine/books/cost as CFDSWEEP Addendum A (1.5 pts, 2× = 3 pts; worse of on-time/late; leverage cap; risk grid by 2021-23).
- **Propr 1-Step Max** 25K and 50K: target 10%, 5% static on equity, DLL 3% of start-of-day balance (on) or none (off);
  fees $249 / $438 (25K on/off), $495 (50K on), 50K off **$871 assumed** (25K ratio); 40× leverage; payout immediately,
  80%, full sweep (= static floor from start). Funded news window ignored (W trades the open; noted).
- **MyFundedPerps Direct 25K** (as if allowed): instant, 4% static, no DLL, 95%, leverage 40×, price **$900 assumed**
  (not read). **Elite 50K**: 10% target, 5% static, DLL off, 90%, price $1,090 (list $545 ×2 for 50K, assumed).
- **Velotrade** Classic 1-Step and 2-Step 100K: rules above, price $499 / $399 **assumed** (5K price ×20 × 0.75),
  80%, payout immediate, leverage 1:20 and 1:50 (worse judged).
- PASS (per firm, one W account): 2024-26 ≥ $3,000/yr, 2021-23 ≥ 0, ROI ≥ 49%, 2× cost > 0, neighbours > 0.

## Stage 1 result (2026-12-16; `docs/jx_runs/cryptostock_price_20261216.txt`): all KILL for W
| Product (1 account) | W verdict | Why (engine detail, `scratchpad` inspection of 2021-23 at 0.5–3% risk) |
|---|---|---|
| Propr 1-Step Max 25K / 50K, DLL on or off | **KILL**: no risk step with 2021-23 ≥ 0 | 10% target vs 5% static floor: ~70% of evaluations bust (50K, DLL off, 2%: 22 bought, 17 busts, payouts $12.3K vs fees $19.2K). |
| MFP Direct 25K (as if allowed) | **KILL** at the assumed $900 price | gross payouts $48.6K vs fees $53.1K at 2% risk (2021-23): breaks even only below ~$820 per account; real price not published. Also bans account cycling, VPS, likely Malaysia. |
| MFP Elite 50K (as if allowed) | **KILL** | same evaluation shape as Propr. |
| Velotrade Classic 1-Step / 2-Step 100K | **KILL** | W: 2024-26 $1,079 / −$1,772 per account; fails 2× cost. |
| Vanta Trading | **KILL at Stage 0** | Classic = Propr's shape (10% / 5% static on equity); index leverage 8× (W ≤ ~0.4% risk); Instant = EOD-trailing 5/8% + 3% daily, one per person. |

Context (not judged, Z was registered as context only): Z on Velotrade Classic 1-Step 100K at 1:20, 3% risk:
2021-23 $2,538/yr, 2024-26 $13,388/yr per account, cash $8,888, 2× cost +$9,145. Weak 2021-23; a Z test would need its
own pre-registration (Malaysia list and real price still unread).

**Crypto/perp and stock prop: no firm passes.** The perp firms copy CFD rules (equity-based static floors, 3–5% daily,
evaluations at 10%), and W/Z lose money on those shapes; the one shape that pays (instant + cheap + 6% static +
immediate payouts) is not sold by any perp firm read here.
