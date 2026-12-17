# CFD prop firms, group A: Stage 0 screen (2026-12-17)

Scope: US100/NAS100 CFD programs for a Malaysian resident running his own EA. Stage 0 only: no pricing or backtest.

**How this was gathered (read first)**
- WebFetch could not reach any firm site from this sandbox. DNS failed for ftmo.com, holaprime.com, intercom.help,
  help.the5ers.com and propfirmmatch.com.
- Official text therefore comes from two places:
  - (a) the repo's own GitHub-Actions page renders in `data/public/prop7_render_*.json.gz`. These are cited as
    "render <file>". The rendered pages are the firm's own pages, fetched in Nov–Dec 2026.
  - (b) WebSearch result summaries restricted to the firm's own domain. These are cited as "search snippet". They are
    a summarizer's paraphrase of the official page, so they are weaker than a render.
- The shared web-search budget ran out partway through the Instant Funding and Hola Prime sections.
  - **Hola Prime is unresolved.** Its official pages returned HTTP 429 in every render and its host is blocked here.
  - Instant Funding prices were never found.
- PropFirmMatch warning counts were **not obtained** for any firm. The site is blocked here and the one rendered
  warnings tab (FXIFY) did not show the warnings list.
- Labels: **V** = verified (official page text, from a render or a firm-domain snippet); **3P** = third-party;
  **U** = unknown or not found.

---

## 1. FTMO (ftmo.com), CFD products

| Item | 2-Step Challenge | 1-Step Challenge | Instant Account |
|---|---|---|---|
| Malaysia | not on residency list (V, repo check 2026-11-22 of ftmo.com/en/faq/who-can-join-ftmo/; `docs/PROP_VERIFY_20261122.md`). Exclusions are by nationality only (Iran, Syria, Myanmar, N. Korea) (V, search snippet of same page). VPN/VPS "generally allowed", except not appearing to be in the US (V, render ftmo.com/en/faq/can-i-travel-or-use-vpn-vps/) | same | same |
| Own EA | allowed: "no reasons for limiting ... algorithmic trading, EAs" if legitimate (V, snippet ftmo.com/en/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/). No pre-approval | same | same |
| Banned (V, snippets of ftmo.com/en/forbidden-trading-practices/) | EA "hyperactivity" (>2,000 server requests/day), gap trading around major news, spreading profit across days to beat Best Day/consistency, latency arbitrage, exploiting feed errors, "one-sided bets"/overleveraging, copy trading across registrations ("unique strategy" required) | same | same |
| News (funded) | no execution 2 min before/after listed events for US100.cash (FOMC, NFP, unemployment, Advance GDP, FOMC minutes, CPI). Holding through is allowed. Swing accounts and Challenge/Verification phases are exempt (V, render ftmo.com/en/faq/can-i-trade-news/) | same | same |
| Fee 100K | €540 list, €432 at the current −20% (V, render ftmo.com/en/2-step-challenge/). Other sizes: 50K €345/€276, 200K €1,080/€864 | €499 list, €399 at −20% (V, render ftmo.com/en/1-step-challenge/). 200K €999/€799 | €2,999 (100K); €1,499 (50K) (V-snippet promo.ftmo.com/instant-account/) |
| Target | 10% + 5% | 10% | none |
| Daily loss | 5% (V). Basis not re-read: FTMO's long-standing method is equity vs. the day's start, from memory (U) | 3% (V) | 3% (V) |
| Max loss | 10% static (V, render) | 10% **EOD trailing** on balance, never moves down. Whether it stops at the start balance: U (V-snippet ftmo.com/en/blog/introducing-the-1-step-ftmo-challenge/, free-trial table) | 10% **intraday trailing on balance**, from the highest closed balance (V-snippet comparison table / trading objectives; FTMO pages mix wordings) |
| Consistency | none; min 4 trading days (V, render FAQ "How does your Consistency rule work?") | Best Day ≤ 50% (V, render) | Best Day ≤ 30%. A breach of it is not an account breach; payout waits (V-snippet trading objectives) |
| First payout | request on the 14th day after the first trade on the account, or later; reviewed in 1–2 business days, paid 1–2 business days after the invoice (V, render ftmo.com/en/faq/how-do-i-withdraw-my-profits/) | same | same. Max Loss does **not** reset after a reward (V, same page) |
| Split | 80%, 90% with Scaling/Premium (V) | 90% (V) | 90% (V) |
| Min payout | $20 wire/card, $50 crypto (V) | same | same |
| Fee refund | 100% with the first reward (V, render ftmo.com/en/faq/is-the-entry-fee-refunded/) | none (V) | none (V) |
| Max accounts | $400K total across all accounts and products "per trader or strategy". Identical trading across accounts counts toward it (V, render ftmo.com/en/faq/how-many-accounts-can-i-have/) | same | **one active Instant per trader** (V, same page) |
| US100 leverage / commission | indices: zero commission (V-snippet ftmo.com/en/blog/zero-commissions-on-indices/). Leverage: a snippet reads "1:15 indices (Swing) / 1:50 Normal". Ambiguous: U | same | Instant page says "up to 1:100" overall (V-snippet) |
| Verdict | **IN** (flags: 2-min news window on US100; $400K cap counts identical strategies) | **IN** (flags: EOD trailing max loss; 50% best day) | **IN, weak** (one account only, €2,999, intraday trailing, 30% consistency) |

Payout record (3P):
- PropFirmStats (render inst46, propfirmstats.com/prop-firms/ftmo, Dec 2026): 9.2/10 on 693 votes, "$651.73M total
  paid, 1,000+ verified payouts", payouts in 1–2 business days.
- Trustpilot 4.8/5 is FTMO's own footer claim.
- PropFirmMatch warnings: U (blocked).
- No 2025–26 denial pattern was found in this pass (not searched deeply).

---

## 2. The5ers (the5ers.com), CFD programs

| Item | High Stakes (2-step) | Hyper Growth (1-step) | Seasonal 1-Step (Summer/Winter Plan) | Bootcamp (3-step) |
|---|---|---|---|---|
| Malaysia | not on the "Forbidden Territory" list. That list is "including but not limited to": Afghanistan, Belarus, Bosnia, Burundi, CAR, Cuba, Congo Rep., Crimea, DRC, Eritrea, Guinea, Guinea-Bissau, Iraq, Iran, Israel, Laos, Lebanon, Liberia, Libya, Myanmar, N. Korea, Palestine, PNG, Russia, S. Sudan, Sudan, Somalia, Syria, Vanuatu, Venezuela, Yemen (V, render the5ers.com/terms-and-conditions/) | same | same | same |
| Own EA | **Written pre-approval needed.** "User shall notify the Company in writing and obtain written approval ... prior to using any Automated Trading Software" (V, same T&C). The FAQ instead says any EA is allowed if you own the source code (V-snippet the5ers.com/faqs/can-i-use-an-ea-expert-advisor-...) | same | same | same |
| Banned (V, T&C) | HFT (seconds-long trades), news bracketing, "trade coordination or copy trading with other traders **or accounts**", **one-sided bets**, rollover-night scalping EAs, third-party EAs, tick scalping, hedge/reverse arbitrage. Only one user account per person (several trading accounts allowed per FAQ) | same | same | same |
| Fee 100K | $545 (3P, several Jul 2026 listings; price raised Jan 2025 from $495) | no 100K: evaluation capital capped at $40K per trader (V-snippet the5ers.com/faqs/how-does-the-hyper-growth-program-work/) | $50K for $179 (V, render the5ers.com homepage, "Summer Plan"). Winter Plan: up to 2×$50K + 2×$100K, $600K buying-power cap (V-snippet the5ers.com/winter-plan/) | U |
| Target | 8% + 5% (conflicting: 10% + 5%) (3P) | 10% (3P) | 10% (V render) | 6% per step (3P) |
| Daily loss | 3–5% by plan. Reset 00:00 server time from the **higher** of prior-day closing balance or equity (V-snippet the5ers.com/faqs/what-is-the-drawdown-rule-for-high-stakes/) | 3% daily *pause*, not a breach (3P) | 3% (V render) | pause, funded only (3P) |
| Max loss | 8–10% **static** from initial balance (V-snippet) | 6% (3P) | 6% (V render) | 5% per step (3P) |
| Consistency | 3 profitable days ≥0.5% per step (V-snippet) | none (3P) | 50% per day (V render) | U |
| First payout | 14 days after funded activation, then every 2 weeks (V-snippet payout FAQ) | U | U | U |
| Split / caps | 80%, scaling to 90%. **Payout cap $4,000 per payout on 100K** ($3,000 on 50K); min P&L $500 (100K); min withdrawal $150 (V-snippet the5ers.com/faqs/payout-policy-and-hub-credit-in-the-high-stakes-program/). The same FAQ also says "payouts only once scaled to Pro" (conflict, U) | U | 75%; cap $1,000; min withdrawal $250; refund from 3rd payout; max 2 active (V render) | U |
| Fee refund | 70% with first payout (V-snippet, conflicting wording) | | from 3rd payout | |
| Leverage | 1:30 (3P) vs 1:100 on Summer Plan card (V render) | 1:30 (3P) | 1:100 | U |
| Verdict | **IN only with written EA approval** = a question for Jx's batch. The $4K/payout cap limits a 100K account. Copy across own accounts is risky (T&C wording) | **OUT for 100K** (no size above $40K total) | **IN-risk** (seasonal, $1K cap, 2 accounts) | **U** |

Payout record (3P): not gathered beyond the firm's own homepage testimonials. PropFirmMatch and Trustpilot: U.

---

## 3. FundingPips (fundingpips.com)

- **Malaysia: not restricted.**
  - "Services are not offered to residents of certain jurisdictions, including countries on the FATF and EU/UN
    sanctions lists, Vietnam, and UAE" (V, render footer of help.fundingpips.com pages).
  - The Get Started page names Iran, Vietnam and UAE (V-snippet).
- **Own EA: allowed** with proof of ownership. Source code or version history is required; a compiled file alone is
  not proof. Third-party EAs may only manage trades, not generate them (V-snippet
  help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards).
- **Banned:** gap trading, HFT, server spamming, latency/reverse/long-short arbitrage, hedging, tick scalping,
  "opposite account trading", "churning and burning", copy trading between different users, and third-party account
  management. Multiple accounts may not be used to get around limits (V-snippet same page).
- **Shared CID:** 2026 forum reports say accounts were terminated for "Shared CID" (device ID) (3P).
- **Weekend holding on Master** needs the Swing add-on (V, render 2-Step Standard).
- **Max allocation:** $400K across evaluation and Master accounts (V-snippet help centre). 1-Step Labs has its own
  $500K cap.
- **Indices:** no commission on standard accounts (V-snippet 2-Step Standard). Leverage 1:20, or 1:5 on swing
  accounts (V-snippet fundingpips blog). Dynamic leverage tiers on Master since 16 Mar 2026 (V-snippet).
- **Payouts:** processed in 1–3 working days. All trades must be closed, then 15 minutes waited (V, render
  Reward-Methods). Minimum reward is 1% of account size (V-snippet).
- **Fee refund:** only on 2-Step Standard, at the 4th reward (V, render Reward-Methods).

Programs (V, render help.fundingpips.com "Compare Account Models"; prices 3P, Jul 2026):

| Model | Target | Daily | Max loss | Rewards | 100K price (3P) | Verdict |
|---|---|---|---|---|---|---|
| 2 Step Standard | 8% + 5%, 3 min days per phase | 3% or 5% | 10% static | weekly 60% / bi-weekly 80% / on-demand 100% (on-demand needs 35% consistency + 7 profitable days) | $529 | **IN** |
| 2 Step Pro | 6% + 6% | 3% | 6% static | weekly 80% / on-demand 100% | $399 | **IN** |
| 2 Step Flex | 10% + 8% | 4% | 12% static | bi-weekly 80%, or 95% (35% consistency + 7 days ≥0.5%) | U | **IN** |
| 2 Step Lite | 6% + 3% | 1% | 2% static | daily 80% | U | IN (2% max loss: tiny) |
| 1 Step Flex | 12% | 2% or 3% | 12% static | bi-weekly 80% / on-demand 100% | $555 (3P: "1-Step") | **IN** |
| 1 Step Lite | 6% | 1% | 2% static | daily 80% from 1% profit | U | IN (2% max loss) |
| 1 Step Labs 001 | 5% | 1% | 3% EOD trailing | daily 85% | U | IN-risk (experimental) |
| Zero (instant) | none | 3% of the higher of opening balance/equity | 5% trailing equity, locks at start after +5%, never resets | bi-weekly 95%; first 3% of profit not withdrawable; **15% consistency** over the whole history; **7 profitable days (≥0.25%) per 30 days or the account is closed**; **1% max open risk** | $499 | **IN-risk** (1% open-risk cap and 7-days/30 rule) |

Payout record (3P):
- ForexPeaceArmy 2026 threads: a payout denied after an earlier one was paid, "reverse trading" bans, and a Dec 2026
  "Shared CID" termination.
- PropFirmMatch reviews are mixed (search snippets).
- WikiFX flags it as unregulated (UAE).
- Trustpilot score: U.

---

## 4. E8 Markets (e8markets.com), Classic Markets (CFD)

- **Malaysia: not restricted.** Malaysia is on none of the lists:
  - Classic Markets + Perpetuals restricted list (35 countries, including UAE, Pakistan, Ukraine, Russia);
  - the Futures list;
  - the "E8 One not available" list (Bulgaria, Laos, Romania, Bangladesh, Taiwan, Cambodia, Croatia);
  - the "E8 One only up to $200K" list (India, Vietnam, Kenya, Indonesia).
  (V, render help.e8markets.com/en/articles/5514278-accepted-countries, dated 1 Oct 2026.)
  - Payouts go only via WorkMarket or Rise, so Malaysia must be supported by one of them (U; not checked).
- **Own EA: allowed.** "You can use any EA as long as we don't see multiple users executing the same trades/strategy.
  We limit one strategy per user ... we recommend that each user use their own programmed EA" (V, render
  .../6929927-trading-policies-and-prohibited-trading-strategies).
  - Copy trading across your own accounts is **allowed** (V, same).
  - **Banned:** hedging across accounts (even your own), "all-or-nothing" (risking the whole daily drawdown on one
    trade, E8 One), abuse of feed, HFT, straddling. Martingale is explicitly allowed.
  - E8 may "de-risk" a trader to ≤1% per trade idea, and may hold a random interview (E8 One) (V, same).
- **Payouts:** E8's own medians for Jan–May 2026 are 11 h to approval and 24 h to receipt (V, render
  .../15272556-everything-about-payouts...). The minimum payout is $100.

| Product | Rules | Payout | 100K price | Verdict |
|---|---|---|---|---|
| E8 One (1-step, customisable) | 6% target; 3% daily (of initial balance, from start-of-day balance); 4% **dynamic** drawdown trailing the highest *closed* balance, locks at initial; no time limit (1 trade per 60 days); funded news ban ±5 min; indices leverage 1:15 (V, render .../11775980-e8-one) | on demand, first possible ~3 days; 40% best day; net profit must exceed 50% of daily DD (≥$1,501 at 3% on 100K); up to 100% split; no caps (V) | $398–$488 (3P, conflicting) | **IN** (flags: all-or-nothing clause; one strategy per user; allocation $500K per older help article, 3P/U) |
| E8 Pro (1-step) | 8% target; 2.5% daily; 8% **static** (moves only at first payout); daily profit counted max 2% (V-snippet help .../15274219-e8-pro) | daily, min 1%; each payout pays 50% out, 50% stays as buffer; 80% or 100% split | $568 at 80% (V-snippet e8pro landing page) | **IN** (2% daily profit cap slows big days) |
| E8 Zero | 6% target, 3% static (older help) vs. $6,500 / $3,000 EOD dynamic (newer, futures help): conflicting (V-snippets) | daily, $100 min | U | **OUT (provisional):** a search snippet of E8's product-overview table lists E8 Zero as **not allowing EAs**. The table itself was not read |
| E8 Classic (v.2) | 1 phase, 4% static, 2% daily, no consistency (V-snippet) | daily, $100 min | from $25 (perps page) | **U:** the marketing page ties "Classic" to 24/7 perpetual futures (Hyperliquid); NAS100 CFD availability not confirmed |
| E8 Signature | now **futures only** ("Legacy products", available market: Futures) (V, render .../11755943-e8-signature) | | | **OUT** (no CFD) |

- **Repo note:** `docs/BREACHAUDIT_20261209.md` lists "E8" under bots banned. That reading fits E8 *Futures*, not the
  Classic Markets rules above.
- **Payout record (3P):** PropFirmMatch and Trustpilot were not read (U). No 2026 denial pattern was surfaced in this
  pass.

---

## 5. FXIFY (fxify.com)

- **Malaysia: not restricted.** The footer list covers US, Zimbabwe, Iran, Iraq, N. Korea, Somalia, Vietnam,
  Burundi, CAR, Ivory Coast, Liberia, Libya, Sudan, Cuba, Syria, Afghanistan, Yemen, Palestine, Myanmar, Nicaragua,
  Congo, Crimea, DRC, Eritrea, Guinea, Guinea-Bissau, PNG, S. Sudan, Vanuatu, Venezuela, Algeria, Russia, Belarus,
  Kenya, Ghana "and / or an[y]..." (V, render inst38 fxify.com/instant-funding/; the footer text is truncated).
- **Own EA:**
  - Evaluation programs (1/2/3-Phase, 2-Phase Pro): EAs are "allowed upon review by the support team and
    **pre-approval**". You submit a description, timeframe, holding time, pairs, TP and an HFT/latency yes/no
    (3P, PropFirmMatch rules tab, render inst47). The official instant page also lists "EAs Allowed" (V render).
  - **Instant Standard, Instant Lite and Lightning: EAs, bots and copiers prohibited** (3P, same).
- **Banned (3P, PropFirmMatch copy of fxify.com/fxifys-prohibited-strategies/):**
  - HFT, reverse/group hedging, latency and statistical arbitrage, delayed feeds, order spamming, herd trading;
  - "Poor Money Management", "Improper Risk Management", "**Gambling Behavior** (YOLO)";
  - high-leverage news trading.
  - CID (device ID) is checked; several accounts on one IP can trigger a review.
- **Copy trading:** allowed between your own FXIFY accounts, except Instant and Lightning (3P).
- **Leverage on indices:** 1:10 on evaluations, 1:15 on Instant (3P).
- **Commission on indices:** $6/lot on Raw accounts, free on All-In (3P).
- **Account limit:** one active account per size (3P, proptraderz render dir24).

| Program | Rules | Payout | 100K price | Verdict |
|---|---|---|---|---|
| 2-Phase Classic (static) | targets 5% + 10% (conflict 10/5); daily 4% of prior-day 5 PM EST balance, breach on equity; 10% static; min 4 days; funded consistency 25% (V-snippets fxify.com/blog/...) | 80% every 14 days or 100% every 30 days (V-snippet) | U (2-Phase Classic max size $100K) | **IN-risk** (EA pre-approval = Jx question) |
| 1-Phase Static | U targets; payouts every 10 days incl. 3 days ≥0.5% (3P) | | $659 list / $428 with code (3P) | **IN-risk** (pre-approval) |
| 2-Phase Pro (static) | 3 profitable days ≥0.5%; **$4,000/day profit cap, hard close**; no scaling | every 10 days; 1st and 2nd payouts capped at 5% of initial (3P) | $599 list / $389 (3P) | **IN-risk** (pre-approval) |
| 1/2-Phase Trailing, 3-Phase | trailing DD locks at the start balance after the first payout | first payout on demand after the first profitable trade, then every 30 days (14 with add-on) (3P; official instant page footer says the same, V) | U | IN-risk (pre-approval) |
| Instant Standard / Instant Lite | news ±5 min restricted; weekend positions force-closed; Lite 20% consistency, 5 min days | first payout 14 days after first trade, then bi-weekly (V footnote) | sizes ≤ $50K (V render) | **OUT** (EAs prohibited) |
| Lightning | stop loss mandatory | | | **OUT** (EAs prohibited) |

Payout record (3P):
- PropFirmStats (render inst46): 8.6/10 on 683 votes, payouts in 1–3 business days, $400K max initial allocation.
- Trustpilot 2026 reviews include payout denials for "latency arbitrage" and "multiple accounts on same IP", and
  10–11-day payout delays. The overall score was not captured.
- PropFirmMatch warnings: the tab rendered, but the list did not (U).

---

## 6. Funding Traders (fundingtraders.com)

- **Malaysia: not restricted.**
  - The help article names only Afghanistan, Kazakhstan, Mongolia, Venezuela and Myanmar (V-snippet
    fundingtraders.com/help/en/articles/10505376-...).
  - The older ToS list (which includes Morocco, Poland, Taiwan, Ukraine, Vietnam, Iran, Iraq, Russia) also omits
    Malaysia (V-snippet fundingtraders.com/terms).
- **Own EA: banned for full automation.**
  - "EAs/Bots allowed only if used for risk management. Grid, hedge, martingale, arbitrage, and off-the-shelf bots are
    forbidden."
  - "Users may not use any EAs, scripts, or robots unless the ... Risk Team has granted such an exception" (V-snippet
    ToS and help article 12838492-general-trading-guidelines).
  - Repeated trades under 15 seconds get flagged (V-snippet).
- **Rule shapes not collected:** fee, drawdown and payout for each program. Firm-wide max: Pro funded $300K, Instant
  funded $400K (3P, proptraderz).
- **Verdict, all programs (Instant, 1-Step, 2-Step): OUT.** A trading bot is not a risk-management EA. The only route
  is an exception granted by the risk team, which conflicts with the no-email rule.

---

## 7. Maven Trading (maventrading.com)

- **Malaysia: U.** The official list was not found.
  - 3P (proptradingvibes): 23–25 countries, including Russia, Ukraine, Iran, N. Korea and Venezuela.
  - 3P (proptraderz): "Belarus, Cuba, Iran, Myanmar +6".
- **Own EA: banned.** "EAs are not permitted on any Maven Trading platform"; "EAs, bots, scripts and automated
  trading, including automated copying, are prohibited" (V-snippets maventrading.com/day-trading-rules, /faqs,
  /terms-and-conditions).
- Other rules (V-snippets): more than 50% of trades under 60 s counts as "excessive scalping"; all-in, grid and gap
  trading are banned, as are hedging and opposite positions across accounts or other firms.
- Payouts every 10 business days on 1/2/3-Step, on demand on Instant (3P).
- **Verdict, all programs (1-Step, 2-Step, 3-Step, Instant, OMO, BNPL): OUT** (own EA banned).

---

## 8. Instant Funding (instantfunding.com)

- **Malaysia: U.** Restricted jurisdictions are those in the firm's AML Policy. Versions of 2023 and Mar 2025 exist
  with different lists, and neither was read (V-snippet instantfunding.com terms PDFs).
  - The homepage claims "180+ countries supported" (V, render inst38).
  - PropFirmMatch has a "Challenges in Malaysia" page for Instant Funding (3P, title only).
- **Own EA: allowed.** First-party EAs you build yourself are allowed; public third-party EAs are not (V-snippet
  instantfunding.com/help/if1/ and Pro pages).
  - The terms are read as **prohibiting trading through VPS or VPN setups** and grid trading (V-snippet of the
    terms PDF, paraphrase; **must be confirmed**). If true, the bot has to run on Jx's own PC.
- **Correction for the repo:** NOTES_JX (2026-12-09 LUCIDLIKE2 D2) says "Instant Funding bans you for 180 days after a
  failed account". In `docs/PREREG_LUCIDLIKE2_20261209.md` that quote belongs to **Imperial Trader Funding's**
  "Instant Funding" product, not to instantfunding.com. No 180-day rule was found for instantfunding.com (U).
- **Largest size is $80,000** (V, render homepage: $1,250 to $80,000), so there is no 100K.
- **Payouts:** claimed paid $21.4M+ since 2023 ($5.72M in 2026), on-chain verifiable; withdrawals from $25 within 48
  business hours (V, render homepage, self-reported).

| Program | Rules (V-snippets of instantfunding.com/help/...) | Payout | Price | Verdict |
|---|---|---|---|---|
| Instant Funding Pro | 3% daily; 6% **trailing on equity** | first 14 days after first trade, then weekly; 80% | U | **IN-risk** (Malaysia U; VPS clause; trailing equity) |
| Instant Funding Lite | 4% daily; "smart DD" 10% → 5% after a 5% gain; **risk per idea 2%**; no consistency | first 14 days, then every 7 days | $367 shown for an unrecorded size (V render) | IN-risk |
| One-Phase Lite | 9% target; 4% daily; 6% trailing on starting balance; no consistency | first on demand, then every 7 days; min withdrawal 1.5% | U | IN-risk |
| IF Micro Lite | 15% best day; 6% smart DD; 14-day cycle | | U | IN-risk |
| Pass Now Pay Later | challenge 6% static → funded 6% trailing on equity; 3% daily; 20% best day | weekly | U | IN-risk |

PropFirmMatch and Trustpilot: U.

---

## 9. Hola Prime (holaprime.com): UNRESOLVED

- Every official page returned HTTP 429 in the repo renders (`prop7_render.json.gz`, `..._holaprime_apex`,
  `..._the5ers_holaprime_savius...`).
- holaprime.com does not resolve from this sandbox.
- The search budget was gone before Hola Prime came up.
- What is known (all 3P):
  - proptraderz's "what prop firms allow" table (render dir24) shows Hola Prime (forex/CFD) with restricted countries
    "none listed". The futures arm has 39 restricted countries and a 5-account/$500K cap ($800K across forex and
    futures).
  - thepropfirmguide says Hola Prime excludes India.
  - The repo's 2026-12-02 note said PropFirmMatch's AI summary listed Hola Prime among firms banning full automation.
    That was the *Futures* check (Q25), so it is unclear whether it covers CFD.
  - PropFirmMatch rating 4.4 (render bal40).
  - Deloitte payout audit claim (Finance Magnates tag page, render dir34).
- **Verdict:** U for every program (Hola Prime 1-Step/2-Step/Pro/Direct instant). It needs a render job
  (`firm:holaprime` CFD pages: /faq, /prohibited-trading-practices, /restricted-countries) on the US runner.

---

## 10. Atlas Funded (atlasfunded.com), CFD

- **Malaysia: no restricted-country list found** on the official pages read.
  - The terms (§3.1) require only age 18+ and lawful use, and say MT5 is not offered to US persons (V, render
    atlasfunded.com/terms).
  - The site says "140+ countries" (V). proptraderz shows "none listed" (3P). Status: likely open, U.
- **Own EA: allowed, but the official pages disagree.**
  - Trading Rules v1.0 (Jul 2026): "EAs are permitted on all account types at all stages. No approval required." (V,
    render atlasfunded.com/trading-rules §13)
  - The terms page: "Unapproved automated tools. Some Expert Advisors are permitted; ask before you rely on one." (V,
    render atlasfunded.com/terms)
  - VPN is allowed, but trading from a location inconsistent with registration needs **prior notice** (V). A VPS in
    another country could trigger that.
- **Banned / deductions** (V, trading-rules):
  - HFT and tick scalping: hard breach.
  - Profit on trades held under 3 minutes is deducted.
  - Funded news ±5 min (red folder): profit deducted.
  - Hedging between own accounts or "linked" accounts (shared device, IP, wallet or phone) is banned. Copying between
    own Atlas accounts is allowed but recorded.
  - **"Gambling / all-or-nothing":**
    - more than 80% of balance on one trade;
    - re-entry within 5 min of a loss at 1.5× size or in the **opposite direction** (3+ per cycle → payout held);
    - sizing one loss to about the whole Protector limit 3+ times.
  - **Stop loss:** if more than 80% of a cycle's trades have no stop loss, the payout is held and the account is then
    breached.
- **Daily loss:** 5% in the official example, set from the previous day's highest equity or balance and reset at
  00:00 UTC. The percentage for each program was not captured.
- **After a payout:** the drawdown is re-anchored to the post-payout balance on Instant, 1-Step, 2-Step and Access. It
  is unchanged on Pro (V, render help.atlasfunded.com/max-drawdown).
- **Max $400K funded per trader** across CFD and futures. Accounts above that are put on hold (V, render
  help.atlasfunded.com/funded-allocation).
- **Payouts:** first payout 14 days after the first funded trade, then every 14 days (28 days on 1-Step Access).
  - 5 qualifying days per payout: ≥0.5% on 1/2-Step, ≥1% on Instant; 3 on Pro and Access.
  - 90% split, 100% as an add-on. Minimum $100; $3,000 for crypto.
  - A 24-hour payout guarantee, with $1,000 credited if missed.
  - The fee is refunded after "the required number of funded payouts" (V, trading-rules §18–19).

| Program | Max loss (V, max-drawdown page, updated 2026-11-11) | Other | 100K price | Verdict |
|---|---|---|---|---|
| Instant Funded | 5% **EOD trailing** on highest closed balance; never stops trailing; breach checked on live equity | 3% daily; 20% consistency (best day vs profit since last payout); 5 days ≥1%/cycle; **Atlas Protector at 2% net floating loss** (1st: close all and split → 50%; 2nd same day: breach); leverage up to 1:100 | **$381** sale / $635 list (V, render atlasfunded.com/evaluations, Instant tab) | **IN-risk** (2% floating cap, trailing forever, EA wording conflict, Malaysia U) |
| Instant Zero | 4% EOD trailing | no consistency; Protector closes 50% of positions | U | IN-risk |
| 1-Step | 7% static (re-anchored after payout) | no consistency; 3 eval days; Protector on funded (threshold U) | U | **IN-risk** (EA wording conflict, Malaysia U) |
| 2-Step | 10% static | same | U | **IN-risk** |
| 1-Step Pro / 2-Step Pro | 6% / 8% static, unchanged after payout | daily-payout add-on (+40%), each payout ≤2% of size | U | IN-risk |
| Access | 10% eval / 6% funded **trailing equity** (counts open profit) | 20% consistency (40% on accounts funded before 11 Nov 2026) | U | IN-risk |

- **Payout record:** self-reported "$2.1M+ paid to traders in 140+ countries" with public payout certificates (V,
  render homepage). PropFirmMatch and Trustpilot: U.
- New firm; its CFD Trading Rules are only at "v1.0" (July 2026).

---

## Cross-firm flags for a US100 bot (the Stage 1 inputs these imply)
- **News windows on funded US100:** FTMO ±2 min (execution banned, including SL/TP fills), E8 One ±5 min (profits
  removable), Atlas ±5 min (profit deducted), FXIFY Instant ±5 min. FundingPips and The5ers have news rules that were
  not read in detail.
- **Copying your own bot across accounts:**
  - Allowed: E8 (explicit), FXIFY evaluations, Atlas (recorded).
  - Counted toward the $400K cap: FTMO ("per trader or strategy").
  - Risky: The5ers ("copy trading with other traders or accounts" is banned).
- **Device/IP linkage checks:** FundingPips (CID), FXIFY (CID/IP), Atlas (linked profiles). A bot running on one VPS
  for several accounts of the *same* person is fine where own-account copying is allowed.
- **Questions only Jx can resolve (no-email rule):**
  - The5ers: written EA approval.
  - FXIFY: EA pre-approval on evaluation programs.
  - Funding Traders: risk-team exception (dropped).
  - Atlas: the terms' "ask before you rely on one".
  - Instant Funding: the VPS/VPN wording.
  Price these as if allowed; drop them unless they beat the marginal option.
