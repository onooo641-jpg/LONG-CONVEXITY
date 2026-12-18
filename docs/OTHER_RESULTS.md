> **Outdated (7 Dec). The current front page is [`00_JX_START_HERE/1_DASHBOARD.md`](../00_JX_START_HERE/1_DASHBOARD.md).**

# Everything else: side tests, prop firms checked, ideas that failed (updated 2026-12-03)

The three things that matter are on [`START_HERE.md`](START_HERE.md). This page holds the rest, in short.
- **Full detail:** every test has a row in [`CANDIDATES.md`](CANDIDATES.md) and a pre-registration `PREREG_*.md`.
- **Older long version:** [`archive/START_HERE_full_20261129.md`](archive/START_HERE_full_20261129.md). Nothing was
  deleted, only moved.

## 1. Still open, but small or waiting
| # | What | Status | Where |
|---|---|---|---|
| 829 | **Jx's own session strategies** (opening-range retest, 5 Lucid accounts) | **PASS**: $13.9K/yr per 5 accounts touch, **$12.9K/yr realistic fills**, about $3–5K cash. **But** Lucid's 5 funded slots are shared with the friend's strategy, and NY streams trade opposite the friend 31–38% of the time: ask Lucid first (support Q17). | `PREREG_829_*`, #843/#850 corrections |
| 839b | A reserve evaluation per Lucid account | PASS, conditional on how Lucid handles reserves (support Q12) | `PREREG_839_*` |
| 860 | Own streams at Finotive / IQ Capital | Stage 0 pass; commission unknown (support email) | `PREREG_860_*` |
| 100 | Aave liquidation bot | Free shadow test; verdict 2026-12-19. Expected $0–$600/month for a new bot | `PREREG_LIQ_SHADOW_20261121.md` |
| 364 | CoW Protocol solver (a business) | Works for small teams, but CoW paused onboarding; reminder 2026-12-15 | `NOTES_NONPROP.md` |
| NF43 | Hedged public token sales | About 3 usable events a year; low thousands $/yr; forward log | `NF44_SALE_LOG.md` |
| 804b | US odd-lot tender offers ($5K cap) | Real but small (about $2.4K/yr); forward test | `NOTES_NONPROP.md` |
| 825/827 | Own setups at 1.0R / 1.25R | Forward paper log only | `data/forward/own822_log.csv` |
| 351 | Futures cross-sectional momentum | Passed (about 20%/yr) but needs about $250K | `PREREG_FUTURES_TREND_CARRY_20261123.md` |
| — | Daily radar (prop-firm rule pages, promos, leads) | Runs daily on GitHub | `data/radar/latest_summary.md`, `data/radar/prop_promos.md` |

## 2. Prop firms
**Usable for the friend's bot:**
| Firm | Status |
|---|---|
| Topstep 50K, Consistency path | Bots allowed in writing, Malaysia OK. 1 account first, up to 5. The rule on "coordinated trading" means Jx and the friend must not both run it there. |
| LucidFlex 50K | Qualifies (end-of-day drawdown). Needs CrossTrade ($49/mo). Friend's strategy there −9% after Lucid's scaling plan (#842). 5 accounts per household. |

**Out (and why):**
| Firm / product | Why |
|---|---|
| FuturesElite, Blue Guardian, Alpha Futures, MyFundedFutures, Goat, Tradeify, FundedNext Futures | Do not accept Malaysia |
| The Trading Pit (TTP) | Site needs a VPN in Malaysia; on the SC Malaysia alert list |
| DayTraders (EOD, S2F) | Fail after the minimum-activity rule (#847); the friend's strategy there is not structural (#857) |
| FTMO Futures / FTMO CFD, all CFD prop firms | Coin flip ≈ 0, huge dips (#296, #862) |
| TradeDay, Bulenox, Traders Launch, Blueberry | Lose or near zero |
| FFN Standard MAX | Fails after activation fee and activity rules (#849) |
| Breakout, Trade The Pool, BrightFunded, E8, Legends, BluSky | Stage 0 kill: no API, bot or Malaysia problems (#856) |
| Purdia, Phidias, NexGen, others (#861) | Ban full automation, or no site |
| 5 firms in #821 | Ban a strategy shared with another person |
| Topstep Static Combines, $3K Challenge | Fail, or blocked by the "account stacking" rule (#853/#854) |
| LucidDirect, LucidDaily as a second set | Worse, or the 5-account cap covers all Lucid products (#835/#855) |

## 3. Tests on the friend's strategy that did not beat it
| # | What | Result |
|---|---|---|
| 865 | 12 other strategies × NQ/ES/YM | None beats the friend's NQ strategy |
| 866 | Target / stop variants | 0.75R passed; superseded by W (0.5R) |
| 867 | His rules varied one at a time | Keep his originals one at a time; only combinations helped (#868) |
| 869 | 2010–15 data (never used) | **No edge in 2010–15**: the edge is post-2021, so the forward log is the guard |
| 872 | 1,000 combinations around W | Winner collapsed with a 1-minute-late entry |
| 873 | 1,000 combinations, harshest fills, +20% bar | None passes; W stays |
| 840 | Reserve Topstep Combine | +4% only |
| 857 | Friend's strategy on 5 DayTraders accounts | Money comes from his edge, not the firm's rules (coin flip ≈ 0) |

## 4. Own prop streams that failed
- **Portfolios and selection:** #822 own-strategy portfolio (Lucid's 40% rule); #823 DayTraders static; #824 prop targets;
  #832 stream pool.
- **Stacking and timing:** #830/#831 stacking (merge artefact); #833 extra windows; #838 one a day.
- **Lucid tweaks:** #844 payout threshold; #845/#846 no-NY variants; #852 payout timing.
- **Other firms:** #836/#841/#847 DayTraders; #849 FFN; #855 LucidDirect; #862 CFD firms.

## 5. Non-prop ideas that failed (about 800 ideas, 311 candidate rows)
**The one-line lesson:** open-market edges get competed down to 5–15%/yr. Above 100%/yr on small capital only appears
where someone else pays, and those spots are gated (approval, KYC, Malaysia access) or decaying.

| Area | Examples (numbers) | Why they failed |
|---|---|---|
| DeFi yields | Stablecoin rotations, lending loops, Pendle PTs, Merkl, small-pool farming, HLP/Gains vaults | Yield too low after risk, or not durable |
| Hedged crypto carry | Funding gaps across venues, basis, hedged staking | Execution costs eat it |
| Wick / new-listing family | #389, #529 (look-ahead found), #397, #385, #636, #683, #816, #800, #819 | Decaying since 2025; crash losses (see START_HERE for #522) |
| Event trades | Index additions (#303), Coinbase listings, buybacks, unlocks, SPACs, take-privates (#810/#814), reverse splits (#805) | Gone after realistic timing, or too few events |
| TradFi factors | Trend, carry, VIX roll, FX carry, option selling, risk parity | 5–15%/yr |
| Market making | NF40 Lighter MM | Failed live sessions (−0.74 bps) |
| Memecoins | #859 Pump.fun early buyers | No edge after fees; faster bots win |
| Subsidised schemes | Trading competitions (#801), launchpads (#803/#858), broker bonuses, CEX launchpools | Prize per person tiny, refunds too short, or not allowed in Malaysia |
| Excluded by rule | Prediction markets (gambling law), anything needing rule evasion, geoblock bypass, sybil wallets | Not pursued |

**More detail:**
- [`HANDOFF_NONPROP.md`](HANDOFF_NONPROP.md): why each failed;
- [`RADAR_RESULTS_SUMMARY.md`](RADAR_RESULTS_SUMMARY.md);
- [`NOTES_NONPROP.md`](NOTES_NONPROP.md): the log;
- [`EDGES_PASSED.md`](EDGES_PASSED.md): older "passed" list, superseded where START_HERE says so.

## 6. Where things live
| What | Where |
|---|---|
| Daily summaries ("welcome back") | [`docs/updates/`](updates/) |
| Running logs | [`NOTES_JX.md`](NOTES_JX.md) (prop), [`NOTES_NONPROP.md`](NOTES_NONPROP.md) |
| Every figure and its command | [`FIGURES_LEDGER.md`](FIGURES_LEDGER.md); raw outputs in `docs/jx_runs/` |
| Repo map by workstream | [`INDEX.md`](INDEX.md) |
| Rules for each test | `CLAUDE.md`; pre-registrations `docs/PREREG_*.md` |
| Going live | [`HANDOFF_GO_LIVE_CROSSTRADE.md`](HANDOFF_GO_LIVE_CROSSTRADE.md), `GO_LIVE.md`, `bridge/README.md` |
