# Non-prop notes (liquidations, radar, other non-prop ideas)

Prop-firm work is logged in `docs/NOTES_JX.md`. Map of everything: `docs/INDEX.md`.
Earlier non-prop entries (before 2026-11-21) are in `docs/NOTES_JX.md`; the liquidation test's pre-registered
verdict sections ("Liquidation test #100: verdict", "Liquidation shadow test: …") stay there as registered.
New non-prop write-ups start below.

## Radar week 7 (2027-01-02)

Non-prop work is still parked by Jx (2026-12-07): no scanner work, no staged tests, no near-miss review. Page diffs cover the 26 Dec to 1 Jan runs (2,111 changed or new files).

- **Runs:** all seven daily runs from 26 Dec to 1 Jan succeeded. Today's had not run yet at 04:23 UTC.
- **Counts (1 Jan):** 1,415 reward pools, 793 Merkl campaigns, 60 governance hits, 2,464 of 2,538 pages fetched, 83 candidates ranked, 17 with all five filter parts verified; near-miss table 47,080 rows (cumulative).
- **Top 10 by reward APR:** Morpho SARGT (Arbitrum) 25.5%, Aerodrome USDC-USDT 13.2%, Mento AUSD-USDM 13.0%, Stake DAO PYUSD-crvUSD 10.7%, Curve PYUSD-crvUSD 10.4%, Convex frxUSD-msUSD 9.7%, Stake DAO frxUSD-msUSD 8.9%, IPOR Base 8.5%, Stake DAO evaUSDT-evaUSDC 8.4%, Morpho BITMXN 8.3%. The first two fail F1 and F2, Mento and the three Stake DAO pools fail F2.
- **Test queue (90-day realised):** Ember R25 Treasury USDC 11.4% (venue already tested, #588 FAIL), Morpho BITMXN 9.1%, Curve PMUSD-crvUSD 5.7%. All below the 12% bar: no new test even if unparked.
- **Country and payout-method watch:** 1,371 pages checked, no change at the firms in our tables. FundingPips, AIFO and CMC are not in this crawl.
- **Firms in the tables:** no change that touches a figure. Finotive now spells out that the daily limit is counted from the previous day's closing balance at 17:00 New York; our trades are flat by 15:55, so it makes no difference. Its Pro wording is stricter, Pro is not used. Audacity: only testimonials. FXIFY: sale 27% off with NEW27 until 12 January. BrightFunded: sale 30% instead of 35%, and its futures add-ons "2x Payout Cap" and "3 Day Payout Cycle" are no longer sold. FTMO: wording of live-account payouts. Lucid: no change.
- **Topstep:** since 28 Dec a trader called up to a Pro Account can choose a Final Payout to Cash Out instead; the Back2Funded window is 30 days instead of 7.
- **TradeDay (not in the plan):** its rules page of 30 Dec now shows a payout cap on Fast Pass: 50% of the balance, at most $750 / $1,500 / $1,875 / $2,250 for $25K / $50K / $100K / $150K, for accounts opened from 26 July 2026. The Fast Pass figure of #54 (20 Nov) had no such cap and is out of date. Quick Pay still has none.
- **Automation policy:** no firm newly allows or bans bots. Funded Futures Network's FAQ dropped the sentence "Automated trading is allowed but at the discretion of FFN" on 29 Dec (not in the plan). City Traders Imperium now writes that own EAs are allowed on every programme and third-party EAs on the 1-Step; it stays out for its 1:10 index leverage.
- **Tests:** none. **Flag to Jx: no flag.**

## Radar week 6 (2026-12-26, also covers week 5)

Non-prop work is still parked by Jx (2026-12-07): no scanner work, no staged tests, no near-miss review. Week 5 (19 Dec) had no section of its own. Page diffs run from the 11 Dec run to the 25 Dec run (1,947 changed files, 513 of them new).

- **Runs:** every daily run from 16 to 25 Dec succeeded. Today's had not run yet at 04:23 UTC.
- **Counts (25 Dec):** 1,420 reward pools, 803 Merkl campaigns, 59 governance hits, 2,324 of 2,390 pages fetched, 81 candidates ranked, 20 with all five filter parts verified; near-miss table 41,985 rows (cumulative).
- **Top by reward APR:** Morpho SARGT 25.5% and Aerodrome USDC-USDT 15.0% (both fail F1/F2), Mento AUSD-USDM 12.9% and Stake DAO PYUSD-crvUSD 10.7% (both fail F2), Curve PYUSD-crvUSD 10.5%.
- **Test queue (90-day realised):** Bluefin USDSUI-USDC 11.5% (#203 FAIL), Ember USDC 11.5% (#588 FAIL), Morpho BITMXN 9.1%. All below the 12% bar, so no new test even if unparked.
- **Topstep, material:** since 15 Dec new traders in Malaysia and the other "Elevated Business Risk Regions" can buy Challenges only (up to 5 of each type a month), no Trading Combines or resets. "Already active with Topstep? You're not affected." (help.topstep.com 8284116; Malaysia absent in the 16 Dec run, present from 17 Dec.) The 50K figures stand only for someone who joined before 15 Dec. Missed for 9 days: the check-ins looked at rule and price wording, not at country lists.
- **Lucid, material:** the crypto payout method (BTC, ETH, LTC, USDT, USDC) disappeared from "Payout Methods" between the 17 and 18 Dec runs. Left for international traders: WorkMarket (bank transfer or PayPal) and Echlon (staged roll-out). Follow-up 26 Dec (Jx: check these now): live Topstep and Lucid pages re-read, same text; Malaysia is not on Lucid's restricted list. WorkMarket's Hyperwallet table (workmarket.zendesk.com 31431909954455, read through web search only, the site blocks automated readers, table about 170 days old) lists Malaysia, bank account, MYR, RM1 to RM200,000, RM24.25 plus 2-3% FX; settlement 1 to 12 days. Several third-party sites say Lucid had already stopped crypto for Malaysia, China, Hong Kong, Taiwan and Singapore on 26 Aug 2026. Echlon covers UK, Germany, Spain (third-party). No first-hand Malaysian payout report found.
- **Other firms in the tables:** no rule change found on the crawled pages of WSFunded, Blueberry, Audacity and FXIFY (Pay Later text matches the model: 8% trailing, 7 profitable days, $50 minimum). BrightFunded changed only its Instant and futures products, The Trading Pit only its Stocks product. FundingPips, AIFO, CMC, Venus and Elevate are not in this crawl. Several WSFunded and Finotive pages are new to the crawl, so there is no earlier copy to compare.
- **DayTraders (not in the plan):** the EOD evaluation drawdown now keeps trailing and never stops at the start; Pro activation is a one-time $5.
- **Automation policy:** no firm newly allows bots. Top One Futures now bans bots, EAs and automated systems in its terms (already manual-only here). QT Funded: EAs only with written approval in advance.
- **Malaysia elsewhere:** FundedNext still restricts it (terms page, 25 Dec).
- **Promos (not used in any figure):** Topstep referral 50% until 31 Dec, FFN 70% with NEXUS, BrightFunded 35%.
- **Tests:** none. **Flag to Jx: no non-prop flag;** the Topstep and Lucid changes are reported as rule changes.

## Radar week 4 (2026-12-12)

Non-prop work is parked by Jx (2026-12-07), so steps 1, 3 and 4 (scanner fixes, test queue, near-miss review) were
not run; the daily radar kept running (7 runs, 5–11 Dec, all succeeded). Only the prop-firm review (step 2) was done.

- **Plan firms.** Lucid: one wording change, "New Live Structure" (16558826, 9 Dec): the live bonus still needs 20
  trading days at 90/10 and now warns that "contract flipping" may forfeit it (recorded in NOTES_JX 9 Dec; the bonus
  never pays in the backtest, so the plan is unchanged). All other Lucid diffs are "Updated over N weeks ago" stamps.
  Topstep: 50% off until 31 Dec (help.topstep.com 14289835), static Trading Combines / Challenge pages; Topstep stays
  out of the plan. DayTraders: payouts-page amounts and new S2F pages (not in the plan).
- **Automation policy.** No written change at any tracked firm; docs/radar/prop_firms.csv unchanged.
- **Also this week (prop):** NinjaTrader's own pages: Lucid evaluations bought with NinjaTrader Prop as the platform get
  50% off two (new traders) and come with the NinjaTrader login (NOTES_JX NTLICENCE).
- **Tests:** none (non-prop parked). **Flag to Jx:** no flag.

## Radar week 3 (2026-12-05, written 2026-12-07)

**Runs:**
- Daily radar runs succeeded on 3, 4, 5 and 6 Dec. No scanner bug needed fixing.
- **Mechanical fixes this week, outside the radar:**
  - `scripts/forward_804b.py` crashed on every run since 1 Dec: empty text columns load as float in pandas 3. Fixed,
    so the SEER Dutch tender now gets its entry.
  - The live bot's startup message: CrossTrade's "account inactive" now reads as an expired subscription, not as a
    NinjaTrader or network problem.

**Counts (2026-12-06 run):**
- 1,206 reward pools, 670 Merkl campaigns, 60 governance hits;
- 1,888 of 1,936 pages fetched;
- 73 candidates ranked, 17 with all five filter parts verified (week 2: 86 / 16);
- near-miss table 26,013 rows (cumulative).

**Top by reward APR on competing capital** (all stablecoin, Malaysia unverified-onchain):
- Morpho USD3l/USDC 20.0% (new, F1/F2 unverified);
- Stake DAO PYUSD-crvUSD 18.0% (fails F2);
- Mento AUSD-USDM 17.2% and Morpho SARGT 17.0% (both fail F1/F2).
- Everything else is ≤ 11%.

**Test queue** (addendum 3, 90-day realised):
- Ember USDC 15.96%: already FAIL in #588.
- Bluefin USDSUI-USDC 14.27%: already tested in #203.
- Morpho BITMXN 8.93%: below the 12% bar.
- **No new test.**

**Prop-firm page diffs:**
- **Topstep LFA page (5 Dec):** sentences reordered only. "20% available at Live activation, rest unlocks in 25% steps"
  is the same rule as before. No re-pricing.
- **TopstepX API (5 Dec, new text):** an API bot session has its own market-data stream next to the browser. A second
  API-key session for the same user takes over MarketHub.
  - Our bridge reads bars over REST (`History/retrieveBars`), not MarketHub, so this does not affect it.
  - Note for go-live: still run one bot process per Topstep user.
- **TopstepX devices (5 Dec):** a second device no longer logs out the first. Its market data pauses instead, and
  orders on the paused device are blocked, except closing.
- **Topstep trade copier (4 Dec):** now also allowed on Challenge accounts. Labs drop size is now based on accounts that
  took a payout (3 Dec).
- **Topstep terms (1 Dec):** "Challenge Account" now also covers other evaluation-challenge programmes. Wording only.
- **Lucid:** only "updated N weeks ago" stamps changed. The home page returns 403 to the radar (not worked around).

**Promos:**
- Topstep's referral code gives 50% off until **7 Dec** (today; standard 15%).
- FFN 70% off with NEXUS. #849 B also needs a no-activation-fee promo at the same time, which is not on the page, so
  it stays closed.

**Flag to Jx: none.**

## Radar week 2 (2026-11-28)
**Runs:** every radar run of the week succeeded (scheduled daily plus push-triggered; the scheduled ones fire around 11:00 UTC,
not 02:41, because of GitHub's queue). No scanner bug needed fixing. The one code fix of the week (N13 empty-log key concat) was
found by a synthetic test before go-live and is recorded with N13.

**Counts (2026-11-28 run):**
- 1,273 reward pools, 695 Merkl campaigns, 58 governance hits;
- 1,822 of 1,867 pages fetched;
- 86 candidates ranked, 16 with all five filter parts verified (week 1: 92 / 17);
- near-miss table 14,931 rows (cumulative; 13,972 below threshold).
- About 23 rows disappeared from their source during the week.

**Top 10 by reward APR on competing capital** (all stablecoin, all Malaysia unverified-onchain):
1. Curve BOLD-LUSD 24.2% (new; fails F1);
2. Stake DAO BOLD-USDC 23.5% (new; fails F2);
3. Curve BOLD-USDC 22.4% (passes F1/F2; $12.8M);
4. Stake DAO PYUSD-crvUSD 20.2% (new);
5. Mento AUSD-USDM (Monad) 14.4%;
6. Convex frxUSD-msUSD 10.1%;
7. Morpho Re7 coUSDC 10.0%;
8. Convex frxUSD-dUSD 9.6%;
9. Morpho BITMXN (Base) 9.3%;
10. Stake DAO evaUSDT-evaUSDC 9.0%.

**New this week:** the Liquity v2 BOLD pools on Curve/Stake DAO and the PYUSD-crvUSD gauge. Today's APRs only; addendum 3 ranks
the queue by 90-day realised yield, which put none of them in the top 3.

**Tests:**
- **#588 Ember USDC vault (Sui), the only new queue item** (Bluefin #203 and Dolomite #202 were already tested): **FAIL**.
  Half 1 10.9% < 12%, half 2 15.3%. $1.3K/yr on $10K (`docs/PREREG_INCENTIVES_W2_20261128.md`).
- **Monthly near-miss review:** not due until the first full month (2026-12-21).

**Prop-firm page diffs (automation wording):**
- **Goat Funded Futures (2026-11-26):** bots allowed on EOD / 1-Day-Pass / Flex / Instant Classic only for "your own automated
  strategies ... as long as they reflect your own trading". The new "GOAT Daily" plan (renamed from Daily Payouts) and Instant Lite
  are manual only. Registry relabelled `full_bots_own_strategy` (usable only while the strategy owner holds the account). Rules are
  unchanged, so no re-pricing (Goat Flex 50K was already below Topstep).
- **BrightFunded** now advertises CME futures (one phase, 6% target, no daily loss limit). No automation sentence is readable, so it
  stays `unclear` and unpriced.
- **Other diffs** were Black Friday codes: Funded Futures Family 60% off S2F; TTP BF40 on Challenges and Instant Accounts ≥ $10K;
  Blue Guardian 35% (BLACK); Alpha Futures and BrightFunded codes; MFFU now prints "39.2% of participants who reached the simulated
  Funded Stage earned at least one payout". None names a product in `docs/radar/prop_breakeven.csv` at a price below its break-even.
- TTP's consistency text changed only in how it is worded by account creation date (CFD products).

**Flag to Jx: none.**

## Radar week 1 (2026-11-21)
**Built** (`docs/PREREG_RADAR_20261121.md`, CANDIDATES #200): daily GitHub Actions job (`.github/workflows/radar.yml`, 02:41 UTC) running
`scripts/radar.py`. The sandbox cannot reach any source; Actions (US servers) collects. Sources: DefiLlama pools + protocols, Merkl live
campaigns, Snapshot proposals (45 days), 53 prop-firm sites crawled two levels into their help centres (1,317 pages), 3 directories
(+ sitemaps: propfirmmatch 18,771 URLs, saveonpropfirms 527), 16 venue docs pages, 8 SDK release feeds. Pages are diffed day to day
(31 pages already changed between today's runs, e.g. E8 Markets). Everything is in one candidate table; every removal is in the near-miss table.

**Baseline sweep (latest run):** 1,295 reward pools + 714 Merkl campaigns + 67 incentive votes → 92 pass threshold, quality, F3–F5 and
Malaysia → 17 with all five filter parts verified; 2,147 near-misses with reasons (1,377 below threshold, 260 DefiLlama outliers,
~360 price exposure (F4), ~70 TVL < $1M (F5), 24 reward not persistent, 18 not long-lived). Known gaps: Polymarket (US geoblock), Tally
(needs key), JS-only pages (Apex/Lucid/Tradeify/ETF/Aqua return 403 to the runner; Phidias/Top One/Blue Guardian prices load by script).

**Week-1 tests (#201–#203, `docs/PREREG_INCENTIVES_W1_20261121.md`): all FAIL.** Lista stables killed at Stage 1 (4.6%/yr net; today's
10.6% reward was a spike), Dolomite killed at Stage 1 (6.4%/yr), Bluefin USDSUI-USDC earned 22.9% / 16.3% net by half but hit the
pre-registered loss-event proxy (TVL fell to 32% of its 7-day high) → near-miss. Lesson, pre-registered as addendum 3: rank the queue by
90-day realised yield, not today's APR. Even the best case was ~$2K/yr per $10K, under one Topstep slot.

**Prop-firm sweep** (`docs/radar/prop_firms.csv`, pricing `scripts/radar_price.py`, raw `docs/jx_runs/radar_price_20261121.txt`):
- Full bots allowed (own pages): Topstep, Lucid, MFFU, TradeDay (inside platforms), Bulenox, TFD, Tradeify (conditional), HyroTrader (crypto);
  CFD: Audacity, Alpha Capital, Goat (NQ strategy not portable).
- **Alert-assisted (bots banned, manual / semi-automated allowed): Blue Guardian, Phidias** (both explicitly allow semi-automated with active
  management), **Alpha Futures, Top One Futures** (ban automation only). Banned outright on CFD: Maven, Lux.
- **FundedNext: its crawled terms now say bots "not expressly authorised" and "systematic execution ... based on external signals" may be
  prohibited** — conflicts with the help-page reading in PREREG_FUNDEDNEXT; moved to `unclear` (matters for workstream A, which had already
  dropped it).
- Pricing, 3-min manual delay: **Alpha Futures Standard 50K $40,155 real / $8,998 coin flip (81% profitable) / dip −$4,773**; Topstep at the
  same delay $37,348 / $14,701 / −$3,094. Not flagged: the pre-registered dip limit is −$4,641 (missed by $132). Blue Guardian Elite 50K
  priced only as a sensitivity (price unreadable): $43.9K / $37.4K real at $141 / $350. Phidias, Top One: rules incomplete in crawled pages.
- All existing models re-priced identically to the ledger (FTMO Pro differs only by $900→$800 scaling vs re-simulation).

**Flag to Jx: none.** Nothing passed the filter and a full pre-registered test.

**Week-2 queue (first run on/after 2026-11-28, addendum 3 ranking):** current top verified row after the protocol-family age fix is Curve
BOLD-USDC (39.9% reward APR, $8.6M TVL); it will be queued only if its 90-day realised yield ranks it top-3.
For workstream A (not acted on here): Alpha Futures Standard 50K could be a manual-entry slot (real net above Topstep at the same delay),
needs a person at the screen 22:30–00:30 MYT and the copy/third-party-signal clauses read by hand.

## Radar update (2026-11-21, afternoon): new firms priced, non-prop fallback tests
**New firms.** Sitemaps of propfirmmatch and saveonpropfirms gave 20 futures firms not on the watch list; their own help centres were
crawled. Priced (rules from own pages, prices from directories = third-party):
- **FuturesElite Elite 50K, manual entry 3 min late: $31,071 real / $5,903 coin flip (79%) / dip −$2,560 → meets the pre-registered
  "extra slot" flag** (Topstep at the same delay: $37,348 / $14,701 / −$3,094). Fragile: at $160 → $28.0K / $2.4K; at $200 → $24.2K / −$2.2K.
  The first run ($44,000) used an assumed funded lock and was corrected from FuturesElite's own page before reporting (addendum 6).
- Goat Flex 50K (bots): $23,784 / −$3,419; Blueberry Ascent 50K (bots, self-built only): $23,397 / −$4,016. Both below Topstep.
- Bot policy (directory text, third-party) for the rest: bots allowed at BluSky, DayTraders, Funded Futures Network, Finotive, The Trading Pit,
  IQ Capital / Traders Launch (conditions); manual only at Purdia, AquaFunded, Hola Prime, YLOS, The5ers Futures. Their 50K rules or prices
  were not readable, so not priced. Several firms allow only bots running "your own strategy": usable only while the friend holds the accounts.
**Non-prop fallback tests (`docs/PREREG_FALLBACK_20261121.md`): both FAIL.** Stablecoin yield rotation −6.5% / 4.8% by half after loss stress
(the highest yields are the pools that collapse); Hyperliquid HLP 27.7% / 7.9% by half (near-miss, yield falling).
**Flag to Jx:** FuturesElite passes the prop-firm pricing flag (not a non-prop opportunity); it needs the price confirmed and a person placing
trades by hand within 3 minutes. No non-prop flag.

## Radar update (2026-11-21, evening): more mechanisms, a process mistake, prop-firm monthly view
**Process mistake (mine), now fixed.** CLAUDE.md says Stage 1 runs "on the cheapest small slice of data". I fetched full two-year histories
before piloting, so ideas killed at Stage 1 still cost the whole GitHub Actions fetch (up to 1.5 h). Fixed in PREREG_RADAR addendum 7:
Stage 0.5 ceiling check from data already in the repo (`scripts/ceiling_20261121.py`), pilot-first fetches, batched jobs.
**Mechanism sweep** (`docs/IDEAS_SWEEP_20261121.md`): 40 mechanisms listed with Stage-0 checks; 9 fail Malaysia/filter at desk check.
**Results since the afternoon:**
- #207 new stablecoin reward programmes, first 30 days: FAIL at Stage 1 (−61.7%/yr with loss stress; 1.9%/yr even without, below Aave).
- #210 ten named stablecoin programmes held (sUSDe, bUSD0, sUSDf, Sky, Spark, Maple, Pendle, Liquity, Felix, HL Earn): all FAIL; 8–13% in
  2024–25, 3–5% in 2025–26.
- #217 best-venue DeFi funding carry: Stage 0.5 KILL (ceiling 7.8%).
- Queued (data fetching): #208 funding gaps, #209 paid-to-borrow loops, #211 Pendle PTs incl. expired, #212 hedged staking, #213 hedged farming,
  #214 hedged governance-token yields (ceiling 25%: yCRV), #216 gold carry, #219 correlated-pair loops.
**Prop-firm monthly view** (`docs/jx_runs/radar_monthly_20261121.txt`): average $/month 2016–26 Topstep $341, Alpha Std (3-min manual) $309,
Lucid $289, TradeDay $85 $274, MFFU $265, FuturesElite (3-min) $239; payouts land in only ~1 month in 5; last 24 months ~3× the 10-year average.

## Radar update (2026-11-21, night): verdicts for the 16 queued tests — no pass, no flag
| # | idea | verdict |
|---|---|---|
| 209 | paid-to-borrow stable loops | survives ceiling (11.4%); not testable further (borrow history paywalled, HTTP 402) |
| 211 | Pendle PTs to maturity | FAIL Stage 1 (−7.0%; apxUSD depeg) |
| 212 | hedged liquid staking | FAIL Stage 1 (churn costs; buy-and-hold also < 8% in year 2) |
| 213 | hedged reward farming | FAIL Stage 1 |
| 214 | hedged governance-token yields | FAIL: passed the fee-APY rule, but wrappers lost 40–60% vs CRV |
| 216 | gold carry (PAXG) | FAIL (7.1% / 5.1%) |
| 219 | correlated-pair loops | KILL at ceiling (6.8%) |
| 220 | hedged JLP | not testable (no history) |
| 221 | hedged GMX GM | FAIL: passed fee-APY rule, real GM prices 3.6% / 3.2% |
| 222 | dYdX MegaVault | FAIL (67 days of history) |
| 223 | Lighter LLP | not testable (no history) |
| 224 | stable-pair DEX LPs | FAIL Stage 1 (−12%) |
| 225 | Gains/trader-counterparty vaults | FAIL on primary rule (equal-weight 10.7% / 13.2%, ~$2.5M capacity) |
| 227 | other savings rates | FAIL |
| 228 | hedged TRX energy / SKY staking | TRX KILL; SKY 12.9% / 16.9% but only 112 days → FAIL, re-test ≈ 2027-01-07 |
| 229 | hedged native staking | ATOM KILL; INJ ceiling 12.1% but no APR history → not testable |
Lesson: two apparent passes (#214, #221) came from DefiLlama "APY" fields that leave out the price of the token earning the yield; the robustness
checks (real token prices) removed both. Watch list: #228 SKY (re-test at 180 days), #209 Dolomite loops, #229 INJ, #205 HLP, #225 Gains.

## Radar update (2026-11-22): new prop-firm structures found and priced
| # | product | bots / manual | result vs Topstep 50K ($44,359 real / $18,046 coin flip) |
|---|---|---|---|
| **233** | **The Trading Pit Futures Prime 50K** | bots (own T&C), Malaysia OK, Level 1 data free | **$46,597 real / $14,016 coin flip (95%) / dip −$4,884 at $99 (price verified on TTP's own page) → FLAG** (fails at ≥ $149) |
| 236 | DayTraders EOD 50K | bots (own help centre), 100% split, 5 accounts | price unreadable: at $99 $48,602 / $13,511; at $199 $36,802 / −$4,406 → confirm price |
| 206 | FuturesElite Elite 50K | manual (3-min) | $33,645 / $9,121 (91%) with its own $89 reset → flagged (purchase price $128 third-party) |
| 231 | MFFU Builder 50K (new plan, caught by the radar diff) | bots, 1 account | $153: $25,323 / $2,022; with the 30% code $107: $32,453 / $9,759 |
| 232 | MFFU Studio (static MLL, withdraw any time) | bots | not flagged (coin flip negative: 2:1 target-to-loss evaluation) |
| 234 | Traders Launch 100K / 200K | bots (pre-approval) | not flagged (1% drawdown too tight) |
| 235 | TTP Futures Prime 150K | bots | not flagged ($43.7K / −$6.6K) |
**Flag to Jx (passes the prop-firm sweep rule on verified rules and price): The Trading Pit Futures Prime 50K** — an additional automated slot
alongside Topstep. Before buying: confirm one account per person limits, the 30-day challenge window (modelled), and that the friend's bot runs
on the friend's own TTP account (TTP bans the same EA used by multiple traders).

## Radar update (2026-11-22, later): 22 more prop products (#237–#258, PREREG_RADAR addendum 14; re-run identical)
**Flagged on registered prices:** TTP Futures Prime 50K with its own $79 reset — **$49,057 real / $16,960 coin flip (97%) / dip −$3,884**
(Topstep 50K: $44,359 / $18,046 / −$3,520); FuturesElite Nitro 50K, manual entry 3 min late, $152 (directory price) — $48,463 / $15,373 / −$4,331
(its funded drawdown is intraday, modelled end-of-day → optimistic).
**Would flag if the unread price is near the low bracket (sensitivity, not flagged):** TTP Futures Instant 50K ($299), LucidDaily 50K ($99),
MFFU Pro 50K ($127), DayTraders S2F 50K ($199), FuturesElite Prime 50K ($129 and $229), FuturesElite Instant 50K ($199 and $349: $102–115K real,
looks too good → verify first), Blue Guardian Reserve 50K ($150). Blue Guardian Direct 50K misses only on the dip rule.
**Not flagged:** TTP Prime 100K, Goat 1-Day 50K/100K, Goat EOD, all Alpha Zero/Advanced/Direct/Standard-100K, MFFU Pro One-Day, LucidDirect.
**Pattern:** instant (no-evaluation) accounts with one-time fees and 90–100% splits score very high in the model: each is a cheap ticket whose
payout chance is high for this bot. Their real prices (mostly script-loaded) decide everything — confirming 6 prices would settle 8 products.

## Radar update (2026-11-22, evening): batch 6 — 20 more non-prop mechanisms (#259–#278)
One narrow pass, not robust: **#276 hedged native HYPE staking** (24.9% / 9.2% by half on the registered rule; 6.5–8.2% in year 2 without the
assumed staking yield or at 2× leverage; essentially HYPE funding carry, which fell from 117% to ~10%). Everything else failed or is not testable:
zero-fee-venue funding gaps and carry (Lighter) lost money in the 31-day pilot; junior/senior tranches and new-chain incentives collapsed; Votium
bribes are swamped by CVX's −52%/yr; RWA (3.9%), CME basis (2.6%) and reverse carry (6.3%) die at the ceiling; Drift/Umbrella/Paradex lack data.
No flag to Jx (#276 is reported as marginal; a 3× short on HYPE also carries unmeasured liquidation risk).

## Refinement results (2026-11-22): configuration changes, year-1 design / year-2 test
**Found a bug in my own #208 script: fees were charged twice.** Corrected, the original cross-venue funding-gap rule PASSES (20.3% / 11.9% by half,
no losing month, ~$6.4K/yr on $40K) — but it is fragile: it fails at 2× fees, needs the Aevo pairs (HL–dYdX alone fails), and entry/exit price
differences, slippage and collateral moves are not modelled. Refinement passes: R1 funding gaps with maker fees (24.9% / 17.1%), R5 hedged HYPE staking
(23.4% / 9.3%, marginal), R6 Gains vaults equal-weight (11.6% / 9.8%, ~$2–3M capacity; price check pending). Failures with every configuration:
GM pools (best hedge ratio flips sign between years — classic overfitting the protocol caught), stable-yield selection, new-reward programmes,
conditional carry. **First non-prop candidates worth a small live pilot: #208 funding gaps (needs an execution-cost pilot on Aevo), then #225 Gains.**

## Walk-forward retest (2026-11-22): 16 ideas, 12–270 configurations each
Method: every month, use whichever configuration did best over the previous 6 months; 18 out-of-sample months. Three survive:
**funding gaps (#208)** 12.8% / 18.2% (but only with maker fees; taker-only fails the 1.5× cost check), **hedged HYPE staking (#276)** 15.0% / 8.7%,
**Gains vaults (#225)** 9.6% / 14.1% (tiny capacity). Everything else fails with every configuration: stablecoin-yield selection, stable LPs,
savings rates, new-chain and new-reward programmes, GM pools, carry, hedged staking. These three are the only non-prop ideas worth a live pilot;
each pilot costs money → Jx decides.

## 2026-11-22 — batch 7: three of the four survivors fail their checks
- **Funding gaps (#208)**: the free paper execution test (647 order books, 3 hours) shows a $10K market order costs 55 bps per side on Aevo and
  23 on dYdX, vs a 2.5-bps budget; the top of book holds ~$2.9K on Aevo. The modelled return is not reachable at useful size. A live pilot would
  only confirm this → **no longer recommended for a paid pilot.**
- **Gains vaults (#225)**: the real gUSDC price fell 1.180 → 1.119 over the test period; DefiLlama's APY overstated it (6.9% vs 10.7%/yr). FAIL.
- **Pendle (#211)** with all 344 expired markets: FAIL (0.8% / 7.9%).
- **Hedged HYPE (#276)**: liquidation check pending (HYPE candles in the batch-8 run).
- Batch 8 (12 new mechanisms #279–#290) pre-registered; Stage 1 pilot data being fetched.
- **#276 hedged HYPE fails with liquidations** (HYPE rose up to 124% in a week; the 3× short is liquidated 12 times; walk-forward 13.6% / −8.9%).
  All four walk-forward survivors have now failed their follow-up checks.
- **Batch 8 Stage 1:** 2 of 12 continue: #280 Deribit↔HL funding gaps (12.7% in the pilot) and #288 Hyperliquid user vaults (27.3%, but −24% in
  October, survivorship). 4 killed (#281 cash-and-carry 2.6%, #282 short straddles −31%, #284 HIP-3 gaps −2%, #285 Kamino loops −4%).
  6 not testable (Drift, Boros, Aave, Morpho ×2, Orderly: no data). Stage 2 + repair probes fetching (`batch8s`).

## 2026-11-22 — sweep 2 (24 Topstep-shaped mechanisms, #296–#319)
List and desk checks: `docs/IDEAS_SWEEP2_20261122.md`; tests: `docs/PREREG_BATCH10_20261122.md`. So far: #300 stock-perp carry and #314
index-perp carry KILL; #298 sale-window buying (prop side) roughly doubles the number of products meeting the flag rule at 40% off (optimistic:
resets discounted too). recycle.py gained an optional two-phase evaluation and fee refund (for the CFD firms in #296); tests pass.

## 2026-11-22 — the 22 queued ideas: verdicts
Failed: #280 (execution), #288, #291, #292, #293, #294, #295, #301, #302, #305 (artefact), #320, #322, #325. **Passed the registered test: #303
S&P 500 additions** (+3.90% per event, t 2.97; quarterly-only +3.49%, t 2.36), but F4 fails (stock risk, not capped), so it is a near-miss under
the five-part filter. Open: #324 (needs share prices). Not tested / not testable / not completed: #296, #297, #304, #306, #307, #308, #321.

## 2026-11-22 — correction: #303 fails (look-ahead); sweep 4 verdicts
S&P's own announcement dates show the registered #303 entry (5 trading days before inclusion) was before the announcement for 13 of 20 dated
additions. Buying after the announcement earns +0.17% per event (t 0.15). **No non-prop idea has passed a full test.** Sweep 4: #334 Coinbase
listing short FAIL, #335 buyback rotation FAIL, #337 deletions KILL, #339 tokenised gold open but not credible as measured, 7 not testable
(memecoin history limited to about 2 days by pump.fun's API; no index-token NAV, spin-off list, Nasdaq-100 change table or ETF list; 2 unlocks).

## 2026-11-23 — futures factors (#350–#354, Databento) and the research report
- **#351 futures cross-sectional momentum passes the registered full test** (20.72%/yr walk-forward 2016–26, halves 26.94% / 14.97%, costs ×1.5
  20.20%, worst drawdown −22.3% vs SPY −23.9%). First non-prop pass in the repo. #350 trend/carry, #352 value, #353 skew, #354 multi-factor FAIL.
  A mechanical bug (5-year window sliced to empty) was fixed before the final run; #351 was unaffected.
- **#351b: not usable at Jx's size.** With whole micro contracts on the 13 markets a small account can trade, $15K and $50K fail (second half
  3.08% / 7.89%); even fractional sizing on those 13 markets fails. The edge needs the full universe (full-size rates and FX), so ~$250K+, for
  ~15–20%/yr. That is a standard managed-futures premium, not a prop-like return.
- **Research report** `reports/Non prop high return alternatives.md` (notes in `research_notes/Non prop high return alternatives/`): across
  crypto, TradFi, protocol-paid roles, Malaysian promotions and DePIN, nothing shows repeatable > 100%/yr on small capital. Closest: liquidation
  bonuses (workstream B shadow test), hedged points farming (one-off episodes, #360 not measurable), CoW solving and Across relaying (measurable
  from on-chain data: registered next as #361 / #362).


## 2026-11-23 — #361–#364: protocol-paid roles and the "losers pay" house side
- **#362 Across relaying KILL**: October 2026 on Base + Arbitrum, 276K fills, $257M volume, $69.8K total spread (2.72 bps) across 45 relayers,
  top 5 = 95%; 6th-ranked $8,790/yr upper bound.
- **#363 hedged JLP KILL** (Jx asked whether the prop factor "failing customers fund payouts" was tested outside prop: this is its open-market
  house side). Return on capital 70.8% in 2024, 23.0% in 2025, 8.0% in 2026 (Stage 1 9.7%). Prop-like while new, then diluted by inflows —
  the same reason HLP, Gains and GMX pools pay 4–10%. A day-alignment bug was fixed and disclosed; verdicts unchanged.
- **#361 CoW solving KILL on its median rule** ($3,213/yr outside the top 5), but winner-take-most: the 10th-ranked recipient earns
  $176K–$345K/yr. **#364** (follow-up, same data, disclosed as written after #361) asked how new solvers did: the registered rule is met
  (median first-year net $129K for 2024 starters, $25.5K for 2025 starters). Many "entrants" are incumbents changing payout address;
  removing likely migrations leaves 11 genuine new teams, medians ~$96K / ~$48K. Upper bounds (teams that never won are invisible).
- **Meaning.** CoW solving is the first non-prop role where newcomers' measured income clears $15K/yr — but it is an engineering business
  (company KYC, a competitive solver, hosting), not a capped-loss ticket. Next step (registered): a no-money shadow-competition solver.
  Needs Jx's decision on who builds it. Also recorded in START_HERE: fallback plan if prop income stops.

## 2026-11-24 — #365 CoW solver gate tests (before any build)
- **Stage 0 (official docs on GitHub): no kill.** Rewards are a protocol subsidy (≤ 50% of protocol fees on the big chains, 100% on small
  ones) plus consistency rewards for good bids that lose and a quote-accuracy budget. Join via the CoW DAO bonding pool: company KYC, start on
  BNB Chain, 25% of rewards locked, 15% fee from month 7, gas float 0.2–1 ETH; no country restriction found. A free local shadow test exists
  (CoW's open-source autopilot + driver + your solver against live orders; needs Rust and an RPC endpoint).
- **Stage 1: survives** — newcomers last (45% of 2024–25 newcomers still ≥ $15K/yr), pool 60% of 2025 (bar 50%), outsiders win 22–44% of
  auctions by count; 2026 newcomers inconclusive. Warnings: top solver 50% of 2026 rewards; top 3 take 78–99% of winning *value*.
- **Next:** Stage 2 — a real solver on live auctions, no money. First step that needs no decision from Jx: run CoW's open-source example
  solver in local shadow mode and measure its gap to the actual winners.

## 2026-11-24 — radar expanded beyond prop firms (Jx request)
Nine non-prop source types added to the daily radar (`docs/PREREG_RADAR_NONPROP_20261124.md`, `scripts/radar_nonprop.py`): stablecoin
depegs, extreme Hyperliquid funding, new CoW solver payout recipients, audit-contest prize pools, governance-forum topics on incentives and
bot programmes (12 forums), new funding rounds, perp-venue volume surges, Malaysia-accessible broker/exchange promotions, and Malaysia
regulator alert lists plus bot-role docs (CoW, UniswapX, 1inch Fusion, Across, Chainlink Automation, Gelato, Bebop). Leads go to the weekly
review: dismissed with a reason here, or desk-checked and pre-registered. Lead thresholds fixed before the first run.

## 2026-11-24 — #366 CoW shadow test: not runnable without CoW's cooperation
CoW's open-source stack (autopilot shadow mode + driver + baseline solver, official Docker image) ran for 20 minutes on GitHub Actions, but
CoW's production live-auction feed answers HTTP 403 on all 11 networks (staging is open but nearly empty). Order-book access is whitelisted
by CoW. So #365 Stage 2 (does our solver win?) needs a human contact with CoW's solver team (Telegram) — Jx's or the friend's decision.
Until then CoW solving is parked as "passed all free checks; real test needs CoW access; a startup-sized project".

## 2026-11-24 — #367 who are CoW's solvers? Small teams do earn, but big firms take most
Matched payout addresses to CoW's official solver registry (89 solvers). Of the 23 recipients earning ≥ $15K/yr in 2026: 10 established
(exchanges OKX/BitGet, aggregators Kyber/0x/Barter, prop-trading firm Tokka Labs, CoW/Gnosis-run solvers) taking 29% of rewards; 6 with no
public sign of being large firms (Fractal $386K/yr, Portus $184K, Wraxyn $116K, Arc $62K, Trusted Volumes $40K, Arctic Bastion $23K) taking
9%; 7 unknown taking 61% — including the top address ($4.38M/yr, probably Barter, which started in 2023 as a 4-person team per its CEO).
Registered answer: small teams can compete (YES, with evidence), at $2K–$32K/month, not at the top.

## 2026-11-24 — CoW reply to Jx (Telegram, CoW Swap Solvers group)
"At the moment, onboarding new solvers is paused for the next weeks. We are working on shipping something in these weeks and we need the
solver team fully focused on it. Once we resume onboarding activities, we will answer each of the requests." (CoW team, quoted by Jx.)
Consequence: shadow access and onboarding wait. Meanwhile: a near-live replay test (#368: rebuild recent public auctions and run CoW's
baseline solver on them), radar N5/N9 watch CoW's forum and docs for the restart, reminder set for 2026-12-15 to follow up.

## 2026-11-24 — radar coverage: what is and is not watched
Covered: prop firms (~120 pages), DeFi reward pools / new protocols / Merkl / Snapshot, 23 governance forums, stablecoin depegs, extreme
funding, perp volume surges, CoW solver newcomers, audit contests, bot-role docs, perp maker-rebate programmes, Malaysian broker promos and
regulator lists. Not covered: airdrop/points programmes (no free reliable source; indirect via forums and volume surges), payouts of other
bot roles (UniswapX fillers, 1inch resolvers — docs only), TradFi events (odd-lot tenders parked: SEC feed needs a contact e-mail),
Malaysian bank / e-wallet sign-up promos (one-off, small), prediction markets and betting (law). Already tested and failed, so not watched:
Bursa IPO ballots (#49), thin-venue market making (#322).

## 2026-11-24 — radar review #1 (`docs/RADAR_REVIEW_20261124.md`)
All new non-prop leads reviewed: 7 stablecoin depegs dismissed (no retail 1:1 redemption, or collapsed); audit contests desk-checked as
#369 and KILLED (AI-crowded: ~$85 prize per submission in 2026 vs $451 in 2024; $250 stake per Sherlock report); 15 governance leads
dismissed, 3 kept on watch for the parked CoW plan (consistency rewards v2.2, public auction-archive mirror, BYOS track); Malaysian promos
too small (RM60-class); perp maker rebates out of reach for small accounts (Drift 0.25 bps). No new opportunity.

## 2026-11-24 — coverage audit, niche sweep, #370 crypto trend/momentum
Audit (`docs/AUDIT_ALL_AREAS_20261124.md`) found two never-measured areas: crypto trend/momentum (#370) and UniswapX fillers (#371);
desk checks #372–#381 (1inch, deBridge, Drift keepers, leveraged-ETF decay, PRS/SSPN, crypto prop, trading competitions, redemption bots,
ZK provers, UMA) all dismissed (`docs/NICHE_SWEEP_20261124.md`). **#370 FAIL**: 52 configs, walk-forward 30.8%/yr but −90.6% worst drawdown
and a losing first half; the 2025–26 windfall came from Binance-only meme pump-and-dumps, not reachable on Hyperliquid.

**#382 (Jx: "this still looks pretty good")**: the same walk-forward on Hyperliquid-listed coins only: 28.9%/yr, all from 2021 (+1,284%);
starting in 2022 leaves ×0.32 today, 2023 ×0.81, 2024 ×1.39, 2025 ×0.95; 2026 −21.5%. FAIL.

## 2026-11-24 — #371 UniswapX fillers: second niche (after CoW) to pass every free check
Arbitrum UniswapX, Aug–Oct 2026: $192M of fills ($761M/yr), one filler with 84% of volume, two August newcomers with 7.3% and 5.2%.
Measured gross spread (vs hourly mid, 46% of fills measurable): 8.62 bps volume-weighted; the newcomers kept ≈ $85K and $52K/yr gross.
Unlike CoW, filling is permissionless (no onboarding queue) and a filler can route through DEXes inside the fill (callback) without
holding inventory. Gross ≠ net (DEX/hedge costs, gas, speed race). Next registered step: a no-money filler prototype (paper fills).
CoW staging run #368: 2,072 staging auctions, 0 solutions from anyone but one → staging cannot test a solver.

**#371 update (same day):** a 10-minute live smoke test and the 50 latest orders show Arbitrum UniswapX is now an RFQ market (since
2026-06-13): every order has an exclusive filler chosen in Uniswap's off-chain quote auction and is filled within 1–3 s; quoters are
permissioned (Uniswap Labs intake form). The 36-hour paper filler was cancelled (it measured a race that no longer exists). UniswapX joins CoW
as "lucrative for approved newcomers, entry needs approval" — both parked pending Jx's decision to apply.

## 2026-11-25 — uncharted search: 28 ideas, 16 testable; two crash-liquidity edges pass out-of-sample
Ideas U1–U28 with reasons: `docs/IDEAS_UNCHARTED_20261125.md`; tests `docs/PREREG_UNCHARTED_20261125.md` (#383–#391) and
`docs/PREREG_UNCHARTED_WAVE3_20261125.md` (#392–#401); ledger UC1–UC7.
- **#389 resting bids 15% under the previous close** (Hyperliquid perps): Stage 1 +2.61%/fill, ~$18.8K/yr on $15K; **out-of-sample on
  Binance 2020–26 +1.48%/fill, t 15, 6/6 years positive**; HL drawdown −$2,480. Warning: loses in crash regimes (Binance path −$22K
  2025-09 → 2026-07). Open: forward paper (radar N10, 2026-12-01 → 2027-01-26) and a Jx margin check (resting orders may lock margin → ~$6.4K/yr).
- **#397 cascade-day reversal:** HL 26 events +3.27%; Binance 72 events +3.73%, t 2.69 → Stage 2 PASS; ~$3.7K/yr unlevered.
- #385 pre-launch perp shorts survive (small, ~$4K/yr); #383 vaults survive below bar; #384 inconclusive (6 months of pool data);
  KILL: #387 CCA (median −39%), #391 HK IPOs (−US$277/yr), #396 Binance perp launches (t 0.99); #386 not testable.
- START_HERE rewritten (11 sections: to-dos for Jx, calendar, approval-gated roles incl. #371, uncharted search, radar, test rules).

## 2026-11-25 — Jx rule: no approval-gated opportunities
Jx: "I don't want stuff that has to get approved by someone." Excluded from now on: CoW solving (#364–#368), UniswapX quoting on Arbitrum
(#371), RFQ market-maker programmes (U13), anything needing a protocol's or firm's onboarding approval. Still in scope: permissionless roles
(#417 deBridge DLN takers, #418 UniswapX open fillers on Base) and own-capital strategies (wick family). Prop firms are unaffected (buying an
evaluation is not an approval). The #371 paper run finishes on its own; its verdict is recorded but no longer acted on.

## 2026-11-26 — clarification from Jx: no-approval rule is forward-looking
The rule applies to new ideas only. #364 (CoW solving) and #371 (UniswapX quoting, Arbitrum) are **parked, not closed**: both showed
measured profit potential for approved newcomers; applying is Jx's decision. Application draft: `docs/UNISWAPX_QUOTER_APPLICATION_DRAFT.md`.

## 2026-11-26 — quality gate for every future batch (Jx: "don't do it sloppily just because you need to find ideas")
Batch C contained filler (weekend fades, ETF-hour and options-expiry patterns: no forced or paid counterparty). From now on an idea enters
a batch only if its pre-registration states, before data: (1) a named counterparty FORCED or PAID to give up value; (2) why it persists for
a small player; (3) a back-of-envelope ≥ $10K/yr on $15K; (4) ≥ ~100 events/yr; (5) execution realism checkable and verified on an
independent venue before a pass counts; (6) a genuine out-of-sample. Batches aim for 10 but are never padded. Model to copy: #389/#397
(forced liquidations → price priority guarantees fills → thousands of events → out-of-sample on 4 venues).

## 2026-11-26 — Batches F and H recorded; #468 failed confirmation
Gate as Jx calibrated it: a structural payer, free data, a venue usable from Malaysia, and a time split. $/yr is reported with every
verdict, and only passes of ≥ ~$10K/yr count toward Jx's two.

- **Batch F (#448–#457):** 2 out-of-sample passes, both small: #455 mid-month 401(k) (+0.34%, t 2.35, ~$3.2K/yr at 10× notional) and #451
  Treasury month-end extension (~$716/yr at DV01 $50). #450 missed by a hair (t 1.99, ~$4.8K/yr). The rest failed or were killed. #453
  had partial Dukascopy data (1,126 of 3,870 days).
- **Batch H (#468–#477):** 0/10.
  - #468 (funding-settlement pressure, 40 alts) passed its own Stage 2 (0.128%/settlement, t 2.29, ~$23.9K/yr) but was fragile. It
    **failed the pre-registered confirmation** on 110 unseen perps: t 1.62, and ~0 once the best 10 timestamps are dropped. On
    Hyperliquid prices it was negative.
  - It also turned out to repeat #440 (killed), which the desk check missed because of hyphenation. Keyword checks now include
    hyphen and space variants.
- **Running count of $10K+ families:** wick only (#389/#403). Still looking for two more.
- **Pattern so far:**
  - Calendar and mandated-flow ideas pass small (≤ $5K/yr at a safe size).
  - High-frequency crypto timing ideas reach $10K+ on paper, but have not replicated on unseen symbols.
- Next: Batch G remainder (fetch running), Batch I (#478–#487, mechanical clocks: FX rollover, WM/R fix, LBMA gold auction, Solana epochs,
  USO roll, Japanese ETF dividends, MSCI close, AUD month-end, delisting overreaction, January small caps).
- **Batch G (#458–#467): 0/10.** Closest: #461 funding carry (S2 16.5%/yr, t 1.49) and the #462 1st/15th recurring-buy variant (+0.87%, t 2.20, ~$7.2K/yr; report-only, below $10K).

## 2026-11-26 — paid / extra data options priced (Jx asked; nothing bought — spending needs Jx's approval)
Most untested payers need data the free sources lack (liquidations, open interest, order flow, exchange flows). Prices come from search
snippets because the sandbox cannot open the pricing pages; confirm them before buying.

| Source | What it adds | Price | Status |
|---|---|---|---|
| Binance archive `liquidationSnapshot` | every USDⓈ-M liquidation order (to 2024-03-31; COIN-M continues) | free | third-party GitHub issue reports the cut-off; not yet checked |
| Tardis.dev | tick trades, L2/L3 books, OI, funding, liquidations, 50+ venues | free for the 1st day of each month; "Solo"/"Academic" tiers (one third-party listing: Academic $49/mo) | price unverified |
| Coinalyze API | OI, funding, predicted funding, liquidation history, long/short ratio | free (attribution requested); ~40 calls/min (third-party) | needs an account key (only Jx can register) |
| CoinGlass API | liquidations, OI, funding, 80–160+ endpoints | Hobbyist $29/mo, Startup $79/mo, Professional $699/mo | history depth by plan unclear |
| CryptoQuant | exchange in/outflows, miner flows | plans ~$29–$109/mo (Advanced), Premium $799/mo; sources conflict | unverified |
| Hyperliquid S3 (requester pays) | fills/trades from 2025-03, L2 snapshots | AWS transfer costs only (likely a few $), needs an AWS account | Jx account |

Recommendation:
1. Use the free options first: the Binance liquidation archive and Tardis first-of-month days.
2. Then decide whether Coinalyze needs a key from Jx.
3. Paid tiers are worth it only if a free pilot shows a new family is plausible.
4. Liquidation data mostly deepens family 1 (wick/cascade) rather than adding a new family.

## 2026-11-26 — Batch J recorded (0/5); Batch K is the last batch for now
Jx's free Coinalyze key gave daily OI and liquidations from 2020. The five OI and liquidation ideas all failed to replicate on the unseen perps. #491 (OI flush rebound) made ~$25.6K/yr on the 40 alts but lost on the unseen perps and on Bybit. Batch K (#493–#495) is the last full-effort batch; after it, work moves to finding more prop firms that pass on the corrected model (`docs/AUDIT_PRE_LIVE_20261126.md`: LucidFlex 50K, Topstep 50K Consistency, LucidDaily $85.40).
- **Batch K (#493–#495): 0/3.** Every idea worked in 2020–22 and faded or reversed in 2023–26 on unseen data. Batch search paused (Jx); the 3-hourly batch-loop scheduled task is disabled, not deleted. The local Batch I re-fetch (Dukascopy/Solana) finishes in the background, and Batch I will be re-run and recorded when it lands.
- **Batch K part 2 (#496–#500, stronger bar per Jx): 0/5.** Ethena flows, CME basis unwind, Hyperliquid funding premium, #489 Bybit re-test and hedger-paid carry all fail; two are significant in the opposite direction. **Search C–K: ~83 ideas; only the wick family clears $10K/yr.** Paused; work moves to prop firms.
- **Batch I (#478–#487): 0/10** (FX and gold on partial data; Dukascopy throttled). Total search C–K plus I: ~93 ideas, and only the wick family clears $10K/yr.

## 2026-11-27 — Batch L (#501–#504), new family "exchange risk-parameter forced closes": 0 of 4
- Shorted coins after Binance cut leverage, delisted a perp or a margin pair, or lowered a collateral ratio. Development
  2022–24, unseen 2025–26, Hyperliquid as the Malaysia-usable venue. Full table: `docs/PREREG_BATCH_L_20261127.md`.
- **Only real effect:** perp delistings, +12.75% to the short (t 1.93). Not tradeable from Malaysia, because only 5 of 27 coins are on
  Hyperliquid (same lesson as #482).
- **Leverage cuts** looked good in 2022–24 (+3.4%, t 2.8) and reversed in 2025–26 on squeezes.
- **Collateral cuts:** nothing.
- **Process:**
  - 163 announcement bodies were rate-limited on the first fetch and re-fetched with backoff.
  - The #504 table parser was fixed before any #504 price was seen (addendum 1).

## 2026-11-27 — Batch M (#505–#508), Malaysia-tradable forced and seasonal flows: 0 of 4
- **Rebound after a perp delisting:** coins keep falling after settlement (5 events with spot prices).
- **Japanese fiscal-year-end yen buying, US tax-day selling, gold before Diwali:** all flat to negative, 2 killed at Stage 1.
- Table: `docs/PREREG_BATCH_M_20261127.md`.

## 2026-11-27 — Batch N (#509–#511), the wick rule on new Hyperliquid universes: 0 of 3
- HIP-3 stock/commodity perps, HL spot tokens and the first 30 days of new perps were all strong in development and faded out of
  sample.
- #389's own mean per fill fell from about 4–5% (2023–24) to 0.9% (2025) and 2.4% (2026). The forward paper test from 2026-12-01 decides
  whether it is still worth running.

## 2026-11-27 — Batch O (#512–#514), commodity seasonals and the HKD peg: 0 of 3
- **Grain post-harvest recovery** (corn/soy, wheat): killed in development.
- **HKD weak-side trade:** works as the peg implies (7 of 8 since 2018 positive or flat), but the move is capped near 0.6%.
  About $1.8K/yr even at $1.5M notional.

## 2026-11-27 — Batch P (#515–#518), government bonds outside the US: 0 of 4
- **JGB auction concession** (1,925 auctions): faint before 2017, gone since.
- **JGB, Bund and Gilt month-end index extension:** nothing out of sample.

## 2026-11-28 — Wick family additions: #520 passes, #519 killed
- **#520 volatility-scaled bids** (distance 4σ30, clipped 5–30%): +3.92% per fill out of sample (2025–26, t 6.6), ~3× #389's per-fill
  edge in the same period, $6.4K/yr. Same family as #389.
- **#519 resting asks above squeeze spikes:** loses (−1.15%/fill in development) and does not hedge #389.
- **Next (needs its own pre-registration before use):** a combined #389/#520 rule, and adding #520 to the forward paper test that
  starts 2026-12-01.

## 2026-11-28 — Batch WK (refine #520)
- **#522 PASS:** holding #520's fills to the next day's close gives +3.97%/fill out of sample, $8.3K/yr (above #520's $6.4K).
- **#525:** the same rule works on Binance (+2.45%/fill out of sample, t 6.5), so the forced-liquidation dip effect is not specific to
  Hyperliquid.
- **Failed:** closer bids (k = 2) are too thin; HIP-3 and HL spot fail even with volatility scaling.

## 2026-11-28 — Batch WK2: #529 (#389 + #522 on one pot) is the best non-prop result, $26.7K/yr out of sample
- **#529:** on coin-days where both fill, take #522's next-day exit instead of #389's same-day exit. 2025–26: $26,680/yr on a $15K
  pot, worst month −$417.
- **Failed:** longer holds, equal-risk sizing and skipping crash days.
- **Caveat:** 2025–26 has judged many wick variants. The forward paper test (2026-12-01 → 2027-01-26) is the real check, and its bars
  are fixed in the pre-registrations.
- No more wick refinements until it reports.

## 2026-11-28 — Batch W (#530–#531), energy hedging seasonals: 0 of 2
- **Refinery maintenance spread:** nothing.
- **Natural-gas winter premium** (short UNG Dec–Mar): +13% per winter out of sample, versus −3.5% for the April–October control, but
  too variable (t 1.25) to pass. Watch it, don't fund it.

## 2026-11-28 — Batch X (#532–#533), wick mechanism on US ETFs and FX: 0 of 2
- **US ETFs:** 4σ intraday dips keep falling into the close (−0.53%/fill out of sample).
- **FX:** looked excellent but was a Yahoo bad-print artifact (97% spike-only bars; fills on closed-market 1 January dates). Free daily
  FX lows cannot test resting-order ideas.
- The wick edge lives in crypto's 24/7 leveraged perps, not in liquid TradFi.

## 2026-11-28 — Batch Z (#534), points-farming funding subsidies: FAIL
- #208's funding-gap rule on Aster and Lighter: 14.6% → 4.1%/yr on capital (halves); the gaps closed in 2025–26.
- **Plan O–Z is finished.** New areas: 0 passes. The wick refinements (#520/#522/#529) are the only progress; #529 is in the forward
  paper test from 2026-12-01.

## 2026-11-28 — Batch NF (#535–#536), niche new markets
- **#535, new HL spot tokens:** fail; profits are one-off pumps.
- **#536, wick bids on new Aster/dYdX perps in their first 30 days:** passes the registered bar out of sample (+1.74%/fill, ~$15.4K/yr),
  but 10 fills (memecoin pumps) make all the profit.
- #536 is in the forward log (radar N13) from 2026-12-01, with a bar that requires profit without the 3 best fills.

## 2026-11-28 — Batch NF2 (#537–#540), new perps on Aster/dYdX: 0 of 4 by rule; two forward-only re-tests
- **Killed by their pre-2025 history, but strong and robust in 2025–26:**
  - #537, shorting new Aster listings for 14 days: +6.6%, t 2.84;
  - #540, shorting listings whose volume dies by day 7: +7.2%, t 3.70, positive without the best trades.
- They are re-registered as forward-only tests #541/#542 (radar N13, from 2026-12-01, judged by 2027-03-31).
- **Failed:** pump-exhaustion shorts and crash-bounce longs; both depend on a few trades.

## 2026-11-28 — Batch NF3 (#543–#546), Binance events shorted on Hyperliquid: 0 of 4
- Medians win, but squeeze tails decide the mean; G5 was solved, but the tail risk of shorting small coins remains.

## 2026-11-28 — Batch NF4 (#547–#550), Korean retail flows: 0 of 4 by rule
- **Upbit frenzy fade:** +2.28%/trade in 2025–26 (t 3.17), killed by its pre-2025 history.
- **Key finding:** alts fell against BTC across 2025–26, so every alt short looks good then. A baseline bar is added to all forward alt-short tests (#541, #542, #551).

## 2026-11-28 — Batch NF5 (#552–#555): #555 passes (small)
- Shorting HL perps on Upbit pump days (10x volume, +30%) gave +4.5%/trade out of sample, 4 points above the random alt-short baseline, positive in both periods. About $3.9K/yr; forward via N12b.

## 2026-11-28 — Batch NF6 (#556–#559), Turkish/Indonesian retail frenzies: 0 of 4
- The Korean pump-day effect (#555) does not carry over to BtcTurk or Indodax.

## 2026-11-28 — Batch NF7 (#560–#563), Korean follow-ups: 0 of 4
- #555's pump-day give-back is a 3-day effect; 7-day holds hit squeezes.

## 2026-11-28 — Batch NF8 (#564–#567), Binance leverage signals on HL: 0 of 4

## 2026-11-28 — Batch NF9 (#568–#571): #569 hourly cascade reversal passes
- Buying HL coins after a 5-sigma hourly drop and selling 4 hours later: +0.34%/trade out of sample (t 2.7), about $4.4K/yr. Forward via radar N14 from 2026-12-01.

## 2026-11-28 — Batch NF10 (#572–#575): 0 tradeable passes; warning for #569
- A clean Binance hourly re-run of the cascade reversal was positive in 2023–24 and negative in 2025–26. #569's forward test (N14) decides.

## 2026-11-28 — Batch NF11 (#576–#579), Reg SHO threshold list: 0 of 4
- Forced buy-ins don't lift these stocks; they fall. Shorting them fails G5 (no borrow).

## 2026-11-28 — Batch NF14 (#589–#597), seven untested thin perp venues: 0 of 7 testable
- #520 wick bids fail on Bluefin, Apex, Extended, Pacifica, Backpack; strong first months (Apex +16.6%) vanish once a venue matures.
- #597 (venue discount vs HL) printed PASS but entries were stale no-trade prints (89% flat bars): invalid. Drift/edgeX not reachable.

## 2026-11-28 — Batch NF15 (#598–#602), hourly cascades on four thin venues: 0 of 5
- #569's hourly bounce paid on Backpack/Extended/Apex until mid-August, then ≈ 0 on all four venues in Aug–Nov (Stage 2 −0.53% to +0.01%).
- Warning for #569's forward test (from 2026-12-01): same mechanism, same window, nothing elsewhere. #602 (venue-local cascade) had 8 events.

## 2026-11-28 — Batch NF17 (#610–#613), thin-venue dislocations vs HL: 0 of 4 valid
- #611 (trade toward HL when a thin venue sits ≥ 1.5% away) printed PASS (+1.67%, t 12.1) but is gone one hour later (−0.07%): invalid, same as #603/NF19.
- #613 venue-local funding spikes: the funding gap received (+0.12%/24h) is eaten by costs (+0.04% net, FAIL). #610/#612 too few events.

## 2026-11-28 — Batch NF16 (#603–#609), HL spot duplicate books and new venues: 0 of 5 testable valid
- #603 (buy the cheap duplicate HL spot book, sell the other) printed PASS (+1.83%, t 5.24) but the gap is gone within an hour (delayed entry +0.08%) and half the reference prints were stale: invalid, and ~$1.8K/yr capacity anyway.
- #604 stablecoin-book dips: KILL (one collapsed stable, USDUC, −58.8%). GRVT and Hibachi wick bids fail (GRVT Stage 2 −1.43%); Nado/Ethereal not reachable.

## 2026-11-28 — Batch NF18 (#614), pre-IPO perps across HIP-3 dexes and GRVT: FAIL
- OPENAI/ANTHROPIC copies sit ~5% apart and do not converge within 4–8 hours (Stage 2 −0.34%, t −4.89). #615–#618 (stock-anchored) withdrawn before data per Jx.

## 2026-11-28 — Batch NF19 (#619–#622), thin crypto copies entered one hour late: 0 of 4
- hyna vs main, HL spot vs perp, GRVT vs HL, thin-venue-only coins: after a one-hour delay the gap is ~0 before costs (GRVT −0.18% net, t −6.58).
- With NF16 #603 and NF18 #614: the cross-copy gap family is closed on hourly data.

## 2026-11-28 — Batch NF22 (#631–#634), weekly signals on HL thin spot tokens: 0 of 4
- Only ~30 HL spot tokens trade ≥ $20K/day; reversal, momentum, volume shock and dormant awakening all lose vs HYPE after 1.14% round-trip costs (Stage 2 −2.9% to −5.3%/week).

## 2026-11-28 — Batch NF23 (#635–#638), zero-fee venues: #636 Paradex wick bids PASS (small)
- #520 wick bids on Paradex at zero fees: Stage 2 +5.25%/fill (t 4.87, n 69); 61% of fills were in hours too thin for one $1,500 fill, but the executable subset still averages +5.72% (n 27). ~$1.6K/yr: real but tiny. Forward log radar N15 from 2026-12-01.
- #569 on Paradex fails (Stage 2 −0.20%). Lighter candles refuse US servers (403): not testable.

## 2026-11-28 — Batch NF24 (#639–#642), zero-fee Paradex reversals: 0 of 4
- −3σ bounce, +5σ/+3σ fades and 24h loser bounce all fail even at zero fees (three Stage 1 KILLs; #642 Stage 2 −0.05%).

## 2026-11-28 — Batch NF26 (#647–#650), capped / extreme funding received hedged: 0 of 4 robust
- Extreme funding pays the receiving side ~+0.4–0.5%/24h but the crowd unwind moves price as much; #649 (HL extreme, hedged on a thin venue) printed PASS but is −0.02% one hour later and rests on one market. Not logged.
- Sybil wallets, self-referral, trial funds and oracle/liquidation pushing were declined (rule violations / manipulation).

## 2026-11-28 — Batch NF27 (#651–#654), Aster funding snapshot: 0 of 4
- Holding the receiving side for minutes across settlement collects +0.34–0.64% funding, but price moves against the receiver by about as much (−0.25% to −0.68%); every window loses after fees. Priced in.

## 2026-11-28 — Batch NF33 (#674–#677), hourly wick bids: 0 of 4 valid
- HL hourly wick bids paid until mid-August then ~0 (same decay as NF15); Paradex hourly printed PASS but failed the registered delayed check; thin venues fail. The durable daily #529 does not carry to hourly bars.

## 2026-11-28 — Batch D7: majors dip ladder — hindsight bias caught
- Today's majors (BTC/ETH/SOL/...) at full size printed a durable pass ($13.5–15.7K/yr), but with the point-in-time top-7 (LUNA/FTT included in 2022) Stage 2 is ≈ 0 and the worst month −$7.5K to −$39K. FAIL. #529 is point-in-time by construction and capped at 1% of volume, which is why it survived LUNA.
- New rule: every D-batch universe must be point-in-time.

## 2026-11-28 — Batch NF38 (#706–#709), stop-run reversals: 0 of 4
- Buying the close after a break of the 20-day low that recovers loses (−0.6% to −1.1%/day, Stage 2). The wick edge is the fill at the wick, not the bounce.

## 2026-11-28 — Batch D6: #529 risk profile on 64 unseen months
- Binance spot 2018–19 + perps 2020–23: mean $3.0K/month, worst month −$1.5K (Feb 2019), 5% losing months, never two losing months in a row, max drawdown −$1.5K. Capital ~$15K spot or ~$5K at 3× perps. Binance volumes exceed HL (HL OOS ~$2.2K/month).

## 2026-11-28 — Batch D5: #529 on Luno MY (SC-registered) — strong per fill, tiny capacity
- Luno MYR pairs 2019–26: +5.47%/fill, positive every year, but candles have no volume (stale check impossible) and current volumes give ~$1.3K/yr. Forward via radar N19. Other MY exchanges not testable.
- NF37 liquidation-cluster bids: data readable but only 6 coins qualify (gate 20) → not feasible.

## 2026-11-28 — Batch NF36 (#699–#702), crowded-side funding traded directionally: 0 of 4
- Deeply negative funding pays longs +3.5–4.6% over 3 days, but those coins keep falling by more; no squeeze on average. The crowded-long short loses too.

## 2026-11-28 — Batch D4 (durable track): #529 durable in the 2018–19 spot era too
- Binance spot 2018–19 (crypto winter, before perps): #529 +4.52%/fill, positive both years and every regime. #529 has now held on HL 2023–26, Binance perps 2020–23 and Binance spot 2018–19. #536 is not durable in 2018–19 (flat-market loss).

## 2026-11-28 — Batch NF35 (#688–#698), #529 on 11 more venues: credible core ~$17K/yr
- Printed 7 passes summing $130K/yr, but dYdX and Paradex profits come from venue-only spikes (fills confirmed by an HL wick ~0%) → invalid. Credible: HL-confirmed fills on Aster, Extended, Backpack, Pacifica (+1.1–1.5%/fill, ~$17K/yr combined, same crash days as HL #529). Aster $71K on coins HL does not list cannot be verified from daily data → live paper log N18 from 2026-12-01.

## 2026-11-28 — Batch NF34 (#682–#685), new listings first 72 hours hourly: 2 passes (small)
- Binance hourly bids 8% under the previous hour close in a new listing's first 72h: Stage 2 +2.49%/fill (+4h exit, t 2.89) and +0.84% (same-hour exit, t 2.65). Forward on Aster/HL listings via radar N17 from 2026-12-01. Small capacity: an add-on to #536.

## 2026-11-29 — Research "Uncovered structural income areas" + Hyperliquid on the SC Malaysia investor-alert list
- **Report:** `reports/Uncovered structural income areas.md`, from five research areas:
  - crypto infrastructure roles;
  - intent solvers and market-maker programmes;
  - ethical MEV and validators;
  - audit contests, bounties and insurance;
  - Malaysia structures.
- **Finding:** no new area shows ≥ $10K/yr for a small entrant within the rules. The barriers protect incumbents (stake rank, curated
  seats, app relationships, skill gates crowded by AI).
- **Two clear $1K only on arithmetic, unmeasured:**
  - cash maker-reward programmes on small perp DEXes;
  - Nexus Mutual underwriting (about 8% APY with large tail losses).
- **Verified:** the SC Investor Alert List (as at 2026-11-03) includes Hyperliquid. Consequences are recorded in
  `docs/HANDOFF_529_GO_LIVE.md`.

## 2026-11-29 — Batch NF46: points-campaign airdrop yields crowded out (FAIL)
- Early 2024 paid 35–611%/yr on deposits (Ethena, ether.fi, EigenLayer, Renzo).
- From late 2024 it was 2–14% (Puffer, Swell, Solv, Lombard, Babylon, Resolv, Spark).
- Only "first weeks of a new campaign" would pay, and that cannot be picked in advance.

## 2026-11-29 — Batch R8: #529's historical fills were real wicks, not stray prints
- In 3,000 sampled Binance fills, the median volume traded at or below the bid was $4M, with a median of 37 minutes through the bid.

## 2026-11-29 — Batch NF45: Bittensor mining is winner-take-most (KILL)
- The median subnet pays 1% of its miners. Only SN5 and SN31 would pay a 25th-percentile newcomer more than a cheap server costs.

## 2026-11-29 — Batch R7: #529 scales roughly linearly to about $60K on HL (backtest + wick-depth check)
- Harsh fills: about 100–110% a year on the pot ($15K → $16K/yr, $30K → $32K/yr, $60K → $61K/yr). Worst month is about −12% of the
  pot.
- HL wick-hour volume (median $586K) keeps 95% of P&L at $6K fills.
- Income from #529 is a capital decision for Jx once the forward test confirms.

## 2026-11-28 — Batch R6: #529 survives the 2025–26 crash era on Binance (where #389 alone fell −$18.7K)
- +3.83%/fill, worst month −$1.2K, max drawdown −$1.3K, every half-year positive.
- The robust size is about $30K/yr (the headline $68K includes 135 micro-cap squeeze rebounds).
- #529, not #389, is the version to run.

## 2026-11-28 — S2d resolved: Hyperliquid resting orders do not reserve margin (#529 capacity stands)
- Public account data: 95 accounts with large resting orders show zero margin for them. One account holds $41.8M of bids on $11.9K
  of equity.
- The pessimistic ~$6.4K/yr case is ruled out. Only the forward test (N10, from 2026-12-01) stands between #529 and a money
  decision.

## 2026-11-28 — Batch D8 (#718–#721): Wikipedia attention, 0 of 4, closed
- Shorting after an attention spike is positive in 2022–26 in both universes (+8–13%/trade) but negative in 2020–21, with only 14–17
  trades and about $500/yr.
- Not tradeable at size, not durable.

## 2026-11-28 — Batch R5: #636 (Paradex wick bids) holds on unseen 2024–26 history
- +5.74%/fill, t 5.6, about $5.3K/yr ($3.0K without the best day). Negative only in the 2025-H2 crash half-year.
- A genuine add-on to #529 on a zero-fee venue.

## 2026-11-28 — Batch NF43 (#750–#752): hedged public token sales — a structural, issuer-subsidised edge worth pursuing
- **Mechanism:** buy the public-sale allocation at the issuer's discount. If a Hyperliquid pre-launch perp of the same token trades
  higher, short it to lock the gap, then deliver the tokens at launch.
- **2025 results:** in all 6 sale events with an HL hyperp, the hyperp was above the sale price when allocations were known.
- **Cost-lock hedge:** median +108% on the allocation, worst +18%, collateral about 2× the allocation (locked tokens valued at zero).
- **What decides it is not price data:**
  - allocation size (oversubscription);
  - Malaysia eligibility per sale (unverified);
  - about 5 events a year;
  - XPL-type outliers carry the dollars.
- **Compliance gate (addendum 1):** MegaETH revoked a $1M allocation from a buyer who planned to hedge. Hedge only where a sale's
  terms allow it. Otherwise buy only when the pre-market is ≥ 1.5× the sale price, and sell at launch (median +$554 per $1,000, 5 of 6
  positive).
- Malaysia was eligible for Plasma.
- **Next:** forward paper on new sales flagged by N11, plus Jx's KYC on Sonar/Legion/Buidlpad.

## 2026-11-28 — Batch D11 (#746–#748): weekend drift, volume-collapse short, breadth thrust, 0 of 3
- Another set of 2018–21 bull-market effects that flip or vanish in 2022–26.
- One candle-labelling bug was fixed before the verdict. The misaligned window (Sun–Mon alts lag BTC) is kept only as a
  data-selected observation.

## 2026-11-28 — Batch R4: #555 (Upbit pump-day short) is not durable
- On unseen Binance 2020–23 it loses: −5.4%/trade over 84 trades, and 2021 squeezes (−7.2% over 54) dominate.
- Downgraded to regime-dependent; no longer counted among small passes.

## 2026-11-28 — Batch D10 (#738–#740): equity-style anomalies in alt perps, 0 of 3
- High-volume premium and low volatility: killed.
- 52-week-high proximity: +1.27%/month 2022–26 (2023–26 all positive), but t 1.1. It is a momentum variant; no forward log.

## 2026-11-28 — Batch NF41 (#734–#737): GPU rental / DePIN host economics (first time measured)
- Akash A100 80GB clears the snapshot at a +94%/yr upper bound ($1.49/h, 71% allocated). Realistically it is lower: SXM4
  hardware, a host server, and a new provider's lower utilisation.
- An 8-week forward log (N21) runs to 2027-01-24, with a price-decay check.
- Vast.ai (+39%, utilisation assumed), io.net (0.5% utilisation) and Akash CPU (+27%) are killed.
- It would be a hardware business needing Jx's approval to spend. Unregistered observation: RTX PRO 6000 is 90% allocated at
  $2.21/h (logged as a diagnostic).

## 2026-11-28 — Batch R3: #683 (new-listing hourly bid, same-hour exit) holds on 713 unseen Binance listings 2023–26
- +0.46%/fill, t 3.4, positive in every listing year, about $4.2K/yr.
- #682 (+4 h exit) does not hold (t 1.7; 2026 listings negative).
- #683 stays a small add-on to #529, forward-logged as N17.

## 2026-11-28 — Batch D9 (#728–#731): Fear & Greed contrarian timing, 0 of 4
- "Buy extreme fear" made +10%/trade on BTC in 2018–21, but lost in 2022–26 (−1.7% BTC, −5.0% alt basket). Greed shorts lost too.
- It is a regime artifact. Details: `docs/PREREG_BATCH_D9_20261128.md`.

## 2026-11-28 — Batch R2: #529 size is not a constraint; #536 is fragile
- #529: the volume traded while price was at or below the bid is a median $20M per wick on Binance 2020–23, so a $1,500 order
  always fits.
- #536: needing a 2% print plus costs × 3 cuts it to $2.2K/yr (Binance) and $0.9K/yr (HL). It stays positive but small. N13
  forward log decides.

## 2026-11-28 — NF29 (HyperEVM pools vs HL book): Stage 1 pilot survives, weakly; Stage 2 forward log N20 to 2026-12-20
- The RPC retry was unusable: 54 minutes, no overlap with HL candles. That was a data failure, not a kill. Switched to GeckoTerminal trades.
- Pilot: $24.6K/yr annualised, but from only about $33 over about a day. Most of it comes from one pool's 5.5 hours, and comparing
  with HL minute closes adds timing noise.
- Not crowded by the top 3 addresses (20%).
- Stage 2 (radar N20) uses a stricter gap: the price must lie outside the HL minute's high–low range. It needs ≥ $3,600/yr over
  ≥ 14 days.

## 2026-11-28 — Batch NF39 (#714–#717): HL thin-alt timing and relative value, 0 of 4
- Tested: lead-lag after BTC moves (alts revert instead; the Stage 2 blip is a stale close), residual reversal (t 0.5), hour-of-day,
  and weekend drift (both below costs).
- Taker-paying signals on thin venues keep failing; resting-liquidity (wick) edges are the ones that survive.
- Details: `docs/PREREG_BATCH_NF39_20261128.md`.

## 2026-11-28 — Batch R1 (robustness track): #529 survives harsher fill and cost assumptions in all three eras
- Worst case (needs a 2% print through the bid, plus costs ×3) still makes +3.6% to +3.9% per fill.
- That is $16–27K/yr, 55–63% of base, in Binance spot 2018–19, Binance perps 2020–23 and HL 2023–26.
- The main sensitivity is fill depth, not fees.
- Details: `docs/PREREG_BATCH_R1_20261128.md`. Next in the rotation: NF39, then D8, then R2.

## 2026-11-28 — Batch D3 (durable track): #536 durable, #569 not
- On unseen Binance 2020-01..2023-05: #536 new-listing wick bids +2.62%/fill, positive every year (2022 +0.47%) and regime → durable (second non-prop durable edge after #529).
- #569 hourly cascade: +1.36%/fill pooled but 2022 −0.30% and flat regime −0.18%; depends on crash years → not durable.

## 2026-11-28 — Batch D1 (durable track): #529 wick rule is durable on unseen 2020–2023
- On Binance 2020-01..2023-05 (never used by any wick test; LUNA/FTT included), #529 (#389 + #522 on one pot, the rule in the forward test) is positive every year (2022 +0.85%/fill, t 2.56) and every BTC regime (bear +3.34%); pooled +4.87%/fill, t 26.2.
- The single rules are not durable (2022 or bear regimes negative). Strongest durability evidence for any non-prop edge so far; HL forward test still decides.

## 2026-11-28 — Batches NF20–NF21 (#623–#630), Bittensor subnet pools: 0 of 8, one strong near-miss
- #627 (monthly: buy the 10 subnet alphas with the best 4-week price change, TAO hedged) Stage 2 +6.93%/month, t 1.77, 70% of months up, positive without the 3 best months; fails only t ≥ 2 with 10 months. #626 largest pools +4.12%/month (t 1.77).
- Both forward-only from 2026-12-01 via radar N16 (daily live subnet snapshots); judged 2027-03-31 and 2027-06-30. Before money: yield sanity check, TAO access from Malaysia, live hedge cost. Potential ~$1K/month on ~$15K if it holds (estimate).
- #627 diagnostics: beats a random-subnet placebo (96th pct), positive at every lookback (2–8 weeks), cheap to execute; but price-only is +3.4%/month (t 0.95) and 3 subnets give 87% of profit.
- NF32: the same rule beats random in HL spot too (96th pct) but that universe bleeds −14%/month vs HYPE; in HL perps it does not beat random. Momentum looks real in thin spot/AMM universes; Bittensor is the only one where yield makes it positive.
- #627 concentration: one SN53 hold made +294% (July 2026); SN110/SN80 add more. The other 89 holds average +1.0%/month (price-only −2.8%): a right-tail momentum bet, not steady income.
- #627 yield model verified against on-chain validator dividends on 12 subnets: median model/measured 0.87 (model conservative), 95% within 0.5–2; only very young subnets are overstated. Yield half of #627 is real; concentration remains the weakness.
- NF30 Virtuals agents: too thin to test (0–5 tokens a month above $20K daily volume). Not a momentum slot.

## 2026-11-29 — R12 venue order limits vs #529 (#773)
- **Hyperliquid fits.** The strategy places ≤ 377 orders/day against a 1,000 open-order limit, and the action budget is never
  exceeded.
- **dYdX does not fit at $15K.** The equity tier allows 100 stateful orders per subaccount with $10K–100K of net collateral, but #529 needs
  a median of 358 orders/day. That cuts dYdX #529 from ~$19.6K to **~$10K/yr**. Three $10K+ subaccounts (post-hoc: 300 orders, 81%)
  or short-term orders would be needed. The planner now enforces the cap.
- **Paradex fits.** Details in `docs/PREREG_BATCH_R12_20261129.md`.

## 2026-11-29 — CoW solver status (Jx joined the public "CoW Swap Solvers" Telegram, 723 members)
- **Onboarding is still paused.** Teams are posting requests to join the shadow queue once it reopens (e.g. a new solver already live on
  Base/BNB/Arbitrum, posted 11-25).
- **A CoW team member answered "very soon" to whether CoW will run on Robinhood Chain** (11-29). A new chain could mean thinner solver
  competition at first. This comes from a chat message; it is not an official announcement.
- **Competition signal:** at least one other participant runs a UniswapX quoter and is expanding across chains and programs.
- **Next steps:**
  - Jx posts a queue request;
  - we have no CoW solver engine yet. Build one only once onboarding reopens, since the shadow queue requires a working solver
    endpoint;
  - the reminder on 2026-12-15 stands.

## 2026-11-29 — D12: #397 cascade-day reversal is NOT DURABLE (#776)
- 2018–19 spot: −0.36% over 29 events.
- 2022 perps: −4.28% over 10 events.
- The 3-day unhedged hold is a bull-market bet. #529, which exits the same or next day, stays positive in the same bear years.
- #397 is removed from `docs/EDGES_PASSED.md`.

## 2026-11-29 — D13: #555 Upbit pump-day short is NOT DURABLE (#777)
- **Unseen 2020–23:** −5.36% over 84 trades. In the 2021 mania, shorting pumps lost 7.2%.
- **Same code on 2023–26:** +7.31% (t 5.23), which confirms the pipeline.
- **Conclusion:** a regime bet, kept as a forward log only.
- **Pattern across D12/D13:** only #529 (same-day or next-day exits) survives every regime. Multi-day directional holds do not.

## 2026-11-29 — NF48: #529 on Bursa Malaysia stocks FAILS durability (#778)
- **Strong overall:** Stage 2 harsh +3.33%/fill (t 7.58).
- **Concentrated in 2019–23 and negative in 2025** (−2.52%); 2017 was also −1.45%.
- **The edge is fading,** and the data only covers survivors. Not pursued.

## 2026-11-29 — NF47: #529 on DEX-only tokens FAILS (#775)
- **Result:** −1.83%/fill (t −2.32) in 2026, even with today's surviving pools.
- **Why:** wicks on tokens without a liquidation engine are information (they keep falling), not forced-selling dislocations.
- **This confirms the re-evaluation:** #529 needs a mechanical forced seller.

## 2026-11-30 — R15: #529 on Extended / Backpack / Pacifica is NOT ROBUST (#781)
- **Result:** HL-confirmed fills lose about 0.6% under harsh fills on all three venues.
- **Consequence:** NF35's ≈ $17K/yr "credible core" is gone.
- **The #529 venue set stays:** HL, dYdX and Paradex (#636).

## 2026-11-30 — NF50 + R16: CEX perps (Kraken Futures, Bitfinex, WOO X) — no new #529 venue (#782, #783)
- Kraken Futures failed durability (2022).
- Bitfinex and WOO X passed on daily bars, but the minute check showed their profit came from venue-only prints that never traded
  size (WOO X: 12% real). Real fills are worth about $1.8K/yr each. **Dropped.**
- With this, every #529 venue that has reachable data has been tested. The usable set is **HL, dYdX and Paradex (#636)**.

## 2026-11-30 — Prediction markets (NF51–NF55) and post-cascade options (NF56): no edge
- **Polymarket** (105K markets ≥ $100K):
  - favourites are priced fairly (win ≈ price), so the spread loses;
  - certainty premium negative;
  - repricing either way loses ~10% to spread costs;
  - BTC/ETH threshold markets agree with options-implied odds (59 gaps ≥ 5 pts in 5,461 markets).
- **Deribit post-cascade straddle sale:** 12 events, −12% tail.
- **Status:** nothing to log forward. Polymarket also remains a Malaysian legal grey area, for Jx to decide.


## 2026-12-01 — #529 executor built; the backtest headline had a look-ahead; live program = #522 only (#798)
- **Built:** `tools/wick529/executor.py`, the program that actually trades #529. What it does:
  - daily cycle: cancel, book fills, exits, kill switch, plan, place;
  - deterministic order ids, so a re-run never double-places;
  - Hyperliquid tick and size rounding, and the $10 minimum;
  - an intraday capacity watcher;
  - dry run by default; live needs Jx's approval file and his key.
  - 14 unit tests.
- **Replay** (pre-registered, `docs/PREREG_529_EXECUTOR_20261201.md`): the real `cycle()` run day by day on HL daily candles
  2024-02..2026-10, harsh fills.
  - **v1** (planner's design): $8,079/yr, 53% of the engine → FAIL.
  - **v2** (capacity and kill switch matched to the engine): $8,341/yr → FAIL.
  - **Root cause:** the engine's #389/#522 merge drops the #389 lot on coin-days where #522 also filled. Those 966 lots averaged
    −0.74%, against +1.98% for shallow-only #389 fills. Live, you cannot know at the #389 fill that #522 will fill later.
  - **v3 (#522 only, registered before running):** reproduction 101% of its engine book; **live program $9,776/yr on $15K**,
    worst month −$2,432, largest drawdown −$4,998, kill switch never fired.
    - By year: 2024 +$13.9K, 2025 +$11.1K, **2026 (Jan–Oct) +$1.8K**.
- **dYdX** (R12 cap, not replayed): #522 alone $13,254 vs merge $14,504 (91%), so ~$9K after R12's real-fill haircut.
- **Restated:** HL ~$9.8K (was ~$15–16K); dYdX ~$9K (was ~$10K); A together ~$22K on ~$30K (was ~$28K).
  - Not restated, still on the merged book: the start-risk and cash-plan analyses. Their #529 parts are slightly optimistic.
- **Forward test:** the registered #529 verdict stays, but its scorer has the same look-ahead.
  - Go-live gate, registered today before any forward fill was scored: **#522 alone ≥ 30 fills and mean ≥ +1.0%**.
  - Fixed a crash in the scorer on empty logs.
- **Ledger:** EX1–EX4. **Raw output:** `docs/jx_runs/replay_529_executor_20261201*.txt`,
  `docs/jx_runs/restate_529_522only_20261201.txt`.

## 2026-12-01 (later) — #522 / #529 is NOT durable; demoted to forward test only (#798 continued)
- **Start risk, #522 alone (v3b):**
  - Binance 2020–26: deepest loss 1 in 10 **−$25,256**, worst **−$36,224** on a $15K pot; 26% of 12-month starts lose.
  - HL: 1 in 10 −$1,862.
  - Reserve by the registered rule: $25K. Pot at risk: YES.
- **Cash plan with a $5K #522 pilot:** set aside $4,000 (was $2,500); the pilot alone loses in 26% of 12-month starts.
- **Durability, by year** (`docs/jx_runs/decompose_529_20261201.txt`):
  - **#522 bad year:** Binance 2022, −5.92%/fill over 506 fills.
  - **Binance 2026:** about 0 per fill but −$32K pot-weighted (big crash-day fills lose).
  - **HL is positive every year** (2024 +8.7%, 2025 +3.2%, 2026 +3.9%/fill) but shrinking in dollars: $13.8K, $7.9K, $3.2K.
- **Why the old checks passed:** D1/D4/R6 all scored the merged book. Its look-ahead removes exactly the losing deep-day #389
  lots (Binance: 4,972 lots, −4.43%), and keeps the "#389-only" fills, which are also selected on the future.
- **Status:** forward test only. The executable go-live gate stays (#522 ≥ 30 fills, mean ≥ +1%), but a pass would not undo
  Binance 2022. Recommendation to Jx: no money into #529 / #522. Non-prop "passed" list is now empty of own-capital edges;
  what is left is prop (Topstep, Lucid) and the approval/event-gated roles (UniswapX, CoW, NF43).
- **Outputs:** `docs/jx_runs/start_risk_529_522only_20261201.txt`, `docs/jx_runs/cashplan_522only_20261201.txt`,
  `docs/jx_runs/decompose_529_20261201.txt`; each re-run identical.

## 2026-12-01 — #520 (Paradex #636) also NOT durable (v3c)
- **Binance, by year:** 2022 −3.04%/fill over 507 fills; 2025 −$3.9K and 2026 −$14.4K pot-weighted.
- **HL, by year:** positive, but shrinking: $12.7K, $6.9K, $3.4K.
- **Result:** every own-capital wick-bid edge is now forward test only. `docs/jx_runs/durability_520_20261201.txt`
  (re-run identical).

## 2026-12-01 — why #522 fades: structural decay, not the bear market (#800 FAIL)
`docs/PREREG_522_REGIME_20261201.md`, `docs/jx_runs/regime_522_20261201.txt` (re-run identical).
- **By regime:** bull is strong everywhere (+8.4% to +12.6%/fill) and bear is positive (+4.5% to +7.0%). **Flat markets lose**
  (Binance −1.55%, HL −0.39%).
- **The damage is concentrated in crash events inside sideways markets:** 2022 H2 −14.8%/fill (FTX period); 2025 H2 −6.4%,
  with median depth 47–60% through the bid.
- **Structural decay, Binance perps non-bear:** fill rate 12.2 → 6.2 per 1,000 coin-days; mean +5.27% → +0.36% (2020–24 vs
  2025–26). On HL the fill rate is about a fifth of 2024 H1.
- **#800 bear filter: FAIL** at Stage 2 (Binance 2022 still bad; start risk 1 in 10 −$21K; 2025–26 −$13.5K).
- **Answer to "will it come back":** a strong bull run brings it back for a while. The trend underneath is fewer and shallower
  wicks with smaller bounces, which no market cycle repairs. No money; forward test only.

## 2026-12-01 — NF43 audit: two of six past "wins" were selected on the future
- **What was wrong:** XPL and WLFI got their Hyperliquid pre-launch market only after their sales closed. You could not have
  known a hedge would exist when committing, and hyperps are listed for in-demand tokens.
- **Executable set:** PUMP, MON and MEGA. Cost-lock median +71% per allocation (was +108%); all three positive. MON is likely
  not open to Malaysia.
- **Forward log:** `docs/NF44_SALE_LOG.md` already requires a pre-market at commitment. Expected size: low thousands of dollars
  a year.
- **UniswapX / CoW:** no selection of this kind. The UniswapX benchmark scores every filled order live, and CoW payouts are
  recorded rewards. The known UniswapX caveat stays: we quote after the real auction.

## 2026-12-01 — search target set by Jx
- **Target:** about **$10K/yr** from global (non-Malaysia-market) own-capital edges, one edge or several combined. It replaces
  the wick family, whose executable figure was about $9.8K and falling.
- **Running now (NF58):**
  - #804 US odd-lot tender offers;
  - #805 reverse-split round-up;
  - #810 going-private odd-lot cash-outs.
  - All are pre-registered with decision-time tables and scored as one real account (CLAUDE.md rule of 2026-12-01).
- **Queued:** US closed-end fund tender offers at % of NAV; German squeeze-out compensation.

## 2026-12-01 — #804 odd-lot tender offers: FAIL by rule, but a real small edge
- **Data:** 114 scorable deals 2015–26, at a $50 tender fee.
- **Profit:** **+$258/deal** (t 3.70, 60% winners), $2,491/yr, 11 of 12 years positive.
- **Misses** the registered $3K/yr at a $0 fee by $27, and the 50%/yr ROI on peak capital (2%). One stock causes the second
  miss: White Mountains at $1,350 × 99 shares.
- **On average capital ($5.3K):** 47%/yr.
- **Next:** forward paper log of #804b (a $5K per-deal cap, designed after seeing the data, so forward-only), plus a broker
  check. Ledger NF58a.
- **New idea from the data:** #812 split-off exchange offers (odd-lot priority, stated discount).

## 2026-12-01 — NF58 results: #805 real but tiny; #810/#811/#814 blocked by delisted data
- **#805 reverse-split round-up:** +$2.95/event (t 10.5), 75% win, ROI 729% on about $30 of capital. But only about $220–320/yr:
  FAIL on the $1,500 floor.
- **#810, #811, #814 (going-private cash-outs, merger round-ups, going-private cash mergers): inconclusive.**
  - Completed deals delist the company. Free data (Yahoo, SEC's current ticker list) has no price for them, so only pending
    deals remain.
  - #814 example: 111 of 160 companies have no price; the 2 pending deals have a median spread of +36.7%.
- **To test them properly:** delisted-inclusive US daily prices, a paid data source. Only Jx can approve spending.
- **Lesson for the search:** free data covers markets with continuous listings (crypto, futures, listed stocks). For corporate
  events that end in a delisting it is blind, so desk-check the data before registering such ideas.

## 2026-12-01 — #804b forward paper log live; #803 blocked on data
- **#804b** (odd-lot tenders, $5K per-deal cap; forward-only because it was designed after seeing #804):
  - runs daily, `scripts/forward_804b.py` → `data/forward/nf58_804b_log.csv`;
  - **first live deal: Seer (SEER)**, Dutch tender $2.05–$2.35, filed 2026-11-30, entry at the 2026-12-01 close;
  - bar: mean > $0 at the $50 fee over 10 closed deals (about a year at roughly 10 deals/yr), then a broker check.
- **#803 refund-protected token sales: Stage 1 blocked.** CryptoRank returns 403 to GitHub's servers. Unblocked only if Jx exports
  CryptoRank's past-sales CSV.
- **Search status:** with the "data must survive the event" rule, the open space is continuously traded instruments. The
  candidates list shows those were covered heavily in #100–#800. New registrations need a mechanism not on the list and data
  checked first.

## 2026-12-01 — Jx's answers close #815 and park #814/#810/#811
- **#815 hedged IPO allocations: KILL (access).** No Sophisticated Investor status, no IBKR US-IPO access.
  The n=2 history was large (SpaceX +28%, Cerebras +56% locked at allocation), but it is unreachable.
- **#814, #810, #811 parked:** Jx declines a data account. Free sources drop delisted stocks, and SEC filings disclose a
  tradable price in only 40% of deals (mostly the large ones).
- **Keys:** Jx does not mind keys leaking. They are still never committed: the repo is public, and a leaked key can be used to
  spend money or get the account banned.

## 2026-12-01 — first proper multi-setting search (#816, new-listing hourly bids): FAIL at validation
- **Method (per Jx: search many settings, like the prop work):** 54 settings, split by time into search, validate and holdout;
  search t ≥ 3 plus a plateau check.
- **Search (2023–24 listings):** strong and broad. Best t 4.87, neighbours 3.2–4.9.
- **2025 listings:** t 0.98, and negative under stress. The holdout was never opened.
- **Lesson:** the multi-setting search works as a tool. The time split is what stopped a false edge.
- **The wick and new-listing families are decaying:** 2023–24 strong, 2025–26 weak.

## 2026-12-01 — #817 odd-lot tender search: consistent edge, fails ROI
- **Positive in search (t 3.05), validation (t 1.90) and holdout periods:** about $2.4K/yr.
- **Fails** the registered ROI (2% on peak capital) and concentration (top deal 35%) conditions, because of WTM's price.
- **#804b** (the $5K cap) is the live forward test.
- **Near-miss search queue:** #537/#540 new-perp fade shorts next, then #447, #455, #626/#627, #531, #462.

## 2026-12-01 — near-miss queue after the gate
- **Desk-failed:** #537/#540 (a 2025–26 regime only), #447 (ROI about 12%/yr), #626/#627 (directional and concentrated), #462
  (decayed).
- **Left for time-split searches:** #455 (mid-month 401(k) flow, futures; out of sample t 2.35, about $3.2K/yr) and #531
  (natural-gas winter premium, t 1.25).

## 2026-12-01 — near-miss review complete: no new edge
- **Of 311 candidate rows (about 800 ideas):** 46 were near-misses or forward-only. After removing the decaying wick family,
  low-yield vaults, prop and untestable rows, 7 were worth a second look.
- **Searched with time splits:**
  - #816 new-listing bids: FAIL. Search t 4.87 → 2025 t 0.98.
  - #817 odd-lot tenders: FAIL on ROI. The edge is consistent, about $2.4K/yr; the capped version is forward-tested (#804b).
- **Desk-failed by the gate:** #537/#540 (regime), #447 (ROI), #626/#627 (directional), #462 (decayed), #455 (ROI), #531 (ROI).
- **Conclusion:**
  - Under the constraints (Malaysia access, free data, no data accounts, no IPO access, ≥ 50%/yr on capital, durable), no
    own-capital non-prop edge passes.
  - What remains: prop recycling (proven), the forward tests (#804b, #522, NF43, NF40 Lighter MM) and the approval-gated roles
    (UniswapX, CoW).

## 2026-12-01 — #522 lever test (#819, BTC beta hedge): FAIL
- **Binance 2022:** −5.92% → −4.56% per fill at a full hedge, still a bad year.
- **Why:** the losses are coin-specific collapses that a BTC hedge cannot offset.
- **The remaining protection would be a coin-level filter** (e.g. skip coins with an exchange or ecosystem failure in the
  news). That is not mechanical from free data, and would be designed after seeing 2022. Not pursued.
- **#805 levers (desk):**
  - bigger splits only: total barely moves;
  - more shares: capped at one post-split share;
  - several brokers: allowed, about $0.7–1.2K/yr for 400+ orders.
  - Still not worth it.
- **#627 lever (longer lookback):** already seen (6-week t 4.24), so forward data only (radar N16).

## 2026-12-01 — prop durability research and the first new-structure sweep
- **Why prop lasts** (`docs/RESEARCH_PROP_DURABILITY_20261201.md`): the firms' revenue is evaluation fees.
  - 85–95% of evaluations fail; about 7% of buyers ever get paid.
  - Topstep 2025: 16.8% of Combines passed; about 33% of funded traders paid.
  - Our edge is the firm's pricing choice, not a market inefficiency, so competition does not erode it.
  - **Risks:** rule changes, firm failure (80–100 firms closed 2024–25), regulation (CFTC consultation reported, unverified).
  - **Response:** spread across firms, take payouts promptly, keep the rule-page watch on.
- **New-structure sweep** (`docs/NEW_STRUCTURE_SWEEP.md`): Reya maker rebates (waits on NF40), PopDEX (lottery, excluded),
  RISEx points (gate fail), token sales (NF43/NF44 log).
  - The weekly scheduled task was blocked by permission settings, so the sweep runs on request.

## 2026-12-01 — NF40 (passive market-making on zero-fee venues): FAIL at Stage 2
- Lighter's non-major markets made +1.02 bps on 11-28 and −0.74 bps on 11-30. The pass needs ≥ +0.5 bps in all 3 sessions;
  every venue has now failed at least one.
- Details: `docs/PREREG_BATCH_NF40_20261128.md`.

## 2026-12-01 — UniswapX benchmark final; NF58 on delisted prices; #529 forward
- **#371 Stage 6 (multi-source quoter benchmark, 48 h, 189 filled orders): FAST, NOT BETTER.**
  - Budget share 70.9% against Kyber alone at 66.1% (+4.8 points; the bar is +5).
  - p95 latency 271 ms. Only the latency counts as application evidence.
  - The quoter question now rests on #820, which quotes at order creation. Its interim is healthy: 22 orders, and at 3 bps a
    31.8% win share and +10.9 bps over 7 wins. That is far from the 150-order and 30-win bars.
- **NF58 on Tiingo (delisted-inclusive) prices:**
  - #814 KILL: Stage 1 completion 33%.
  - #810 FAIL: 7 deals, all won, but $271/yr.
  - Free-data going-private deals are closed. Details: `docs/PREREG_BATCH_NF58_20261201.md`.
- **#529 forward paper (from 2026-12-01):** no fills yet on day 1. The window runs to 2027-01-26.
- **Radar 2026-12-01:** three push-triggered runs succeeded. The scheduled 02:41 run had not appeared by 17:00 UTC (GitHub
  delayed it on 11-30 too). No manual dispatch was needed.

## 2026-12-01 (late) — #820 UniswapX shadow quoter, interim 37 orders
- At a 3 bps margin: wins 43.2%, mean profit after the fill **−0.29 bps** over 16 wins.
- At 1 bps: +1.68 bps over 23 wins. At 5 and 10 bps: about −12 and −11 bps (adverse selection: the orders it would win at a
  wide margin are the ones that move against it).
- Down from +10.9 bps at 22 orders. Not final (bar: 150 orders and 30 wins). Source: `data/uniswapx_shadow/uniswapx_shadow_summary.txt`.

## 2026-12-02 — #529/#522 forward dry run, day 2
- The scheduled 00:07 UTC run did not start (GitHub cron delay); dispatched by hand at 00:39 (a second run on the same day
  is a no-op).
- Cycle 2026-12-02: 0 lots, so none of day 1's 179 resting bids filled. Forward window to 2027-01-26.

## 2026-12-02 03:40 UTC — #820 interim, 49 orders
- Every margin is now negative after the fill: 1 bps −1.72 bps (31 wins), 3 bps −4.16 bps (21 wins). That's down from
  +1.68 / −0.29 at 37 orders. Trending to FAIL; the verdict still waits for 150 orders as registered.

## 2026-12-02 — Subsidised-areas check (after Jx asked)
- **Trading competitions:** already killed on 1 Dec (#801). Pools are shared by thousands of entrants playing maximum
  variance; one person can expect tens of dollars per competition.
- **Refund-protected token sales (#803 re-probe, #858):**
  - Most launchpads block GitHub's servers or are unreachable. ChainGPT Pad renders.
  - Its refund window is 1 hour or none, vesting is partial, KYC is required, allocation needs staking its token, and
    raises are small. **KILL on ROI.**
- **What remains outside prop firms:** CoW solving (onboarding paused; reminder 15 Dec), the #522 forward test (to
  26 Jan), and #820 (trending to fail). No new subsidised area worth building today.
- 2026-12-02 06:01 UTC: the scheduled NF40 Stage 2 session 3 task fired. Not run: NF40 already FAILED (it needed
  ≥ +0.5 bps in all 3 sessions; session 2 was −0.74 bps), so a third session cannot change the verdict (staged-test rule:
  kill early).

## 2026-12-03 12:40 UTC: #820 UniswapX shadow quoter, **GO to stage 1**
- **Sample:** 205 RFQ-won orders.
- **At 3 bps:** we would have won 44.4%, at +6.56 bps mean (median +3.05, 88% positive). p95 latency 276 ms.
- **Caveats:**
  - The result flipped positive only in the last session.
  - This is a shadow: about $4 per win, about $400 over 50 h.
  - Real competition response and admission are unknown.
- **Next (needs Jx):** stage 1 is the application to quote on UniswapX. Before it, a written question list (terms,
  KYC, Malaysia access, executor requirements), per the rules gate.

## 2026-12-07: #820b confirms on paper; the audit puts #820 on HOLD
- **#820b result:** 162 orders; at 3 bps: 58% wins, mean +30.86 bps, median +4.46, p95 291 ms. CONFIRM passes as
  pre-registered.
- **Audit:**
  - Every win above +50 bps takes its post-fill price from OpenOcean's quote API.
  - OpenOcean sits far above KyberSwap and ParaSwap: p90 +126 bps, and once +2,974 bps.
  - Without OpenOcean: #820b mean +1.66 bps ($56); #820 mean −42 bps (−$856), with one −2,407 bps loss.
  - The median of about +3 bps is robust in both windows.
  - Odos returned HTTP 530 on 100% of calls in both windows.
- **Verdict:** #820 is on **HOLD**. Next: #820c (`docs/PREREG_820C_UNISWAPX_EXECUTABLE_20261207.md`) scores simulated
  swaps (`eth_call` with state overrides) instead of quotes.
- **Records:** ledger UNI820B / UNI820AUD; CANDIDATES 820b.
- **Wick bids (#522) dry run:** 7 days, 1,253 resting bids, 0 fills.
- 2026-12-15 01:00 UTC CoW follow-up trigger (trig_011nqBxj3j3H6d85oZiKLfCr) fired: radar shows no CoW forum/docs post on solver onboarding or BYOS; only a TSolver bonding-pool migration draft, grant posts, and "winding down the CoW grants program". #368 stays as recorded (staging cannot test a solver). No Telegram follow-up: CoW solving is excluded (Jx: no approval-gated work) and non-prop is parked since 2026-12-07. The trigger should be disabled; left for Jx.
