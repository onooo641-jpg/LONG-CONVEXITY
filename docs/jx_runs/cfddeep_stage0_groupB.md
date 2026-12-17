# CFD prop firms, group B: Stage 0 desk check (2026-12-17)

Trader: lives in Malaysia, runs his own self-written EA on US100/NAS100 CFDs.

## How this was gathered (read first)
- **WebFetch could not reach any firm's site.** brightfunded.com, aquafunded.com, funderpro.com and citytradersimperium.com
  all failed with `ENOTFOUND`: the hosts are outside this session's allowed network. I stopped trying other firm hosts after that.
- So every "official" fact below comes from **WebSearch excerpts of the firm's own pages**, restricted with `allowed_domains`
  to the firm's domain or help centre. Each is labelled **official (search excerpt)**. The page itself was never opened, so
  wording may be paraphrased by the search engine, and the "age" of a page is the search index's estimate.
- PropFirmMatch "warnings" counts could not be read: the site was not fetchable and search excerpts do not show the counter.
  They are marked **unknown**.
- Labels: **official (search excerpt)** = firm's own domain; **third-party** = review sites, Trustpilot, PFM, forums;
  **unknown** = not found.
- Many firms changed rules in 2026 (BrightFunded 16 Nov 2026, AquaFunded 8 Sep 2026, Blueberry 12 Mar and 8 Oct 2026,
  Fintokei 15 Jul and 21 Oct 2026). Where two official pages disagree, both are listed.

---

## 1. BrightFunded (CFD)
**Malaysia: not restricted** (official, search excerpt). The CFD help centre lists "Cuba · Iran · North Korea · Syria · Vietnam · Pakistan";
the T&C lists "Cuba, Iran, North Korea, Syria, and Vietnam". https://help.brightfunded.com/en/articles/9286630-what-countries-are-restricted-at-brightfunded ,
https://brightfunded.com/terms-and-conditions . (The 55-country list applies to the separate **futures** product only: https://futures-help.brightfunded.com/en/articles/17507323-who-can-join-and-restricted-countries .)

**EAs (official, search excerpt):** EAs are allowed on 1-Step Daily, 2-Step Bright and Instant, "not supported on DXtrade", and they must respect loss limits.
https://help.brightfunded.com/en/articles/9241699-can-i-use-ea . Banned: "HFT, AI or speed tools, tick scalping, grid, arbitrage", martingale-style sizing,
and systems executing "with superhuman speed". Copying between your own accounts is banned when it produces opposite positions on the same
instrument across accounts (first time a soft breach, second a hard breach). https://help.brightfunded.com/en/articles/9241704-which-strategies-are-prohibited-at-brightfunded ,
https://help.brightfunded.com/en/articles/9680850-how-does-the-hedging-rule-work . There is no pre-approval step.
**Indices (official, search excerpt):** leverage 1:20, the same on challenge and funded; commission $0 on indices. https://help.brightfunded.com/en/articles/9268380 , https://help.brightfunded.com/en/articles/9268221 .
**Max allocation (official, search excerpt):** $400K funded per trader (for example 4 × 100K); one profile per person. https://help.brightfunded.com/en/articles/9241621-what-capital-will-i-trade-at-brightfunded

| Program (100K) | Fee | Target | Daily loss | Max loss | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| 1-Step Daily | €497 list, €347.90 promo | 10% | 3%, on the higher of balance or equity at start of day | 6%, trails **equity in real time**; locks at the start balance (once equity reaches +6%) | none stated | **any trading day** from the first funded day, one per day, no minimum. A 1% buffer stays in the account. A new account is issued after each payout, so the trailing limit restarts | 80% (90% add-on) | https://help.brightfunded.com/en/articles/18450319 , https://help.brightfunded.com/en/articles/18450309 , https://brightfunded.com/1-step |
| 2-Step Bright | unknown | 8% / 5% | 4% | 8% static | "No" | first payout 14 days after the first funded trade, then every 14 days (7 with an add-on) | 80% (90% add-on) | https://help.brightfunded.com/en/articles/18450320 |
| 2-Step Classic | €497 list, €422.45 promo | 10% / 5% | 5% | 10% static | — | — | — | https://brightfunded.com/cfds/2-step-classic |
| Instant | €457 list, €319.90 promo | none | 3% | 5% trailing the balance/equity high, stops at the start balance | 15% best day per cycle | buffer 3% of account; minimum 1%; 5 days of ≥0.5% profit each; the largest loss must not exceed the largest win | 90% (100% add-on) | https://help.brightfunded.com/en/articles/18450321 , https://brightfunded.com/cfds/instant |

Instant also has a **1% max floating loss**: combined open loss of $1,000 on 100K, checked in real time, is a hard breach. Weekend holding is not allowed.

**Payout record (third-party):** On PFM, several 2026 reviews say the funded account was denied over vague "internal risk" or "excessive risk"; others praise fast payouts.
FXEmpire gives a trust score of 3.8 and notes the Trustpilot page is flagged for a review-solicitation violation. PFM warnings count: unknown.
https://propfirmmatch.com/prop-firms/brightfunded/reviews?page=1 , https://www.fxempire.com/prop-firms/brightfunded

**Verdicts**
- 1-Step Daily: **IN**. Flags: trailing on open equity in real time, which suits a backtest with `realtime_mll=True`; 1:20 index leverage; $0 index commission; no EA on DXtrade.
- 2-Step Bright: **IN**. Static 8% is the cleanest drawdown here.
- 2-Step Classic: **IN**.
- Instant: **IN, but hostile**. A 1% floating-loss cap means any single NQ trade with more than 1% open risk is a hard breach.

---

## 2. AquaFunded (CFD)
**Malaysia: restricted to Instant Funding only, max $50K funded per trader** (official, search excerpt): "The following countries can trade with restrictions
(Instant Funding models only, max $50K funded per trader): Thailand – Brazil – Bulgaria – Japan – Jordan – Singapore – Malaysia – Indonesia – Philippines."
https://help.aquafunded.com/en/articles/9251052-are-there-any-countries-we-cannot-trade-from (the page is about 162 days old).

**EAs (official, search excerpt):** EAs are allowed "as part of your own personal trading strategy". Banned: tick scalping, HFT, arbitrage bots, and reverse, latency or hedge arbitrage.
Trades held **under 2 minutes may be treated as tick scalping**, and those profits can be removed. The T&C bans passing with one strategy and trading another when funded,
and allows a risk review "at any stage". https://help.aquafunded.com/en/articles/11831659-are-eas-trade-copiers-allowed , https://help.aquafunded.com/en/articles/11831701-other-rules ,
https://www.aquafunded.com/legal/terms-and-conditions . Third-party sources mention a news window (FOMC). Index leverage on Instant is 1:10 (official).

| Program | Fee | Daily | Max loss | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|
| Instant Pro 50K (the Malaysia cap) | $305 list, $183 promo (100K would be $560 list, $336 promo, refundable, but not allowed for Malaysia) | 3%, **trailing**, reset 00:00 UTC | 6% below the **highest equity**; no lock found | 20% for Pro accounts bought on or after 8 Sep 2026 (limited time; standard is 15%); a breach only delays payout | bi-weekly (every 14 days); minimum 5 days at ≥0.5% per day | 90% (100% add-on) | https://help.aquafunded.com/en/articles/15281078-instant-funding-pro , https://www.aquafunded.com/cfds |
| Instant Standard | 100K $505 list, $303 promo; 50K price unknown | — | 3% trailing total (per the Standard article) | 20% | — | — | https://help.aquafunded.com/en/articles/15281077-instant-funding-standard |
| 1-Step / 2-Step / Instant Flex | — | — | — | — | — | — | **not available to Malaysia** |

**Payout record (third-party):** 2026 Trustpilot reviews describe payouts denied for "IP breach", access from other countries (Cambodia, Nepal) and news-trading violations.
FPA reports an $8K withdrawal rejected. PFM warnings: unknown. https://www.trustpilot.com/review/aquafunded.com?page=3 , https://www.forexpeacearmy.com/forex-reviews/22299/aquafunded-review

**Verdicts**
- 1-Step, 2-Step and Flex: **OUT** (Malaysia limited to Instant).
- Instant Pro and Standard: **IN, with risk**. Max $50K in total; trailing equity drawdown with no lock; 3% trailing daily loss; trades under 2 minutes are at risk; heavy IP-related denial reports.

---

## 3. Finotive Funding
**Malaysia: not restricted** (official, search excerpt). The T&C lists Iran, North Korea, Crimea and other Ukrainian territories, Abkhazia, South Ossetia, Northern Cyprus,
Somaliland, Transnistria, Nagorno-Karabakh and the Palestinian Territories; the FAQ adds the USA. https://finotivefunding.com/terms-and-conditions ,
https://help.finotivefunding.com/en/articles/836-what-countries-or-regions-are-restricted , https://finotivefunding.com/faq

**EAs (official, search excerpt):** EAs are allowed only if the trader "genuinely developed, owns and controls" them. **On 2-Step Solo all EAs are banned and switched off on MT5**, and a VPN there is a hard breach.
On Instant Standard and Lite, HFT means 20% or more of positive profit in a payout cycle coming from trades held under **120 s** (the FAQ says "no HFT at all").
Latency arbitrage, news straddling and account co-ordination are prohibited, as is hedging across accounts. https://help.finotivefunding.com/en/articles/1088 , https://help.finotivefunding.com/en/articles/939 ,
https://help.finotivefunding.com/en/articles/935 , https://help.finotivefunding.com/en/articles/957

| Program | Fee/100K | Daily | Max loss | Other | Payout | Split | Source |
|---|---|---|---|---|---|---|---|
| Instant Standard | unknown (homepage promo prices not labelled by tier) | 3.5% at 17:00 NY | 7% **static** | **1.5% floating drawdown** of the initial balance: the first breach is a warning, then each one is a strike and cuts the payout to **10%** | after the first win, then weekly; 7-day cooldown after the first payout; "no consistency rules" | 75% rising to 90% | https://finotivefunding.com/terms-and-conditions , https://finotivefunding.com/instant-funding |
| Instant Lite | unknown | 3% | 6% static | 1.5% floating | 14-day cooldown | 70% rising to 85% | same |
| Two-Step (Next) | unknown | 4.5% | 9% | — | 7-day | 80% | https://finotivefunding.com/rules , https://finotivefunding.com/next/checkout |
| 2-Step Solo | unknown | 5% | 10% | **EAs banned** | — | — | https://help.finotivefunding.com/en/articles/1088 |
| Pro | unknown | — | — | monthly salary | — | 80% rising to 100% after 30 days | https://finotivefunding.com/finotive-pro |

**Payout record (third-party):** Several 2026 reports on PFM and Trustpilot of payouts **cut from 70% to 10%** after "behavioural review" (for example a 100K Lite account in July 2026), KYC denials,
and Friday-only withdrawals. Others report fast payouts. PFM warnings: unknown. https://propfirmmatch.com/prop-firms/finotive-funding/reviews , https://www.trustpilot.com/review/finotivefunding.com?page=4

**Verdicts**
- Instant Standard: **IN, with risk**. The 1.5% floating cap leads to strikes and a 10% payout cut; static 7% drawdown; discretionary 10% cuts are reported.
- Lite: **IN, with risk**. Same issues.
- Two-Step: **IN**.
- Solo: **OUT** (EAs banned).

---

## 4. FunderPro
**Malaysia: not restricted** (official, search excerpt). The list includes Afghanistan, Iran, Iraq, North Korea, Russia, Syria, Venezuela, Yemen and Ukrainian regions;
it is "decided by our partner broker" and can change. https://support.funderpro.com/articles/about-us-join-today/funderpro-sign-up-age-limits-and-country-restrictions . The page is old (about 778 days), so treat this as **unknown-current**.

**EAs (official, search excerpt):** EAs and bots are permitted, but "you must own your EA/bot"; third-party EAs only if you own the source code.
Banned: tick, rollover or HF scalping, latency arbitrage, gap exploitation, martingale and grid, copy trading or the same EA across multiple clients, and shared VPS or IP.
Using **20% or more of available margin per asset class** is "excessive". https://support.funderpro.com/en/articles/378021 , https://funderpro.com/terms-conditions/

| Program (100K) | Fee | Target | Daily | Max | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| Classic 2-Phase | $539 (third-party tracker, Jul 2026; also on the homepage); fee refunded on the first reward | 10% / 5% | 5%, balance based, at the start of day | 10% static ("always fixed") | none | daily rewards once ≥1% in profit | 80% (90% add-on) | https://funderpro.com/ , https://propfirmsfinder.com/prop-firm/funderpro/history/ |
| Pro 2-Phase | $659 (third-party); not refunded | 10% / 8% | 5% | 10% | 45% best day (blog) | daily or bi-weekly | 80% | https://funderpro.com/blog/1-phase-vs-2-phase-which-funderpro-challenge-fits-you/ |
| One Phase | $539 (third-party); the announcement says $549 | 10% (the announcement says 14%) | 3% | 6% | 40% best day (blog) | — | 80% | same |
| Instant | $799 (third-party) | — | 3%, on the higher of equity or balance at 00:00 GMT+3 | 6% trailing the balance high-water mark until it reaches the initial balance, then static | 15% best day | first after 14 calendar days; 7 active days; 5 days ≥0.5% (launch blog) | — | https://support.funderpro.com/en/articles/527811 , https://funderpro.com/blog/the-wait-is-over-instant-funding-has-arrived-at-funderpro/ |

Instant extra rules: **max 2% risk per trade idea** (first breach deletes the profit, second terminates the account) and 80% total margin cap. https://support.funderpro.com/en/articles/527816
Index leverage: 1:30 on Classic, 1:10 on One-Phase and Swing (official, search excerpt).

**Payout record (third-party):** In 2026, a wave of Trustpilot payout denials citing IP overlap, "arbitrage" and the 20% margin rule. FundedTrading.com reports a January 2026 Trustpilot consumer-warning label
and a CEO change in June 2026 (affiliate site, low confidence). PFM warnings: unknown. https://www.trustpilot.com/review/funderpro.com?page=3 , https://fundedtrading.com/propfirm/funderpro/

**Verdicts**
- Classic: **IN**. Flags: static 10%, balance-based daily loss, daily rewards; the 20% margin-per-asset-class rule needs NQ sizing checked; 2026 denial wave.
- Pro and One Phase: **IN**. Best-day consistency rules.
- Instant: **IN, with risk**. 2% per-trade cap.

---

## 5. City Traders Imperium (CTI)
**Malaysia: not restricted** (official, search excerpt). T&C PDF (Aug 2026): "Syria, North Korea, Cuba, or Iran"; the homepage FAQ adds Russia.
https://citytradersimperium.com/wp-content/uploads/2026/08/City-Traders-Imperium-Terms-Conditions.pdf , https://citytradersimperium.com/

**EAs (official marketing pages, search excerpt):** the 1-Step accepts third-party EAs and allows martingale. The 2-Step, Instant and Direct programs accept **only your own EAs** and ban martingale.
Banned on every account: rollover or news-gap scalping, HFT or tick scalping, latency or hedge arbitrage, **grid**, bracketing, and hedging across accounts or correlated symbols.
https://citytradersimperium.com/ea-trading-rules/ , https://citytradersimperium.com/eas-on-cti-1-step-challenge-whats-allowed/ .
**T&C 9.2.6:** "overleveraging, overexposure, **one-sided bets**, account rolling". CTI may cut leverage to **1:5** or cap risk at **1% per trade** "at any time" (official, search excerpt of the PDF).

| Program (100K) | Fee | Target | Daily | Max | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| 1-Step | $449 (another CTI page shows $299; conflict) | 8%; 3 min profitable days | **none** | 5% of the start balance, **trailing on balance**; no lock found; pages disagree on whether a withdrawal lowers the floor | none for payout (20% only for scaling) | **monthly**, in the last 5 days of the month; first needs 7 profitable days and ≥2% | 80% rising to 90/100% (VIP) | https://citytradersimperium.com/1-step-challenge/ , https://citytradersimperium.com/optimizing-payouts-scaling/ |
| 2-Step | $549 (another page shows $329) | 10% / 5% | 5% | 10% static | none | monthly | 80% | https://citytradersimperium.com/funded-account-challenge-funding-program/ |
| Instant | $79 (2.5K) to $1,599 (80K); no 100K size | — | none | 6% static from the initial balance | none | first after 5 days | starts at 50% | https://citytradersimperium.com/instant-funding/ |
| Direct Funding | unknown | — | none | 6% static | none | on demand from day 5 | 70% | https://citytradersimperium.com/direct-funding/ |

**Payout record (third-party):** Trustpilot is about 4.3–4.5 from roughly 1,700 reviews. Denial complaints on PFM (mostly 2025) cite the "gambling" and "one-sided betting" rule.
TheTrustedProp trust score is 67/100. PFM warnings: unknown. https://se.trustpilot.com/review/citytradersimperium.com , https://propfirmmatch.com/prop-firms/city-traders-imperium/reviews

**Verdicts:** all four programs **IN, with risk**.
- The "one-sided bets" clause is a real risk for a single-direction NQ bot, and CTI can impose a 1% per-trade cap at will.
- Payouts are monthly on the 1-Step and 2-Step.
- Fees conflict between pages.

---

## 6. Lark Funding
**Malaysia: not restricted** (official, search excerpt): "Iran, North Korea, Myanmar, The Russian Federation, Belarus, Quebec". Payouts go through Riseworks, whose own country coverage must also hold.
https://helpdesk.larkfunding.com/en/articles/8028220-what-countries-are-we-available-in (the page is about 475 days old).

**EAs (official, search excerpt):** "do not prohibit the use of EAs", but there is **no public API**, so connections are "at your own discretion and risk".
Platforms are **cTrader, DXtrade and Match-Trader (no MT4/MT5)**. A **stop loss is mandatory on cTrader and Match-Trader**. https://helpdesk.larkfunding.com/en/articles/7174115 ,
https://helpdesk.larkfunding.com/en/articles/11738989 .
Prohibited: "all-or-nothing" or gambling trades (risk guidance is up to **1.5% per trade idea**, with margin use capped at 75% on indices), HFT, and third-party challenge-passing EAs;
copying is allowed only between accounts you control. There is a **$10,000 daily and per-trade gain limit**: the excess is deducted, and three violations are a hard breach.
https://helpdesk.larkfunding.com/en/articles/8243502-prohibited-trading-strategies

| Program (100K) | Fee | Target | Daily | Max | Other | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| 1-Step Max | $599 | 12% | 5% of balance at 17:00 EST | 12% static | **a single trade losing more than 1% of the initial balance is auto-closed; on a funded account the first time is a hard breach** | every 14 days (weekly add-on); $40 fee per payout | 80% | https://helpdesk.larkfunding.com/en/articles/17319722 , https://larkfunding.com/1stepmax |
| Instant Master | unknown | — | — | 8% trailing the **closed balance**; locks at the initial balance at +8% or at the first payout | no lot cap | first payout any time, then every 30 days; $100 minimum | 90% | https://helpdesk.larkfunding.com/en/articles/10336809 , https://helpdesk.larkfunding.com/en/articles/12029483 |
| 1-Step (standard) | about $760–800 (third-party) | 10% | 5% | 6–7% static (the rule changed in June 2026) | — | — | 80% | third-party: https://propfirmmatch.com/prop-firm-challenges/lark-funding-1-stage-evaluation-1-step-100k |

**Payout record (third-party):** PFM 4.5 from 92 verified reviews; some denials after a large single-trade profit and over "multiple IP" findings. TheTrustedProp shows about 449 payouts totalling about $551K.
PFM warnings: unknown. https://propfirmmatch.com/prop-firms/lark-funding/reviews , https://thetrustedprop.com/prop-firms/lark-funding/payouts

**Verdicts:** all programs **IN, with risk**.
- No MT4/MT5: the EA would have to be rebuilt for cTrader cBots, or DXtrade/Match-Trader without an API.
- The 1% per-trade loss limit makes a funded 1-Step Max account a hard breach on one bad trade.
- The $10K gain cap applies.

---

## 7. Fintokei
**Malaysia: new purchases NOT available** (official, search excerpt). The "Who can join" article has a section, "In the following countries, new purchases are currently not available",
that lists Malaysia, Indonesia, Thailand and the UAE among 16 countries. Malaysia is not on the "cannot serve" list (India, Russia, USA, Iran...).
https://support.fintokei.com/en/articles/6538820-who-can-join-fintokei (the page is about 91 days old).

EAs (official, search excerpt): custom EAs you build and control are allowed; bought, copied or black-box EAs, challenge-passing bots and HFT are banned. Martingale has been allowed since 28 Jul 2025.
https://support.fintokei.com/en/articles/10419735
Programs for reference, 100K:
- SwiftTrader: $299, 6% target, 2% daily, 3% static max (for accounts from 15 Jul 2026).
- StartTrader: $299; max loss 8% after 21 Oct 2026.
- ProTrader: $419 or $1,249 (pages conflict), 8% / 6% targets, 5% daily on equity, 10% max, 80% split.
Sources: https://www.fintokei.com/swifttrader/ , https://www.fintokei.com/protrader/

**Verdict: OUT (all programs).** A Malaysian resident cannot buy a new account.

---

## 8. Funded Trading Plus (FT+)
**Malaysia: not restricted** (official, search excerpt). The help-centre list of 23 jurisdictions is Afghanistan, Belarus, Burundi, Cuba, Eritrea, Guinea, Guinea-Bissau, Iran, Liberia, Libya,
Myanmar, North Korea, Papua New Guinea, Russia, Somalia, South Sudan, Sudan, Syria, Vanuatu, Viet Nam, Yemen, Zimbabwe and parts of Ukraine. The longer T&C list also lacks Malaysia.
https://help.fundedtradingplus.com/prohibited-countries/ , https://www.fundedtradingplus.com/terms-conditions/

**EAs (official, search excerpt):** "Any strategies including Expert Advisors (Providing they do not utilise arbitraging methods)".
The newer help pages also ban HFT or latency strategies, tick scalping, hedging across accounts and copy trading between unrelated traders, and they flag "excessive risk … in a single trade".
https://www.fundedtradingplus.com/simulated-live-experienced-trader-program/ , https://help.fundedtradingplus.com/activation-accounts-trading-rules-and-restrictions/

| Program (100K) | Fee | Target | Daily | Max | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| 1-Step Express | $549 list (third-party; discounts of 10–33% seen) | 10% | 4% | 6% trailing the high-water mark; **stops trailing at the initial balance** | none (FT+ marketing) | from day 1, $50 minimum, then every 7 days | 80% (up to 90/100%) | https://help.fundedtradingplus.com/1-step-express-program-information/ , third-party price: https://fundedtrading.com/propfirm/funded-trading-plus/ |
| Instant | about $4,499 (official) | — | 6% | 6% trailing; stops once the account is up 6% | — | day 0, then every 7 days | 80% → 90% at +20% → 100% at +30% | https://fundedtradingplus.com/prop-trading-challenges/instant |
| Activation | unknown | 2% challenge | 3%, balance based | 6% static in the challenge; funded account trails equity and locks at the start | **25%** | — | 80% fixed | https://help.fundedtradingplus.com/activation-accounts-funded-account-rules/ |

Index leverage is 1:30 on the 1-Step (third-party).

**Payout record (third-party):** Trustpilot about 4.4–4.5 from roughly 2,650 reviews. A few complaints about bans after the third payout for alleged "hedging"; TheTrustedProp 60/100 with no published denials.
PFM warnings: unknown. https://uk.trustpilot.com/review/fundedtradingplus.com?page=5

**Verdicts**
- 1-Step Express: **IN**. Trailing drawdown that locks at the start balance; weekly payouts; no consistency rule.
- Instant: **IN**. Expensive ($4.5K for 100K).
- Activation: **IN**. 25% consistency rule.

---

## 9. FTUK
**Malaysia: not restricted** (official, search excerpt). The FAQ list is DR Congo, Algeria, Iran, Libya, North Korea, Russia, Somalia, South Sudan, Sudan, Vietnam and Yemen;
the ToS also excludes the US and UAE. https://faq.ftuk.com/en/articles/12290623-do-you-onboard-traders-from-my-country , https://ftuk.com/terms-of-service

**EAs (official, search excerpt): conflicting.**
- The FAQ allows "any **risk management** EAs (trading bots)". The Futures rules and the Instant PRO and Flex product pages say "EAs / Bots Allowed".
- The **ToS (Jul 2024)** says traders should use their own strategy and "not rely on signals, bots or software".
- Banned: martingale, tick scalping, arbitrage, grid, and HFT defined as trades opened and closed **within 30 seconds**. The **30-second minimum hold** applies even when a stop or take-profit closes the trade.
- Sources: https://faq.ftuk.com/en/articles/14364398 , https://faq.ftuk.com/en/articles/14492295

| Program (100K) | Fee | Target | Daily | Max | Other | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| Instant Funding PRO | unknown (PRO50 promo for 50% off) | none | 3%, on the higher of balance or equity at 22:00 UTC | 5% trailing | **1% "account protector" on floating loss**; a 3% profit buffer stays in the account | 7 profitable days (≥0.5%) per payout; instant payout via Rise or crypto; **no consistency rule** | 65% → 70% → 80% → 90% by payout number | https://faq.ftuk.com/en/articles/18516107-instant-funding-pro-forex , https://ftuk.com/instant-pro |
| Flex Challenge | $9 to pass, then pay | 4% | 5% | 6% trailing | 20% best day | on request | starts at 60% (90% only on large withdrawals) | https://faq.ftuk.com/en/articles/14322511 |
| Lightning | $10 for 100K (promo) | 5% | 3% | 5% trailing | — | — | 50% / 60% / 70% | https://ftuk.com/lightning-challenge/ |
| One-Step (legacy) | unknown | 10% | 4% | 8% relative/trailing (pages conflict) | 4 minimum days | every 2 weeks | — | https://faq.ftuk.com/en/articles/12310193 |

**Payout record (third-party):** Mixed. A July 2026 FPA report of a $2,050 payout rejected after a violation email, plus allegations of review-for-payout pressure (unverified). PFM warnings: unknown.
https://www.forexpeacearmy.com/forex-reviews/20544/ftuk-review

**Verdicts**
- Instant PRO: **IN, with risk**. The ToS wording on bots conflicts with the FAQ; the 1% floating-loss protector; 30-second minimum hold; a low starting split.
- Flex and Lightning: **IN, with risk**. Low splits.

---

## 10. Blueberry Funded
**Malaysia: not restricted** (official, search excerpt). The 16 restricted jurisdictions are Afghanistan, American Samoa, Australia, Belarus, Cuba, Guam, Iran, Iraq, Myanmar,
North Korea, Russia, Somalia, Syria, the US, the US Minor Outlying Islands and Yemen. https://help.blueberryfunded.com/en/articles/9550574-are-any-countries-restricted-from-purchasing-an-evaluation

**EAs (official, search excerpt): pre-approval required.** An EA qualifies only if it is proprietary, runs your own strategy, and is **disclosed with the firm's consent before it trades**.
EAs are allowed on all products except synthetic accounts bought before 8 Oct 2026. Commercial, rented or shared EAs are banned, and changing a commercial EA's settings does not make it yours.
The prohibited list after 12 Mar 2026 includes arbitrage, hedging across accounts, HFT, tick scalping, execution exploitation, copy trading with third parties and "bad-faith trading"; each is a hard breach.
https://help.blueberryfunded.com/en/articles/9550892 , https://help.blueberryfunded.com/en/articles/9714626-prohibited-strategies-after-march-12-2026 .
A third-party forum post says the March 2026 change introduced a **1.5% risk-per-trade limit** (not confirmed on an official page).

| Program | Fee | Target | Daily | Max | Consistency | Payout | Split | Source |
|---|---|---|---|---|---|---|---|---|
| Instant Elite | $400 (size not stated) | — | **none** | 10% trailing the highest equity; **locks at the start balance** at +10% and stays locked after payouts | none | 5 active days at ≥0.5% (closed) + 14-day cycle (7-day and on-demand add-ons); $100 minimum | 80% | https://help.blueberryfunded.com/en/articles/11874076 , https://help.blueberryfunded.com/en/articles/11873884 , https://help.blueberryfunded.com/en/articles/13756854 |
| Instant Lite | $125 (size not stated) | — | 2% | 4% | 15% (for accounts from 17 Aug 2026) | — | — | https://help.blueberryfunded.com/en/articles/11873962 |
| 1-Step | $340 (size not stated) | 10% | 4% | 6% | — | 14 days | 80% → 90% | https://blueberryfunded.com/ |
| Flex 1-Step | $490 list, $343 promo | 12% | 3% | 12% | — | — | 85% | https://blueberryfunded.com/ |
| Prime 2-Step 100K | $812 list, $569 promo (page about 474 days old) | 8% / 6% | 4% | 10% | — | — | 80% | https://blueberryfunded.com/prime/ |

**Payout record (third-party):** PFM shows 4.1 from about 600 reviews (101 one-star) and labels the firm **"under review"**.
2026 complaints include a $200K account closed with $7K withheld for alleged "script/machine trading", a termination over an "EA/bot usage" clause, and a denial tied to the March 2026 rule change.
https://propfirmmatch.com/prop-firms/blueberry-funded/reviews , https://forexpeacearmy.com/community/threads/blueberry-funded-refuses-1-519-20-payout-unjustly-terminated-account-5108209.90365/

**Verdicts:** all programs **IN, with risk**.
- An EA needs written disclosure and consent first, which conflicts with the no-support-emails rule.
- Payout denials specifically target bot or EA use.
- PFM has the firm "under review".

---

## Cross-firm notes for the backtest stage
- **Floating-loss caps** kill or cripple an NQ bot that risks about 1% per trade: BrightFunded Instant (1%, hard breach), Finotive Instant (1.5%, strikes and a 10% payout cut), FTUK Instant PRO (1% protector).
- **Per-trade loss or risk caps:** Lark 1-Step Max (1% loss closes the trade; funded hard breach), Lark guidance (1.5%), FunderPro Instant (2%), CTI (may impose 1% at will), Blueberry (1.5%, third-party only).
- **Cleanest shapes for an EA:**
  - BrightFunded 2-Step Bright (8% static, 4% daily, 14-day payouts).
  - FunderPro Classic (10% static, 5% balance daily, daily rewards, $539, refundable).
  - BrightFunded 1-Step Daily (6% real-time trailing that locks at the start balance; payout any day; new account after each payout).
  - FT+ 1-Step Express (6% trailing that locks at the start balance; weekly payouts; no consistency rule).
- **Malaysia-specific blocks:** Fintokei (no new purchases) and AquaFunded (Instant only, $50K cap).
