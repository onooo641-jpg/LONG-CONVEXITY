# CFD prop firms, second hunt: Stage 0 desk screen (2026-12-17)

Scope: CFD prop programs (MT4/MT5/cTrader/Match-Trader/DXtrade/TradeLocker) **not already screened in this repo**, screened
for Jx's own US100 EA (one entry 09:35-10:00 NY, flat 15:55 NY, no overnight, no news straddle, no HFT/hedge/copy).
Nothing was committed or pushed. No prices or rules here are a pass; every CANDIDATE still needs the rules gate
(`backtest/rules_register.py`, 22 categories) and an official render before it is priced.

## How this was gathered (read first)
- **Network:** WebFetch could not resolve any firm or review host from this sandbox (propfirmmap.com, thetrustedprop.com
  failed with ENOTFOUND), and direct HTTP from the shell was not used. So **nothing was fetched**. All facts are from
  (a) **WebSearch result extracts**: when the search was restricted to the firm's own domain the fact is marked
  OFFICIAL-snippet (url), meaning the text was quoted from that page by the search tool, not rendered by us; or
  (b) **earlier GitHub-Actions renders already in the repo** (`data/public/prop7_render_*.json.gz`), marked
  OFFICIAL-render (url, render key) or THIRD-PARTY-render. Search extracts can be stale or merged across pages; every
  OFFICIAL-snippet must be re-confirmed by the headless render listed at the end of each block.
- Labels: **OFFICIAL-render**, **OFFICIAL-snippet**, **THIRD-PARTY (source)**, **UNKNOWN**.
- Time limit: about 45 searches. Index-CFD leverage and Malaysia status are the weakest facts for every new firm.

## 1. Already-screened list (compiled from the repo; these were skipped)
Sources read: `docs/jx_runs/cfddeep_stage0_group{A,B,C,D}.md`, `docs/PREREG_CFDDEEP_20261217.md`, `..._CFDDEEP2_...`,
`..._CFDDEEP4_...`, `..._CFDSWEEP_20261216.md`, `..._CFDSWEEP2_...`, `..._CFDNEW_...`, `..._862_CFD_PROP_OWN_STREAMS_...`,
`..._INSTMAP_...`, `..._CFDVERIFY_...`, `..._CRYPTOSTOCK_PROP_20261216.md`, greps of `docs/CANDIDATES.md`, `docs/NOTES_JX.md`,
and the host list of every `data/public/prop7_render_*` file.

| Group | Firms |
|---|---|
| CFDDEEP groups A-D | FTMO, The5ers, FundingPips, E8 Markets, FXIFY, Funding Traders, Maven, Instant Funding, Hola Prime, Atlas Funded, BrightFunded, AquaFunded, Finotive, FunderPro, City Traders Imperium (CTI), Lark Funding, Fintokei, Funded Trading Plus (FT+), FTUK (= TradingFunds), Blueberry Funded, Ment Funding, QT Funded, Seacrest Funded (ex-MyFundedFX), PipFarm, Nordic Funder / TradeXProp, ThinkCapital, Fundora, Bespoke, Monevis (Zentro rebrand), Smart Prop Trader, For Traders, WSFunded, DNA Funded, Top Tier Trader / TX3, Funded Squad, ATFunded, Pip Funding, Alpha Capital, Goat Funded Trader, FundedNext, The Trading Pit, FundYourFX |
| CFDDEEP2 Addendum B | RZR Funded / Hantec Trader, Top One Trader, Orion Funded, BEM Funding, Moneta Funded (Cloudflare, not resolved), Evercrest (Cloudflare), Tradeify FX, Atmos Funded, Hola Prime (EA add-on) |
| CFDDEEP4 Part F / D | Audacity Capital, Crypto Fund Trader, FundedElite, Leveraged, Finotive, Blueberry |
| CFDSWEEP / CFDNEW / INSTMAP | OFP Funding, Blue Guardian, IFUNDS, PropXP, Velotrade, Evercrest, The Funded Way / The Funded Trader (TFW/TFT), Sway Funded (named only, rules from PFM, never screened: **re-screened below**), Audacity FTP |
| CRYPTOSTOCK (perps) | Propr, MyFundedPerps, Hypernova, SizeProp, Vanta Trading (KILL at Stage 0), Mubite, Iceberg, Breakout, HyroTrader, Kraken Prop |
| Futures-only workstream (not CFD) | Topstep, Lucid, MFFU, Tradeify, Apex, DayTraders, Bulenox, etc. (`docs/radar/prop_firms.csv`) |
| Named in passing, never screened | Funded Folk, Rebels Funding, Sure Leverage Funding, Evertrader, ICFunded, SpiceProp, TTT Markets, MyFundedCapital (all rendered on PropFirmStats in `inst46`/`inst38`/`cfd49`/`cfd51` but no verdict recorded): **screened below** |

## 2. New firms examined (27)
| # | Firm | Program looked at | Verdict | Reason (short) |
|---|---|---|---|---|
| 1 | **TTT Markets** | 2-Step 100K ($499) | **CANDIDATE** | EAs allowed on all programs with no approval (official); Malaysia not on the MT5 list; 8%/5%, 4% daily, 8% max, fee refunded on 1st payout, 14-day payouts. Flags: same EA on several accounts = copy trading (one account only); drawdown basis real-time equity; static vs "program-defined" to confirm; index leverage unknown |
| 2 | **SpiceProp** (Prague, 2023) | Spice 2-Step EUR 100K (EUR 499) | **CANDIDATE (flag)** | EAs allowed on 2-Step (official); Malaysia not on the official list; 7.5%/5%, 5.5%→4.5% daily, 11% static, 14-day payouts, fee refunded on 1st payout, up to 3 accounts. Flags: unspecified "daily and exposure consistency" on funded payouts, compliance review, FPA payout-denial complaints ("soft martingale") |
| 3 | **Funded Trader Markets (FTM)** (Aug 2024; Cyprus/UAE/St Lucia) | 2-Step Plus 100K | **CANDIDATE (flag)** | EAs allowed except HFT/news-scalp/arbitrage (official blog); Malaysia not on the official FAQ list; 8%/5%, 4% daily, 10% static balance; on-demand payouts. Flags: **Trustpilot rating removed for guideline breach**; payout-rejection complaints; consistency % and fee unknown |
| 4 | **IC Funded** | 2-Step Professional 100K ($499) | **CANDIDATE (as-if)** | 10%/5%, 5% daily (EOD equity), 10% static, bi-weekly, 80-90%. EA: terms ban only exploitative automation (official); 3P: own EA with source code allowed. Malaysia UNKNOWN. Flag: 3P report of a 1% risk cap imposed after a first payout; shared VPS/IP banned |
| 5 | **Lux Trading Firm** (UK/UAE/CY/ME) | Career Plan 100K eval (GBP 199 snippet) | **UNCLEAR (priceable as-if)** | Own EAs allowed, third-party banned, >2,500 server messages/day banned (official); Malaysia not on its sanctions list (official). But 6% max is **relative to highest realised balance** in Evaluation/Advanced (trailing) and "hybrid" later; payout cadence conflicts (monthly vs anytime); split 75-80% conflicting |
| 6 | **Sway Funded** (2024, St Lucia law) | Regular 2-Phase 100K + free "Fixed Drawdown" add-on | **UNCLEAR (priceable as-if)** | EAs allowed (3P only); free add-on converts trailing to static 10%; 5% daily; bi-weekly; 90% with free add-on; 1.5% withdrawal fee; index 1:50 (3P). Malaysia UNKNOWN (official restricted list is non-exhaustive); fee UNKNOWN; 1 PFM warning (account bans after MyFlashFunding takeover) |
| 7 | **HexFunded** | 2-Step Standard 100K | UNCLEAR | Official homepage "Expert Advisors: Yes"; 4% daily, 10% static (official help); fee, Malaysia, payout cadence beyond add-on UNKNOWN; ToS says site intended for the US |
| 8 | **XPIPS** (UAE/London) | 1-Step / 2-Step | UNCLEAR | Official homepage says EAs allowed; PropFirmMap warns its rules page, catalogue and risk config disagree; Malaysia UNKNOWN; first payout 30 days on Pay-After-Pass |
| 9 | **FX2Funding** | 2-Step (10% fixed) | UNCLEAR | 3P conflict: EAs on MT5+cTrader vs cTrader only; no trading ±5 min of news; bi-weekly; Malaysia not on 3P list; no official page reached |
| 10 | **MyForexFunds (Evolution)** | Evolution 1-Step | UNCLEAR (not buyable) | Official page: EAs supported, 12% target, 3% daily, 6% static, on-demand rewards, 70→80→90%. **Relaunch moved to 4 Jan 2027** (bridge problem): cannot be bought today; re-screen in January |
| 11 | WeMasterTrade | 2-Step 100K | UNCLEAR | EAs allowed (official); Malaysia served (localised /my/ pages); but drawdown basis unknown, "30% profit share in Phase 2" and "30% profit consistency to unlock withdrawal" model unclear; termination complaints (3P) |
| 12 | Pipcy (Dubai, May 2026) | Classic | UNCLEAR | 12% static, no daily, payout after 5 trading days (official blog); EA policy UNKNOWN; split starts at 50% (growth plan); 54 Trustpilot reviews |
| 13 | Funderblu | Blustrike 2-step | UNCLEAR | 6%/6% targets, 5% max, no daily (official); EA policy UNKNOWN (only HFT banned); countries not listed |
| 14 | Funded Prime (AU) | 1-/2-step | UNCLEAR | 10% static, 5% daily (3P); EA UNKNOWN; TheTrustedProp trust 37/100; termination-after-3rd-payout complaint |
| 15 | Texaris | 1-Step (TradeLocker) | UNCLEAR → likely OUT | Static drawdown all accounts (official help); bots listed on TradeLocker hub (3P); homepage lists crypto/forex/equities/metals, **no index CFDs seen** |
| 16 | The Pride Funding | — | UNCLEAR | Help centre has "Is EA trading allowed on funded accounts?" but the answer was not retrievable |
| 17 | MyFundedCapital | 2-Step 100K (~$429 3P) | **OUT** | Official pages: EAs only "by agreement" with support, and the 1-Step FAQ says EAs/bots cannot be connected (no MT bridge); news/weekend off by default; 35% funded consistency. Needs a support approval → excluded under the no-email rule |
| 18 | Rebels Funding | all | **OUT** | Terms ban "Expert Advisors, trading robots ... automated systems" on paid Evaluation and RCF accounts (OFFICIAL-render `cfd51`, rebelsfunding.com/terms-and-conditions) |
| 19 | Evertrader | all | **OUT** | "EAs / Expert Advisors NOT allowed on any plan" (THIRD-PARTY-render PropFirmStats, `inst46`) |
| 20 | Sure Leverage Funding | Instant Zero / Static / EA Challenge | **OUT** | Malaysia allowed (official footer, `inst38`), but EAs only in the EA Challenge evaluation phase; banned on funded and Instant Zero (3P, consistent across 3 sources) |
| 21 | Equity Edge | all | **OUT** | "Use of EAs and trade copiers is not permitted" incl. funded (official FAQ snippet) |
| 22 | Funding Your Trades (FYT) | Classic/Prime | **OUT** | "No EAs or Copiers Allowed" (official help snippet) |
| 23 | Xpert Funding | all | **OUT** | "fully automated systems that open or close positions on your behalf are prohibited" (official help snippet) |
| 24 | PineX Capital | all | **OUT** | Automated trading, EAs, bots prohibited (3P majority; one 3P page disagrees) |
| 25 | Limitless Funding | — | **OUT** | Listed as CLOSED by a review site (3P, conflicting) |
| 26 | FundedSeat | — | **OUT** | Closed Sep 2026 (3P closure tracker) |
| 27 | Funded Folk | — | **OUT** | fundedfolk.com returns "404 DEPLOYMENT_NOT_FOUND" (render `cfd49`) |

Not examined (names only, budget): Take Capital for Traders, FinProp Funding, Prop Funders, Pro Trader Funding, Proppers,
Prop Capital, Kingdom Wealth Funding, The Funding Kingdom (reported TFT rebrand; TFT already screened), Alpicap, FXC
Funded, Fundedx, Blink Funding, Mockapital, Eightcap's prop programme, Axi Select / Darwinex Zero (not fee-challenge
structures). TradingFunds = FTUK (already screened).

## 3. CANDIDATE blocks

### 3.1 TTT Markets: 2-Step Challenge 100K
| Field | Fact | Label |
|---|---|---|
| a) Own EA, challenge + funded | "EAs are allowed on all of our programs without an approval process. The strategy must avoid our prohibited list: martingale, grid, high-frequency trading, latency arbitrage and copy trading. Running the same EA on several accounts so they mirror each other's trades counts as copy trading." | OFFICIAL-snippet (tttmarkets.com/articles/common-questions-new-ttt-markets-traders-ask/ and drawdown article) |
| | Older 3P: 1-Step **Lite and Pro** ban EAs; Standard allows them | THIRD-PARTY (thegodfunded.com/en/firms/tttmarkets) |
| | Gambling / max-risk / min-hold clauses | UNKNOWN |
| b) Malaysia | MT5 not available to US, Iran, North Korea residents; "140+ countries" | OFFICIAL-snippet (tttmarkets.com/1-step-challenge/) / THIRD-PARTY (PropFirmStats `inst46`) |
| c) VPS/VPN, same IP, multi-account | Several accounts with the same EA = banned copy trading → **one account** | OFFICIAL-snippet (as a) |
| d) US100 / leverage | Indices: UNKNOWN on official pages; 3P "up to 1:100" (likely FX) | THIRD-PARTY (fundedtrading.com/propfirm/ttt-markets/) |
| e) Fee | $499 (USD table); a GBP table shows £499 for £100K | OFFICIAL-snippet (tttmarkets.com/product/100k-2-step-prop-firm-challenge/) |
| | Targets 8% then 5%; daily 4%; max 8% on each stage | OFFICIAL-snippet (tttmarkets.com/ttt-markets-programs/) |
| | Basis: "Both the daily loss limit and the maximum loss are measured against real-time equity, including floating P&L, commissions and swap" | OFFICIAL-snippet (drawdown-and-risk-management article) |
| | Static vs trailing: FAQ says 2-Step and Instant use **static** drawdown; programs page says "program-defined" | OFFICIAL-snippet (conflict) |
| | Min days: none; time limit: none; consistency: none | THIRD-PARTY (PropFirmStats `inst46`) |
| | News: fully allowed; overnight: allowed (one guide says no weekend on 1-Step) | THIRD-PARTY |
| f) Funded payouts | First withdrawal 14 calendar days after the first funded trade, then every 14 days; processed Wednesdays (requests before Mon 22:00 GMT) | OFFICIAL-snippet (tttmarkets.com/articles/how-ttt-markets-structures-its-profit-splits/) |
| | Split 70% first payout, 80% after (90% on scaling) | OFFICIAL-snippet |
| | Fee refunded in full after the first payout (2-Step only; add-ons may be excluded) | OFFICIAL-snippet (tttmarkets.com/articles/what-is-a-refundable-challenge-fee/) |
| | Floor after payout, payout caps, min payout | UNKNOWN |
| g) Credibility | Founded 2023; "$2.5M+ paid" (PropFirmStats); Trustpilot 3.5 (17 reviews, one locale page), complaints of 2.5-week payout and one unpaid eligible payout; TheTrustedProp 60/100, no denial reports; own WebTrader + MT5; Eightcap link unconfirmed | THIRD-PARTY |
| Other programs | 1-Step 100K: 10% target, 4% daily, 8% (trailing per programs page, fixed per another page), fee not refundable, price UNKNOWN. Instant: 6% static, 50% split at stage 1, price UNKNOWN | OFFICIAL-snippet / 3P |

URLs to render: https://tttmarkets.com/2-step-challenge/ , https://tttmarkets.com/ttt-markets-programs/ ,
https://tttmarkets.com/product/100k-2-step-prop-firm-challenge/ , https://tttmarkets.com/1-step-challenge/ ,
https://tttmarkets.com/articles/drawdown-and-risk-management-rules-at-ttt-markets/ ,
https://tttmarkets.com/articles/common-questions-new-ttt-markets-traders-ask/ ,
https://tttmarkets.com/articles/what-is-a-refundable-challenge-fee/ ,
https://tttmarkets.com/articles/how-ttt-markets-structures-its-profit-splits/ , plus the terms/restricted-countries page
(URL UNKNOWN; find via the site footer).

### 3.2 SpiceProp: Spice 2-Step EUR 100K
| Field | Fact | Label |
|---|---|---|
| a) Own EA | 2-Step and 2-Step Pro: EAs, news trading, overnight/weekend allowed. Rapid Pepper bans all EAs. Copying other traders banned on every program; copying only from own funded account to own challenge account | OFFICIAL-snippet (spiceprop.com/programs/spice-2-step) / THIRD-PARTY-render (PropFirmStats `inst46`) |
| | Gambling / max-risk clauses; FPA complaint: payout revoked for "soft martingale" | UNKNOWN / THIRD-PARTY (forexpeacearmy.com/forex-reviews/23928) |
| b) Malaysia | Registration refused for citizens of USA, North Korea, Eritrea, Iran, Iraq, Liberia, Libya, Somalia, Sudan, Syria, Japan, Canada, Puerto Rico, Indonesia (lists differ slightly between pages; Vietnam and Korea under Annex A). **Malaysia not listed** | OFFICIAL-snippet (spiceprop.com/programs/spice-2-step, /terms-conditions) |
| c) Multi-account | Max 3 Spice 2-Step accounts simultaneously; 2-Step Pro only one | THIRD-PARTY-render (PropFirmStats `inst46`) |
| | VPS/VPN, same-IP | UNKNOWN |
| d) US100 / leverage | Indices offered on MT5/cTrader (3P); program leverage 1:100 (asset-level index leverage UNKNOWN) | THIRD-PARTY (FPA; PropFirmStats) |
| e) Fee | EUR 499 list (EUR 6K 45 … 150K 715); codes 10-25% | THIRD-PARTY-render (PropFirmStats `inst46`) |
| | Targets 7.5% then 5%; daily 5.5% in Phase 1, 4.5% in Phase 2 and funded; max 11% static; 3 profitable days per phase; no time limit | THIRD-PARTY-render (PropFirmStats, quoting program pages) |
| | Daily-loss basis (balance/equity) | UNKNOWN |
| | "Daily and exposure consistency checks apply to funded payouts" (numbers UNKNOWN; informational during challenge) | THIRD-PARTY-render |
| f) Funded payouts | Requests every 14 days; need account active 14 days, **4 profitable days ≥ +0.5% per cycle**, ≥ EUR 100 realised, KYC; payout approval subject to compliance review | OFFICIAL-snippet + THIRD-PARTY-render |
| | Split 80% (95% with add-on); fee 100% refunded with the first payout | OFFICIAL-snippet |
| | Floor after payout, caps | UNKNOWN |
| g) Credibility | Est. 2023 (FPA); Trustpilot 4.0 / ~519 reviews with repeated 1-star payout-denial claims; PFM: unlisted, with a denial-and-reset-to-Phase-1 report; PropFirmStats page also carries ThinkCapital promos (relationship UNKNOWN) | THIRD-PARTY |
| Other programs | Spice 1-Step (max EUR 75K, EUR 586): 10% target, 4% daily, 11% total, 80%, 14-day. 2-Step Pro EUR 300K EUR 1,573: 90%, 7-day payouts, one account | THIRD-PARTY-render |

URLs to render: https://spiceprop.com/programs/spice-2-step , https://spiceprop.com/programs/spice-1-step ,
https://spiceprop.com/programs/spice-2-step-pro , https://spiceprop.com/terms-conditions ,
https://spiceprop.com/terms-addons .

### 3.3 Funded Trader Markets (FTM): 2-Step Plus 100K
| Field | Fact | Label |
|---|---|---|
| a) Own EA | EAs allowed except high-frequency, news-scalping, arbitrage; latency arbitrage, tick scalping, external copy trading banned | OFFICIAL-snippet (fundedtradermarkets.com blog pages, e.g. /ftmo-vs-funded-trader-markets) |
| | Gambling / max-risk / min-hold | UNKNOWN |
| b) Malaysia | Prohibited: Cuba, Syria, Iran, Lebanon, Iraq, Yemen, North Korea, Russia, Cyprus (+ Myanmar, Belarus, Vietnam on the same page). **Malaysia not listed** (page ~16 months old) | OFFICIAL-snippet (fundedtradermarkets.com/faq/which-countries-are-prohibited-from-purchasing-an-account-with-funded-trader-markets) |
| c) VPS/VPN, multi-account | US IPs blocked on MT5/cTrader; rest UNKNOWN | OFFICIAL-snippet |
| d) US100 / leverage | "up to 1:100" (3P); index leverage UNKNOWN | THIRD-PARTY (tradersunion.com) |
| e) Fee | UNKNOWN ("promotional, changes"; a ~500-day-old page showed $399) | OFFICIAL-snippet |
| | Targets 8% / 5% (old FAQ 10%); daily 4% of initial balance, reset 17:00 ET on the higher of balance/equity; max **10% static, balance-based** | OFFICIAL-snippet (fundedtradermarkets.com/2-step, /faq/category/2-step-plus-evaluation) |
| | Min days 3 per phase, 5 funded | OFFICIAL-snippet |
| f) Funded payouts | On demand once the consistency rule, min reward 1% of initial balance and min days are met; "24 business-hour guarantee" | OFFICIAL-snippet |
| | Split: base 70%, "up to 90%" (unclear) | OFFICIAL-snippet (conflict) |
| | Consistency % | UNKNOWN (instant: 20% daily cap, 3P) |
| g) Credibility | Launched Aug 2024; "$5.69M paid by Jun 2026" (3P); **Trustpilot rating removed by Trustpilot for guideline breach**; rejected-payout disputes ("We stand by this decision"); TU 5.77/10 | THIRD-PARTY → **flag** |

URLs to render: https://fundedtradermarkets.com/2-step , https://fundedtradermarkets.com/faq/category/2-step-plus-evaluation ,
https://fundedtradermarkets.com/faq/what-is-the-profit-target-for-2-step-plus ,
https://fundedtradermarkets.com/faq/which-countries-are-prohibited-from-purchasing-an-account-with-funded-trader-markets ,
https://fundedtradermarkets.com/faq/category/instant-funding , plus terms/prohibited-strategies pages (URL UNKNOWN).

### 3.4 IC Funded: 2-Step Professional 100K (as-if)
| Field | Fact | Label |
|---|---|---|
| a) Own EA | Terms prohibit "automated systems, scripts, bots, or tools designed to exploit execution behavior, pricing delays, or platform vulnerabilities", HFT/tick scalping, martingale/grid, copy/mirror trading, signal sharing, **shared VPS or IP setups**; "irregular profit concentration" may be flagged | OFFICIAL-snippet (icfunded.com/terms-and-conditions) |
| | Own EA allowed if trader owns the source code; rented/third-party bots banned; excess-request warnings | THIRD-PARTY (apf-com.pages.dev, tradingfinder.com) |
| b) Malaysia | Official list not retrieved; 3P lists Afghanistan, Yemen, Zimbabwe | UNKNOWN / THIRD-PARTY |
| d) US100 / leverage | 1:50 (3P, account level) | THIRD-PARTY-render (PropFirmStats `inst46`) |
| e) Fee | $499 list ($349 with code) | THIRD-PARTY-render (PropFirmStats `inst46`) |
| | 10% / 5%; daily 5% "End-of-day equity" (pricing page shows a draft "5% below previous EOD equity, subject to review"); max 10% "Fixed, initial balance"; 3 min days; no consistency | OFFICIAL-snippet (icfunded.com/pricing, /rules) + 3P |
| f) Funded payouts | Bi-weekly; payout days need ≥ 0.50% net profit; split up to 90% (instant 80%) | OFFICIAL-snippet (icfunded.com/pricing) |
| g) Credibility | Trustpilot ~111-113 reviews (score UNKNOWN); reviewer says a **1% risk limit** was imposed after the first payout; a 2024 review calls it unreliable | THIRD-PARTY → flag |

URLs to render: https://www.icfunded.com/rules , https://www.icfunded.com/faqs , https://www.icfunded.com/evaluations ,
https://www.icfunded.com/pricing , https://www.icfunded.com/terms-and-conditions ,
https://portal.icfunded.com/en/challenges/grid?platform=CTRADER .

### 3.5 Lux Trading Firm (UNCLEAR, priceable as-if)
| Field | Fact | Label |
|---|---|---|
| a) Own EA | Own EAs allowed; "EAs that are developed by a third party are prohibited"; fully automated systems generating >2,500 server messages / 24 h banned. A marketing page says "Allowed (with approval)" (unexplained) | OFFICIAL-snippet (luxtradingfirm.com/trading-rules/, /rules-of-engagement-3/, /fundingpips-alternatives-prop-firm/) |
| b) Malaysia | Not on the sanctions list (Afghanistan, Myanmar, CAR, Côte d'Ivoire, DRC, Cuba, Eritrea, Ethiopia, Haiti, Iran, Iraq, Liberia, Libya, North Korea, Sierra Leone, Somalia, South Sudan, Sri Lanka, Sudan, Syria, Yemen, Zimbabwe, Crimea/Donetsk/Luhansk, Russia, Belarus) | OFFICIAL-snippet (luxtradingfirm.com/order-page-with-id-verification/) |
| d) US100 | Indices on MT4/MT5/cTrader/Match-Trader (3P) | THIRD-PARTY |
| e) Fee | GBP 199 for the $100K evaluation (page age UNKNOWN; 3P quotes $299 for 25K … $1,199 for 200K) | OFFICIAL-snippet (conflict) |
| | 10% target; **6% max relative drawdown from the highest realised balance** (Evaluation, Advanced); 6% "hybrid" (Professional, Expert); no daily limit (3P) | OFFICIAL-snippet |
| f) Funded payouts | Conflict: "once per month, 3-5 business days" (rules page) vs "no fixed payout cycles" (terms); split 75% vs 80%; fee 100% refunded after stage 1 vs 50%/50% | OFFICIAL-snippet (conflict) |
| g) Credibility | Trustpilot 3.7 / 625 (PropFirmMap); PFM unlisted with 3 warnings; no published denial reports (TheTrustedProp 60/100) | THIRD-PARTY |

URLs to render: https://luxtradingfirm.com/trading-rules/ , https://luxtradingfirm.com/rules-of-engagement-3/ ,
https://luxtradingfirm.com/order-page-with-id-verification/ , https://luxtradingfirm.com/instant-funding-prop-firm-buy-now/ .

### 3.6 Sway Funded (UNCLEAR, priceable as-if)
| Field | Fact | Label |
|---|---|---|
| a) Own EA | EAs and copy trading allowed; HFT, excessive volume, arbitrage, latency exploits banned | THIRD-PARTY (PropFirmStats `inst46`; tradingfinder.com/props/sway-funded/rules) |
| b) Malaysia | Terms list restricted territories "including Australia, New Zealand, Japan, Malta, Pakistan, Vietnam and Russia, among others" (non-exhaustive) | OFFICIAL-snippet (swayfunded.com/terms, my.swayfunded.com/p/terms) → UNKNOWN |
| d) US100 / leverage | Indices up to 1:50; platforms Liquid Charts, MT5, cTrader | THIRD-PARTY-render |
| e) Fee | UNKNOWN for 100K (homepage widget showed $13 for a small size) | OFFICIAL-render (swayfunded.com, `inst46`) |
| | Regular 2-Phase: 10% / 8% targets (−2% with free add-on), 5% daily, 10% max **intraday trailing on equity by default; free "Fixed Drawdown" add-on makes it static**; 4 min days per phase; no consistency; no time limit | THIRD-PARTY-render + OFFICIAL-render (homepage table "5%/10%, 10%/20%") |
| | News: no open/close within 5 min of restricted high-impact news (both stages) | THIRD-PARTY-render |
| f) Funded payouts | Bi-weekly; 80% (90% with free add-on); 1.5% withdrawal fee; no new trades during payout processing | THIRD-PARTY-render |
| g) Credibility | Founded Feb 2024; bought MyFlashFunding, Glow Node, Karma Prop; ~620 Trustpilot reviews (score UNKNOWN), complaints that drawdown terms changed after signup; PFM unlisted, 1 warning (account disabled without reason) | THIRD-PARTY → flag |

URLs to render: https://swayfunded.com/ , https://www.swayfunded.com/terms , https://my.swayfunded.com/p/terms ,
https://swayfunded.com/rules , https://swayfunded.com/faq (the last two rendered as 384-character stubs in `inst48`: JS
app, needs a wait).

## 4. What could not be verified (honest list)
- No firm page was rendered in this session (sandbox DNS). Every OFFICIAL-snippet is a search-engine extract.
- **Index CFD leverage** for every new firm, and **Malaysia** for IC Funded, Sway, HexFunded, XPIPS, FX2Funding, Pipcy.
- Fees: FTM, Sway, HexFunded, XPIPS, FX2Funding, Pipcy and MFF unknown; TTT and SpiceProp fees are from one page/table.
- Daily-loss basis (balance vs equity, reset time) except TTT (real-time equity), FTM (17:00 ET, higher of balance/equity)
  and IC Funded (EOD equity).
- Anti-gambling / max-risk-per-trade / minimum-hold clauses: not read for any candidate (the CFDDEEP lesson: Goat HERO
  lost 98% of its value once a 1% floating cap and 15% consistency were read; TTT/SpiceProp/FTM terms must be read in
  full before pricing).
- Cross-firm "same strategy at other firms" clauses: TTT bans the same EA across own accounts; others UNKNOWN.

## 5. Next step for the Actions render (job keys suggested)
`cfd61`: TTT (8 URLs), SpiceProp (5), FTM (5), IC Funded (6). `cfd62`: Lux (4), Sway (5), HexFunded
(https://hexfunded.com/ , https://hexfunded.com/terms-of-service ,
https://intercom.help/hexfunded/en/articles/12930700-2-step-standard-model ,
https://intercom.help/hexfunded/en/articles/12930583-instant-funding-standard-model), XPIPS
(https://xpips.com/trading-rules , https://xpips.com/faq , https://xpips.com/terms), MFF (https://myforexfunds.com/evolution/).
