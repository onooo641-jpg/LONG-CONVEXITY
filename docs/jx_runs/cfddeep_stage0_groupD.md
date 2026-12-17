# Group D: CFD prop-firm Stage 0 screen (Malaysia resident, own EA on US100/NAS100)
Date: 2026-12-17. Screener: subagent, group D.

## How this was gathered (read first)
- **Direct page fetches were blocked.** This session's network allows only a few API hosts; WebFetch to fortraders.com,
  propfirmmatch.com etc. failed with "host not allowed". No attempt was made to get around this.
- Two sources were used instead:
  1. **Official pages already fetched by the repo's GitHub Actions job** (`data/public/propverify/*.json`, fetched
     2026-11-22/23): FundedNext help centre, Goat Funded Trader help centre, Alpha Capital, The Trading Pit support site.
     These are labelled **verified (official, repo fetch 2026-11-2x)**.
  2. **Web-search extracts.** The search tool returns a summary of the pages. Where the page is the firm's own site it is labelled
     **official (search extract)**: the wording comes from the firm's page, but I did not see the full page. Everything else is
     **third-party**.
- **The shared web-search budget ran out** partway through (200 calls across all agents). Group D's search was cut short:
  The Trading Pit prices, payout records for several firms and 3 of the 5 "new firm" slots were not done. These gaps are marked
  **unknown**, not guessed.
- PropFirmMatch could not be opened (blocked). PFM warning counts are therefore **unknown** for every firm, except where a search
  result quoted a PFM page.

---

## 1. For Traders (fortraders.com)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not restricted.** Restricted from all services: "Pakistan, Iran, Syria, Myanmar, Bangladesh, North Korea, the Russian Federation, the Republic of Belarus, Cuba, Lebanon, Libya, Sudan, Crimea, Donetsk and Luhansk regions of Ukraine, United Arab Emirates". A third-party review says the Terms (cl. 1.1.18) also name Vietnam. | official (search extract): https://help.fortraders.com/en/articles/9259446-list-of-restricted-and-high-risk-countries ; third-party: https://cryptoslate.com/prop-firms/fortraders-review/ |
| Own EA | **Banned for automated trading.** EAs are allowed only "as support": "You must make every trading decision; fully automated trading is forbidden." "Any EA configured to trade without your real-time decision is classified as an automated bot and is prohibited." Also banned: arbitrage, HFT (trades held under 5 s), grid, tick scalping, cross-account hedging, inbound copy trading. | official (search extract): https://help.fortraders.com/en/articles/15342912-what-is-allowed-with-us , https://help.fortraders.com/en/articles/15343227-what-is-forbidden-with-us |
| Rule shape | Not researched further, because the bot policy rules the firm out. Third-party: Fast 1-Step $100K about $469; payouts every 14 days, capped at $15k per cycle; split 80% (Instant 70→90%). | third-party: https://fundedtrading.com/propfirm/for-traders/ , https://cryptoslate.com/prop-firms/fortraders-review/ |
| Payout record | unknown (not searched; firm already OUT) | — |
| **Verdict (all programs)** | **OUT: fully automated EAs are banned.** | |

## 2. Wall Street Funded (WSFunded, wsfunded.com)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not on the official list.** WSFmarkets Ltd does not serve residents of the US, Singapore, Russia and the UAE, nor any FATF-listed or sanctioned jurisdiction. Malaysia is not FATF grey- or black-listed (my knowledge; check). Third-party list: Cuba, Sudan, Somalia, Iran, Lebanon, Syria, North Korea, Libya, Pakistan, Vietnam (also applies to citizens living abroad). | official (search extract): https://wsfunded.com/en/terms-conditions ; third-party: https://thepropnavigator.com/firm/wsfunded/ |
| Own EA | **Allowed on the evaluation programs (Rapid 1-step, Classic and Ultra 2-step). NOT allowed on Instant Standard or Instant Pro** (PFM, TradersUnion). Banned: HFT, **trades under 60 seconds**, grid, martingale, arbitrage, hedging, tick scalping. The official T&C restricts **third-party** EAs. News: no opening or closing within 4 min before or after red-folder events on funded accounts. | third-party: https://propfirmmatch.com/prop-firms/wsfunded (via search), https://tradersunion.com/brokers/prop/view/wsfunded/ ; official (search extract): T&C above |
| Programs ($100K) | **Rapid 1-step**: about $529–589, 10% target, 4% daily, **6% static**. **Classic 2-step**: about $563–579, 8%/5% targets, 5% daily, **8% static**. **Ultra 2-step**: about $529–559, 10%/5%, 5% daily, **10% static**. **Instant Pro**: about $499–562, trailing DD, 3% daily (EA banned). **Instant Standard**: no $100K size seen. Elite: unknown. | third-party (sources disagree): https://thepropnavigator.com/challenges/100k/ , https://propfirmmap.com/firms/wallstreetfunded |
| Payouts | Split about 80%. Timing **conflicts**: one review says 1-step first payout at 30 days, 2-step/instant at 15 days then every 5 days; the official site says "every 10 days". Consistency, minimum payout, caps, refund and max allocation: unknown. Leverage and commission on indices: unknown. | official (search extract): https://wsfunded.com/en ; third-party: https://thetrustedprop.com/prop-firms/wall-street-funded |
| Payout record | Trustpilot about 4.3–4.5 on about 2,315 reviews. PFM 3.8 on 41–51 reviews, including a Spanish-language report of a $3,405 payout refused for alleged terms breach. PFM warnings: unknown. | third-party: https://uk.trustpilot.com/review/wsfunded.com , https://propfirmmatch.com/prop-firms/wsfunded/reviews?page=3 |
| **Verdict** | **Rapid / Classic / Ultra: IN, with flags** (60-second minimum hold; ±4-min news window on funded; payout timing unclear; static DD is good). **Instant Standard / Instant Pro: OUT** (EA banned). | |

## 3. DNA Funded (dnafunded.com)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not restricted.** The official FAQ and the Rules & Conditions PDF (v2, 31-03-2026) list Australia, Cuba, Iran, Iraq, North Korea, Myanmar, Russia, Syria and others, plus the USA. **No Malaysia.** "Subject to change." | official (search extract): https://dnafunded.com/faq/purchase/ , https://dnafunded.com/wp-content/uploads/2026/03/DNA-Funded-Ltd-Rules-and-Conditions-V.2.pdf |
| Own EA | **Allowed on 1-Phase, 2-Phase and Rapid; NOT on Instant Funding** (one source adds the 24-hour challenge). Third-party EAs may need pre-approval. Banned: HFT, latency arbitrage, tick scalping, martingale, grid, cross-account hedging, gap trading. **One source cites a 60-second minimum hold; another says "50% of profitable volume under 10 s" is banned.** News: ±10 min restricted. | third-party (conflicting): https://tradingfinder.com/props/dna-funded/ , https://propfirmswitch.com/firms/dna-funded-review/ , https://tradersunion.com/brokers/prop/view/dna-funded/ |
| Programs | 1-Phase and 2-Phase $5k–$200k, **static** DD. **Rapid** (up to $100K, about 5% total loss, 10-day time limit; $100K about $645). **Instant** $5k–50k, 4% trailing (EA banned). Daily loss 3–4%. Leverage 1:30 or 1:50. | third-party: https://www.therocktrading.com/reviews/dna-funded/ , https://velotrade.com/blog/dna-funded-review , https://www.myfxbook.com/prop-firms/dna-funded |
| Payouts | Split 80% (90% with add-on). First payout 21 days after the first funded trade (14 days with add-on; 7 days on Instant), or 14 days default per another source. **First 3 payouts capped at 5% of starting balance per cycle.** Minimum $100. Consistency: not found. | third-party: https://thegodfunded.com/en/firms/compare/dnafunded-vs-fundingtraders , https://tradingtoolshub.com/blog/dna-funded-rules-explained/ |
| Payout record | Trustpilot: 83 reviews (score not captured); one reviewer complains of an undisclosed profit-distribution rule. PFM: unknown. Broker-backed (ASIC broker group, per dealpropfirm). | third-party: https://ie.trustpilot.com/review/dnafunded.com , https://dealpropfirm.com/prop-firms/dna-funded |
| **Verdict** | **1-Phase / 2-Phase / Rapid: IN, with flags** (possible 60-s hold; 5% payout cap on the first 3 payouts; pre-approval wording; ±10-min news). **Instant: OUT** (EA banned). | |

## 4. Top Tier Trader → TX3 Funding
| Item | Finding | Label / source |
|---|---|---|
| Status | Rebranded to **TX3 Funding on 25 Sep 2025**. The old site redirects to TX3's FX offering. Earlier it dropped MT4/5 for TradeLocker. | third-party: https://www.luxalgo.com/blog/best-prop-firms-for-algorithmic-trading-in-2025/ , https://www.financemagnates.com/forex/prop-trading-firm-top-tier-trader-ditches-metatrader-for-lesser-known-tradelocker/ |
| Own EA | **Banned.** TX3 Forex: orders must be entered manually; automated execution, including API, prohibited on MatchTrader, MT5 and A-Trader. The TX3 Futures Terms list "using bots or automated scripts" as Prohibited Conduct. | third-party: https://pickmytrade.io/prop-firm-faq/tx3-funding/ , https://propvator.com/blog/tx3-funding-automated-trading/ |
| Malaysia | unknown (old TTT lists included unusual countries such as the UK, Germany, India, Vietnam and Pakistan; no current official list seen) | third-party: https://thetrustedprop.com/prop-firms/toptier-trader |
| **Verdict** | **OUT: manual-only execution (EA/bots banned).** | |

## 5. Funded Squad (fundedsquad.com)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not restricted.** The official help article names only Iran, Syria, Myanmar and North Korea (article about 228 days old). Third-party lists add Libya, Somalia, South Sudan, Sudan, Yemen and Vietnam; **none lists Malaysia.** | official (search extract): https://intercom.help/fundedsquad/en/articles/12303029-which-countries-are-restricted |
| Own EA | **Allowed**, except HFT and gold-arbitrage EAs; third-party "pass the challenge" EAs banned. Copy trading only between own Funded Squad accounts (changed Oct/Nov 2026). **Funded and Instant accounts bought after 21 Oct 2026: every trade must be held ≥60 s** (JoinProp mentions a 2-min hold tied to payout disputes). News: opening trades within 4 min of news on evaluation-funded accounts leads to payout rejection. | third-party: https://whatprop.com/prop-firms/fundedsquad , https://mypropgenius.com/reviews/funded-squad/ , https://joinprop.com/prop-firm/fundedsquad/ |
| Programs ($100K, list price, checked 9 Nov 2026 by MyPropGenius) | 2-Step Lite **$649**; 1-Step Lite $729; 1-Step Flex $799; 2-Step Flex $719; **Instant Flex $1,299**. The official 1-step page: 1-Step 3% daily / **7% static**; 2-Step Squad 4% / **12% static**; **Instant Lite 3% / 6% trailing**; Instant Flex 3% / **5% static**. Consistency: the official 1-step page says none on any model; one source says 20–35% on some. | third-party: https://mypropgenius.com/reviews/funded-squad/ ; official (search extract): https://fundedsquad.com/1-step |
| Payouts | 90% standard (to 100% with add-ons). Evaluation payouts bi-weekly by default. "12-hour payout or +10% bonus" pledge. No fee refund on Instant. | third-party: https://wevote.ge/fundedsquad-review/ , https://mindedtrader.com/firms/fundedsquad |
| Payout record | PropFirmCircle calls the 12-h promise "claimed, not confirmed". Trustpilot and PFM: unknown. | third-party: https://propfirmcircle.com/blog/funded-squad-review-2026 |
| **Verdict** | **1-Step, 2-Step and Instant Flex (static): IN, with flags** (≥60-s hold; 4-min news rule; Instant Flex is expensive at $1,299 per $100K). **Instant Lite: IN, with a weaker flag** (6% trailing). | |

## 6. ATFunded (ATFX prop unit)
| Item | Finding | Label / source |
|---|---|---|
| Status | **Paused operations, June 2026.** MT5 set to close-only and all positions closed by 5 Jun 2026; refunds promised; no reopening date. | third-party: https://www.financemagnates.com/forex/atfx-suspends-its-prop-trading-operations/ , https://fxnewsgroup.com/forex-news/retail-forex/atfx-shutters-prop-trading-unit-atfunded/ , https://propfirmmatch.com/unlisted-prop-firms/atfunded?tab=warnings |
| **Verdict** | **OUT: not operating.** | |

## 7. Pip Funding (pipfunding.com)
| Item | Finding | Label / source |
|---|---|---|
| Identity | **Could not identify the firm.** Searches for "pipfunding.com" or "PipFunding" returned only Funding Pips (already in another group), pipsfunding.io (Trustpilot: "the company's website has closed") and PIP Traders Funding (piptradersfunding.com; one 2026 report of a **$2,500 minimum withdrawal and an extra fee demanded to release a payout**). | third-party: https://www.trustpilot.com/review/pipsfunding.io , https://www.bestforex.io/news/pip-traders-funding-review-payout-fee-complaint-2026 |
| **Verdict** | **OUT / unknown:** no verifiable firm at that domain. If PIP Traders Funding was meant: OUT on the payout-fee red flag (third-party). | |

## 8. Alpha Capital Group (alphacapitalgroup.uk), CFD programs
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Available.** The 2026 country guide lists Malaysia among selectable checkout countries (Asia list). Alpha **Futures** (a separate company) bans Malaysia. | verified (official, repo fetch 2026-11-22): https://alphacapitalgroup.uk/resources/alpha-capital-country-availability-2026 |
| Own EA | **Automated EAs banned.** EAs are allowed only on MT5, only for risk management or trade assistance, enabled at checkout and pre-approved (EX5 and MQ5 submitted): "Automated EAs that execute trades independently, without human oversight, are strictly prohibited and will not be approved under any circumstances." **Alpha Direct (instant): "Expert Advisors (EAs) are disabled on Alpha Direct accounts and cannot be used."** Focused Trader Group: EAs disabled. | official (search extract): https://alphacapitalgroup.uk/posts/can-you-use-an-ea-on-a-prop-firm-2026 ; verified (official, repo fetch): https://help.alphacapitalgroup.uk/en/articles/16003693-alpha-direct , https://help.alphacapitalgroup.uk/en/articles/9691161-focused-trader-group |
| Other | Max allocation $400,000 shared across Pro, Swing, One, Three and Direct. | verified (official, repo fetch): Alpha Direct article above |
| **Verdict (Pro, Swing, One, Three, Direct)** | **OUT: an own automated bot is not allowed (a bot may only assist; Direct has EAs disabled).** | |

## 9. Goat Funded Trader (goatfundedtrader.com), CFD
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not on the official list.** About 33 entries: Afghanistan, Belarus, Bolivia, Bosnia, CAR, Chile, Cuba, DRC, Hong Kong, Iran, Israel, ISIL/Al-Qaida, Jordan, Laos, Lebanon, Libya, Mali, Myanmar, North Korea, Papua New Guinea, Russia, Senegal, **Singapore**, Somalia, South Korea, South Sudan, Sudan, Syria, Togo, Ukraine, Venezuela, Yemen, Zimbabwe. **Flag:** several third-party lists (Coinspot, bestpropfirms, TheTrustedProp) DO list Malaysia; they look out of date. Goat Funded **Futures** (a separate company) restricts Malaysia. Check the checkout country dropdown before buying. | official (search extract): https://help.goatfundedtrader.com/en/articles/10742187-which-countries-are-restricted-at-goat-funded-trader ; third-party: https://coinspot.io/en/prop-trading-firms/goat-funded-trader/ |
| Own EA | **Allowed only if self-developed**: "You can use an Expert Advisor only if you developed it yourself. Third-party EAs are not allowed… Our team has the right to request proof of ownership at any time, for example the source code." HFT and gold-arbitrage EAs banned. **"From October 6, 2026, VPNs, VPSs, proxies and any other hosting service are not allowed during trading on any account. If your EA needs a VPS to run, you cannot use it"**, so the bot must run on Jx's own machine and connection. Other copiers banned; only the in-house GOAT Trade Copier ($2 per account per month) is allowed. **80% margin-usage cap** (profit on flagged trades removed). **Funded minimum hold 60 s** (accounts bought from 6 Oct 2026; profit from shorter trades removed, losses kept). Funded leverage on indices **1:10** (evaluation 1:20). | verified (official, repo fetch 2026-11-22): https://help.goatfundedtrader.com/trading-rules.html |
| 1-Step | 10% target; daily 3% (2% option); **6% static**; 3 profitable days to pass and 4 per payout (≥0.5% each); funded **daily profit cap $3,000**; no consistency rule; Goat Guard on funded; bi-weekly payouts; 80% split (90% with "Payout Boost" = +3 profitable days; 100% add-on). $100K list price about $678 (Jul 2026). | verified (official, repo fetch): https://help.goatfundedtrader.com/1-step.html , https://help.goatfundedtrader.com/rewards.html ; price third-party: https://propfirmsfinder.com/prop-firm/goat-funded-trader/history/ |
| 2-Step GOAT | 8% / 6% targets; daily 4%; **10% static**; 3 profitable days per phase and 4 per payout (bought from 25 Jul 2026); funded daily profit cap $3,000; no consistency rule; first payout on demand (at a 40% split) or bi-weekly at 80%. $100K: about $458–497 list; $224 on the Black Friday promo (ended). | verified (official, repo fetch): https://help.goatfundedtrader.com/2-step-goat.html ; price third-party: https://tradingtoolshub.com/blog/goat-funded-trader-pricing-guide-2026/ |
| 2-Step Premium | 10% / 5–6%; daily 3–4%; 10% static; 7 profitable days per payout, then pay anytime; 85% split. | verified (official, repo fetch): https://help.goatfundedtrader.com/compare-models.html , rewards.html |
| Instant GOAT | 3% daily; **6% trailing**; **2% floating-loss cap**; **15% consistency**; 5 profitable days; DD resets after payout; 80%; 14-day cycle. $100K about $815–838. | verified (official, repo fetch): https://help.goatfundedtrader.com/instant-goat.html |
| Instant Premium | 3% daily; 6% **intraday trailing**; **1% floating-loss cap** (bought from 2 Sep 2026); 5 profitable days; no consistency rule; 14-day cycle. | verified (official, repo fetch): https://help.goatfundedtrader.com/instant-premium.html |
| Instant HERO | 3% daily; 5% trailing; **1% floating loss**; 15% consistency; 6 profitable days; 90%. | verified (official, repo fetch): https://help.goatfundedtrader.com/instant-hero.html |
| Instant Daily | Sizes $1K–$50K (max $50K, $499); **3% trailing, locks at start**; 1% floating loss; daily payouts of 1–3% of balance; 60%→80%; 30-day validity. | verified (official, repo fetch): https://help.goatfundedtrader.com/instant-daily.html |
| Instant PRO, 2-Step Standard | No longer sold. | verified (official, repo fetch) |
| General | Minimum payout $100; no open trades allowed when requesting; KYC at first payout. | verified (official, repo fetch): rewards.html |
| Payout record | Third-party sentiment is split: Propvator 3/5 ("substantial volume of payout complaints", Aug 2026); CryptoSlate 5.9/10 ("complaints cluster on payout denials"); FPA threads on denials for "coordinated group trading", copy trading and multi-IP. TheTrustedProp quotes Trustpilot 4.8 on 5k+ reviews. PFM warnings: unknown. | third-party: https://propvator.com/blog/goat-funded-trader-review/ , https://cryptoslate.com/prop-firms/goat-funded-trader-review/ , https://www.forexpeacearmy.com/forex-reviews/21569/goat-funded-trader-review |
| **Verdict** | **1-Step and 2-Step GOAT / Premium: IN, with risk flags.** No VPS (the bot must run locally). 60-s hold. $3k daily profit cap on funded. 1:10 index leverage on funded. 80% margin rule. Malaysia conflict in third-party lists. Payout-denial reputation. **Instant GOAT / HERO / Premium / Daily: IN on paper, but the 1–2% floating-loss caps and trailing DD make them almost certainly unworkable for an NQ bot.** Treat them as weak. | |

## 10. FundedNext (fundednext.com), CFD / Stellar
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **RESTRICTED (residents AND citizens).** "Residents and citizens of Bangladesh, Myanmar, Belarus, North Korea, Syria, Grenada, Chad, **Malaysia**, Belize, Antigua and Barbuda, Cape Verde, Tuvalu, Vietnam, …, Sri Lanka, and Fiji are restricted… the associated account will be terminated." FundedNext Futures also restricts Malaysia. (The repo's 2026-11-22 note "sign-up not restricted; card payout only" is superseded by this article.) | official (search extract): https://help.fundednext.com/en/articles/8020080-are-any-countries-restricted-on-fundednext-cfds ; https://helpfutures.fundednext.com/en/articles/17228971 |
| Own EA (for the record) | Accounts **≥$50,000 must trade fully manually** (MT4/MT5); EAs only on accounts under $50K, with an EA fee; no EAs on cTrader or Match-Trader. Stellar Instant: EAs allowed (paid add-on), sizes $2K–$20K, max $20K allocation, 6% trailing MLL that locks at the start balance. | verified (official, repo fetch 2026-11-23): https://help.fundednext.com/en/articles/8020763-is-ea-allowed-in-fundednext , https://help.fundednext.com/en/articles/11641338-can-i-use-ea-in-stellar-instant , https://help.fundednext.com/en/articles/17253243-stellar-instant-account |
| Other (for the record) | Max $300K aggregate funded allocation; Stellar 1-Step payouts every 5 business days; 2-Step first at 21 days then every 14 (or 3-day / on-demand options). | verified (official, repo fetch): articles 8027523, 10701585 |
| **Verdict (Stellar 1-Step, 2-Step, Lite, Instant)** | **OUT: Malaysia restricted** (and EAs banned at ≥$50K in any case). | |

---

## New firms found (not on the excluded lists)
Only **2 of the allowed 5** were completed before the search budget ran out. Other names seen in 2026 EA/instant lists but **not
checked**: Funded Folk, Hantec Trader, Top One Trader, Rebels Funding, Moneta Funded.

## 11. The Trading Pit (thetradingpit.com), CFD (Liechtenstein)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not restricted.** "The Trading Pit is unable to provide any type of service to clients residing in the following countries: Burundi, Cuba, Iran, North Korea, South Sudan, Sudan." CFDs are not offered in the USA, Canada or Russia. The futures-only restricted list does not include Malaysia either. | verified (official, repo fetch 2026-11-22): https://support.thetradingpit.com/en/articles/835065-eligibility-requirements |
| Own EA | **Allowed, with limits**: "provided they don't copy signals that aren't yours, scalp against the rules, run latency/reverse/hedge/arbitrage or HFT, use emulators, or trade within 2 minutes of high-impact news on $100K/$200K accounts. Accounts using prohibited EAs are denied any upgrade or payout." **VPS allowed.** Scalping under 1 minute is allowed; HFT (most trades lasting seconds) is not. Gap trading, grid, martingale, cross-account hedging and cross-client copy are prohibited. SL not mandatory. Inactivity breach after 21 days. Index leverage **1:15**. Platforms: MT5 (TTPMarkets-Server) and cTrader. | verified (official, repo fetch): https://support.thetradingpit.com/en/articles/835084-cfd-prime-swing-rules , https://support.thetradingpit.com/en/articles/835334-cfd-prime-swing-platforms-trading-conditions |
| CFD Prime (Swing), 1-Phase and 2-Phase | Daily DD on closed EOD balance (e.g. $3,000 on $100K). Max DD **static**, except **1-Phase $100K/$200K bought from 29 Apr 2026 = EOD trailing, locks at start**. 2-Phase $5K–$100K static. **1-Phase $100K/$200K: 50% best-day consistency rule and a hard 1.5% risk-per-trade-idea cap** (second violation breaches). Margin per trade idea ≤40%. 3 profitable days (≥0.5%). Payouts: 80%, first at **14 days**, then every 14 days, minimum $100, no size cap, 1% fee; **fee refunded after the 3rd payout**; DD does not move down after a payout. Price: unknown. | verified (official, repo fetch): 835084 (rules), https://support.thetradingpit.com/en/articles/835093-cfd-prime-swing-rewards |
| CFD Intraday | 1-Phase: 10% target, 3% daily; $2.5K–$50K 6% static; **$100K/$200K 10% EOD trailing**. 2-Phase: 10% / 5% targets, 5% daily, **10% static** ($2.5K–$100K). **No overnight or weekend holding** (auto-close). No news trading on Earning accounts. | verified (official, repo fetch): https://support.thetradingpit.com/en/articles/882551-cfd-intraday-rules |
| CFD Instant | **6% trailing, locks at start**; no daily DD; **max position loss per symbol 0.5% of start on $50K–$100K ($500 on $100K)**, measured from the SL or worst case: two soft breaches, then a hard breach. Consistency (blocks payouts only): 30% / 25% / 20% at $5–20K / $50K / $100K. Payout: 80%, first at 14 days, then every 14 days, minimum $200, **capped at the lower of 50% of realised profit or $4,500 per payout ($100K)**. No fee refund. **Max 2 Instant accounts per user.** | verified (official, repo fetch): https://support.thetradingpit.com/en/articles/835380-cfd-instant-rules , https://support.thetradingpit.com/en/articles/835431-cfd-instant-rewards |
| Payout record | unknown (search budget ran out) | — |
| **Verdict** | **CFD Prime 2-Phase (static) and 1-Phase up to $50K: IN** (cleanest bot policy in this group: VPS allowed; scalping allowed). **1-Phase $100K: IN, with flags** (1.5% per-idea risk cap, 50% consistency, EOD trailing). **CFD Intraday: IN** if the bot is flat by session end. **CFD Instant: IN, weak** (the $500 per-symbol loss cap on $100K is likely too tight for an NQ bot). Prices are unknown. | |

## 12. FundYourFX (fundyourfx.com)
| Item | Finding | Label / source |
|---|---|---|
| Malaysia | **Not restricted.** The official helpdesk lists only North Korea and Iran ("due to regulatory constraints"); the Trading Rules Guide adds Hong Kong. | official (search extract): https://helpdesk.fundyourfx.com/en/article/are-there-any-countries-where-trading-is-restricted-pbuz1r/ , https://helpdesk.fundyourfx.com/en/category/trading-rules-guide-woiam5/ |
| Own EA | **Personal EAs allowed** (most sources). Third-party bots and signals, HFT, arbitrage, grid, martingale, tick scalping and copy EAs are banned. One outlier (WhichPropFirm) says EAs are not allowed. **Reported: a stop-loss must be placed within 3 minutes of opening any trade; no single trade or day may exceed 25% of total realised profit.** | third-party: https://tradingfinder.com/props/fundyourfx/rules/ , https://fundedtrading.com/propfirm/fundyourfx/ , https://whichpropfirm.io/firm/fundyourfx |
| Programs | Instant and evaluation (Classic, Pro). $100K about $549 (2-Phase); one plan $56 upfront + $504 after passing. DD type **conflicts** (static vs trailing for instant); figures quoted as 6–10% max and 5% daily. Up to 3 resets. Indices: "US Indices" offered. | third-party: https://mypropgenius.com/reviews/fundyourfx/ , https://coincodecap.com/fundyourfx-review-instant-funding-prop-firm-examined |
| Payouts | Classic bi-weekly, Pro weekly; minimum $150; split 80→100% (Instant 50%→95%). | third-party: https://thetrustedprop.com/prop-firms/fund-your-fx |
| Payout record | FPA page exists (domain changed from .com to .io); content not captured. Trustpilot and PFM: unknown. | third-party: https://www.forexpeacearmy.com/forex-reviews/20113/fundyourfx-review |
| **Verdict** | **IN, with flags (all third-party):** mandatory SL within 3 min, 25% consistency, conflicting EA and DD facts. Needs official-page verification before pricing. | |
