# START HERE — every result in one place (updated 2026-11-29; non-prop rows added from the 2026-11-28/29 batches)

**Passed and profitable non-prop edges on one page: `docs/EDGES_PASSED.md`.**

**Decision 2026-11-29:** start **one Topstep 50K (Consistency path)** after a practice-account test. Bot on Jx's own PC with a UPS (no VPS).
- Review point: $850 spent with no payout yet.
- Topstep confirmed in writing: bots allowed in Combine/XFA, Malaysia eligible.
- Live call-up risk is manageable at the official ~$40K-payout average (`docs/PREREG_TOPSTEP_CALLUP_20261129.md`).
- Run one Topstep account at a time; any second account goes to Lucid.
- **NEW 2026-12-01: #828 + #829 PASS: Jx's own session strategies, 5 Lucid accounts.** Built to the prop payout shape (#826). 2021–26 backtest $15.0K/yr with about $3K cash (holdout $14.9K/yr; entries 1 minute late about $9.3K/yr). Replay gate 100%. Forward log first (20 clean sessions), then buy. `docs/PREREG_829_ES_SESSION_ORB_20261201.md`.
- **Corrections later on 2026-12-01 (#842–#846):**
  - Lucid's funded scaling plan (#842): own streams unchanged; the friend's strategy on Lucid is about −9%.
  - Lucid's move-to-live event (#843) closes every sim account after any account's 5th payout. **#829 is now $13.9K/yr
    (touch) / $12.9K/yr (realistic fills; Lucid's real commissions, #850)**, still a PASS. Reserves (#839b) fail.
  - NY streams are opposite the friend's trades on 31–38% of trades: ask Lucid before running them (support Q17;
    fallbacks priced in #845/#846).
  - Other firms for own streams (#841): only DayTraders S2F at ≤ $199. Goat is Malaysia-restricted.
- **#822 own-strategy accounts: FAIL (2026-12-01, after correcting a missing Lucid rule).** LucidFlex evaluations require the largest day ≤ 40% of profit; the repo's own strategies break it too often. Lucid's 5 slots are only worth it with the friend's strategy, if Lucid's support allows it.
- **Promo watch (from 2026-12-01):** `data/radar/prop_promos.md` lists every discount on the firms' official pages, updated daily. Check it before buying. Topstep's standard affiliate code gives 20% off a first purchase (its own help page). The 25%-off code ran 25–30 Nov and has ended.
- **Rule risk found 2026-12-01 (Topstep's official Prohibited Conduct page):** "coordinated trading ... trade the same strategy simultaneously" with others is banned. So Jx and the friend must not both run the bot at Topstep, and nobody shares payouts. Topstep's "account stacking" ban (repeat MLL hits, switch accounts) could also be read against recycling. Send the questions in `docs/SUPPORT_QUESTIONS_20261201.md` before buying.
- **Combined plan (Topstep + LucidFlex + #529 $5K):** (its #529 part used the merged book, which is slightly optimistic; see the 2026-12-01 correction) set aside about **$3K** cash ($2,500 plus $500 for CrossTrade), plus the $5K pot.
  - Worst start −$3.4K; 12-month median +$16.3K; 6% of starts losing (`docs/PREREG_CASHPLAN_20261130.md`).

Plain-language guide. Sorted from "what makes money" to "what failed". Every number points to the file that explains it; every file in
`docs/jx_runs/` is raw output of a script you can re-run; every standing figure has a row in `docs/FIGURES_LEDGER.md`. Test rules:
`CLAUDE.md` and section 10.

**Contents:** 1 Bottom line · 2 What only Jx can do · **2b Next step and money needed** · 3 Calendar · 4 Prop firms · 5 Liquidation bot · 6 Own-capital strategies ·
7 Approval-gated roles (CoW, UniswapX) · 8 Uncharted search (U1–U28) · 9 Radar and monitoring · 10 How tests are run · 11 Where everything lives

**Going live on Lucid / DayTraders (CrossTrade connector built 2026-11-27, practice test next):** `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.

---

**Regulatory flag (verified 2026-11-29):** Securities Commission Malaysia added **Hyperliquid** to its Investor Alert List (as at 2026-11-03). No investor protection, possible future restriction. See `docs/HANDOFF_529_GO_LIVE.md`. **The Trading Pit is also on the list (since 2025-12-06)**; other prop firms used here are not. Full check: `docs/REGULATORY_CHECK_SC_20261129.md`.

## 1. Bottom line
| What | Status | Money |
|---|---|---|
| **Prop-firm recycling, Topstep 50K** (corrected 2026-11-27: loss limit checked on open P&L) | **Works (backtest 2016–26); bot runs today** | **$39,949 = $3,689/yr**, coin flip $7,699; worst dip −$3,862; up to 5 accounts |
| Second firm: **LucidFlex 50K DLL ON** (and LucidDaily $85.40) | **Qualifies on Lucid's own stated rule** (EOD drawdown ignores open P&L); needs CrossTrade Pro ($49/month, 7-day free trial) for the bot; connector built, see `docs/HANDOFF_GO_LIVE_CROSSTRADE.md` | LucidFlex $40,545 (coin flip $21,522), LucidDaily $35,798; up to 5 Lucid funded accounts per household |
| **#389 Resting bids under liquidation wicks** (Hyperliquid perps, own capital) | **Best non-prop result so far.** Stage 1 + out-of-sample on Binance (S2a) + risk (S2b) passed; forward paper (S2c) 2026-12-01 → 2027-01-26 open; margin check (S2d) resolved 2026-11-28 | backtest ~$18.8K/yr on $15K (Hyperliquid 2023–26), (S2d resolved 2026-11-28: resting orders do **not** lock margin, so the ~$6.4K/yr case is ruled out); **loses in crash regimes** (Binance path −$22K, 2025-09 → 2026-07) |
| **2026-12-01: #529 / #522 is NOT durable: no money** | The #529 merge had a look-ahead. #522 alone is executable ($9.8K/yr on HL 2024–26) but fails the durability rule (Binance 2022 −5.9%/fill). On the Binance path, start risk is 1 in 10 −$25K and worst −$36K on a $15K pot. `docs/PREREG_529_EXECUTOR_20261201.md` | Forward paper test only; drop the #529 pilot from the cash plan |
| **Correction 2026-12-01: run #522 only** | The #529 merge had a look-ahead (it dropped losing #389 lots on days #522 also filled). Replayed with a real executor: both rules $8.3K/yr, **#522 alone $9.8K/yr on $15K** (faithful to its backtest). `docs/PREREG_529_EXECUTOR_20261201.md` | Live program: `tools/wick529/executor.py --rules 522` (dry run until Jx approves) |
| **#529 = #389 + #522 on one $15K pot** (where both fill a coin-day, use #522's next-day exit) | **Best non-prop result**: passed out of sample 2025–26 (2026-11-28); forward paper test 2026-12-01 → 2027-01-26 decides | **~$26.7K/yr on $15K, +2.66%/fill (t 10.6), worst month −$417**; same family as #389; margin check (S2d) resolved 2026-11-28: no margin reservation for resting orders |
| **#529 venue order limits (R12, 2026-11-29)** | Hyperliquid fits (≤ 377 orders/day vs 1,000); dYdX's 100-order cap for a $15K subaccount halves it; Paradex fits | HL ~$15.1K/yr harsh; dYdX ~$10K/yr; see `docs/EDGES_PASSED.md` |
| **#529 robustness 2026-11-28/29 (R1, R2, R6, R7, S2d)** | Survives harsh fills (2% through + costs ×3) in 3 eras; size fits wick volume; survives Binance 2025–26 crash (worst month −$1.2K); **scales ~linearly to ~$60K pot** (≈100–110%/yr on pot under harsh fills); HL resting orders need no margin | harsh-fill $/yr: $16K on $15K, $32K on $30K, $61K on $60K (HL 2023–26); minute-level forward check N10c added |
| **NF43 Hedged public token sales** (new structural edge, 2026-11-28) | Stage 1 worth pursuing: in all 6 2025 sales with a Hyperliquid pre-launch market, it traded above the sale price; **hedge only where the sale terms allow** (MegaETH revoked a hedger's allocation) | cost-lock hedge median +108% of allocation (worst +18%); unhedged sell-at-launch median +55%; limits: allocation size, per-sale Malaysia eligibility (Plasma: eligible), ~5 events/yr; forward log + Jx KYC (`docs/PREREG_BATCH_NF43_20261128.md`) |
| #636 Paradex wick bids / #683 new-listing hourly bids | #636 held on unseen history (R5) and is ROBUST under harsh fills (R9), but Paradex bot orders pay fees (R12); **#683 NOT ROBUST under harsh fills (R9), dropped** | #636 ~$3.4K/yr harsh; #683 — |
| **#522 = #520 held one more day** (exit at the next day's close) | Passed out of sample 2025–26 (2026-11-28); same effect confirmed on Binance (#525) | +3.97%/fill (t 5.9), ~$8.3K/yr; in the forward paper test from 2026-12-01 |
| **#520 Volatility-scaled wick bids** (#389 with the bid distance = 4 × the coin's 30-day volatility) | Passed out of sample 2025–26 (2026-11-28) | +3.92%/fill (t 6.6), ~$6.4K/yr; same family as #389, ~3× its per-fill edge in 2025–26 |
| **#397 Cascade-day reversal** (buy the perps that wicked, hold 3 days) | Stage 1 + Binance Stage 2 passed; **D12 2026-11-29: NOT DURABLE** (2018–19 −0.36%, 2022 −4.28%): dropped | ~7–8 events/yr, +3.3–3.7% per event ≈ $3.7K/yr unlevered on $15K; overlaps #389's crash days |
| #385 Short Hyperliquid pre-launch perps | **Stage 2 FAIL** (Binance pre-market: t 0.86 < 1.5; 18% of trades lose > 50%); not a surviving edge | — |
| **UniswapX quoting #371** (Arbitrum RFQ: quoters approved by Uniswap Labs) | Passed the four volume/margin checks; live paper run (Stage 5b) shows the money is reachable **only as an approved quoter** | newly approved quoters kept ≈ $52K–$85K/yr gross; verdict 2026-11-26 |
| **CoW Protocol solving #364–#368** (a business) | New small teams measurably earn ($23K–$386K/yr); onboarding **paused** by CoW | follow-up 2026-12-15 |
| Futures cross-sectional momentum #351 | Passed on paper, needs ~$250K+ | ~15–20%/yr on capital |
| Liquidation bot (workstream B) | Shadow test running | est. $0–$100/month now |
| Everything else (~140 non-prop ideas) | Failed, not testable, or excluded | sections 6–8 |

**Next step and how much money:** section 2b — one live Topstep account, ~$950 to start, up to ~$2.8K set aside (9 in 10 starts), ~$3.9K worst case. **Pre-live audit:** `docs/AUDIT_PRE_LIVE_20261126.md` (one modelling error found and fixed; all prop figures lowered).

**If prop income stops (fallback plan, 2026-11-23).**
- *What would stop it:* firm rule changes or closures, not the friend's strategy losing its edge (every approved firm's coin-flip median is
  positive, $12K–$24K, so the income comes from the rules). An industry-wide change cannot be diversified inside prop.
- *Early warning already running:* the daily radar diffs ~120 prop-firm rule/pricing pages (section 9); any new rule set can be re-modelled
  the same day with `backtest/recycle.py`; live gates in `docs/PREREG_LIVE_20261120.md` stop adding accounts below the model's 5th percentile.
- *Loss if it stops:* the income, not savings (only fees already paid are at risk; worst dip ~$13,858).
- *The real fallback is the capital prop builds:* at ~$100K, #351b futures momentum backtests 17.06%/yr ≈ $17K/yr; an index fund ~$7–10K/yr.
  Non-prop add-ons being validated now: #389, #397 (section 6b).

---

## 2. What only Jx can do (everything else runs without him)
| Item | Why it needs Jx | Effort |
|---|---|---|
| ~~#389 margin check~~ | **Resolved 2026-11-28 without Jx** from public account data: resting orders do not reserve margin (`docs/jx_runs/s2d_margin_20261128.txt`) | — |
| UniswapX quoter application (#371) | Uniswap Labs approves quoters (intake form); a company/KYC may be asked | decide after the 2026-11-26 verdict |
| CoW solver onboarding (#364) | CoW paused onboarding; Jx is the contact | reply when they reopen (reminder 2026-12-15) |
| Prop accounts, payments, live trades | money/KYC | per `docs/GO_LIVE*.md` |

## 2b. Next step and money needed (corrected 2026-11-26)
**Next step: one live Topstep 50K account run by the friend's bot. Start with ~$950; set aside up to ~$2.8K (covers 9 in 10 historical
starts), ~$3.9K for the worst start (~$4.2K if live execution turns out worse than modelled).** This pays evaluation fees and resets,
not trading losses. All figures use the corrected model (loss limit checked on open P&L; `docs/AUDIT_PRE_LIVE_20261126.md`).

**Cheapest payout and enforcement test (added 2026-11-27):** the Topstep **Starter Challenge**, $10 one-time, first-time Topstep
customers only. It has 1 micro, a $100 static loss limit, 2 free resets and a fixed $100 payout (help.topstep.com 18482122).
- What it proves end to end: the bot trades a real Topstep account, the rules are enforced as modelled, and a payout actually
  arrives.
- It is **not** a profit test: 1 micro is far below the strategy's sizing. Running it needs a 1-micro preset.
- **Modelled (ledger ST1):** with the bot it reaches the payout in only **29%** of historical starts. Each ±$100 is about three
  1-micro trades, and the Payout Round has no resets. By the pre-registered rule (≥ 30%), **go straight to one Topstep 50K** as the
  payout test. Real cost is $24.50: the $10 fee plus a $14.50 TopstepX API month (official API page).
- **Official, check for the 50K too:** in the Starter Challenge, MNQ goes to 0 contracts during Tier 1 news windows. FOMC is
  12:55–13:05 and 13:25–13:35 CT, inside the bot's session. **Checked 2026-11-28 (official 13613539):** the Combine/XFA has no
  MNQ news restriction; only the Labs Challenges and the Starter Challenge do. Watch the prohibited-strategy rule on full max size
  into major news: the bot hits the 50-micro cap on 26% of trades, so a 49-micro cap on FOMC days is an optional guard (`docs/NOTES_JX.md`).
- Bots: the TopstepX API page (11187768) allows bots via the API; Challenges are not named explicitly.
- The **$3K Challenge** is no longer a cheap option. The $49 version was a past Labs drop; the version on sale is $199 / 50 micros
  and fails (ledger CR1).

**Status:** no live trades in the repo yet. The friend runs `scripts/export_live_trades.py` and pushes `data/live/` (after `git pull` for the
tick fix). The bot connects to TopstepX.

**Why one account first:** every figure comes from the same backtested trades. The strategy is about break-even per trade; the income
comes from the prop rules, so worse live fills or timing shrink every figure at once (a 1-minute order delay alone cuts Topstep's
$39.9K to $24.4K; audit addendum 3). One account tests that for ~$950 of fees.

**What is compared** (`docs/PREREG_LIVE_20261120.md`, set before any live data):
| Check | Model | Gate |
|---|---|---|
| Bot places the same orders as the backtest | 100% | ≥ 95%, else fix the bot first |
| Limit orders filled | 80% | ±10 points |
| Slippage: entry / stop / target | 0 / 1 / 0 ticks | stop mean ≤ 2 ticks |
| Costs per micro round trip | $1.24 (Topstep's page) | reported |
| Cumulative net R after **40 trades** (~2.5 months): 5% / 50% / 95% | −10.8 / +0.2 / +11.9 (since 2024: −8.7 / +3.4 / +14.6) | below 5% on both → stop adding accounts; above +3.4 → consider a second account |
Also check order timing: the order should reach Topstep within seconds of the confirming bar's close. After 100 trades and a first payout
inside the bands → scale. **First 3 months, normal case:** ~50 trades, 2–3 evaluations before the first pass, most likely a small loss.

**Starting money, Topstep 50K Consistency** (118 monthly starts 2016–25, corrected; ledger AUD5). Every start eventually went positive.
| Typical start (median) | 1 in 4 worse than | 1 in 10 worse than | Worst | First payout (median) | Net after 12 months (median) |
|---|---|---|---|---|---|
| −$932 | −$1,832 | −$2,813 | −$3,862 | $1,002 after 132 days | $1,614 (38% of starts still down) |

**Costs:** $49/month Combine + $49 reset + $149 activation per funded account (Topstep's fees, in the backtest); TopstepX API
$14.50/month (bot access, in the backtest). Cheaper option if the promo holds: No-Activation path with the $1,000 DLL, $75/month, reset
$85, no activation fee: $42,496 (ledger AUD6).

**Other firms (audit addenda 2–3, firms' own pages):** LucidFlex 50K DLL ON ($40,545; start median −$708, 1 in 10 −$2,906, worst −$4,108)
and LucidDaily $85.40 ($35,798) also qualify — Lucid's EOD drawdown ignores open P&L. They need the CrossTrade route ($49/month) for the
bot. TTP Prime and DayTraders EOD fail if they check open P&L.
**Later steps:** more Topstep accounts (up to 5) after the live gates; #389 (own capital) only after its paper test ends 2027-01-26.

## 3. Calendar of scheduled verdicts
| Date | What | Where |
|---|---|---|
| 2026-11-26 | #371 UniswapX Stage 5b verdict (36 h paper run on GitHub) | `docs/PREREG_UNISWAPX_20261124.md` |
| 2026-11-28 / 2026-12-19 | Liquidation shadow kill check / verdict (workstream B) | `docs/PREREG_LIQ_SHADOW_20261121.md` |
| 2026-12-01 → 2027-01-26 | #389 S2c forward paper log (radar N10) | `data/radar/wick_paper.parquet` |
| 2026-12-15 | CoW follow-up reminder | `docs/NOTES_NONPROP.md` |
| 2027-01-08 | #228 SKY re-test | `docs/CANDIDATES.md` |
| weekly | radar review (dismiss or test leads) | `docs/RADAR_REVIEW_*.md` |

---

## 4. Prop firms
> **Correction 2026-11-26/27:** the figures in 4b–4d below were computed judging the loss limit on closed trades only; firms such as
> Topstep check it on open P&L in real time, so those figures are optimistic. Corrected results are in 4a and `docs/AUDIT_PRE_LIVE_20261126.md`.
> **Read from each firm's own pages (audit addenda 2–3): Lucid's EOD drawdown ignores unrealized P&L.** Qualifying, bot entry:
> **LucidFlex 50K DLL ON $80.50 $40,545** (coin flip $21,522), **Topstep 50K Consistency $39,949** ($7,699), **LucidDaily $85.40 $35,798**
> ($8,115). TTP Prime and DayTraders EOD fail if they check open P&L (their pages imply it; not stated outright). Lucid needs CrossTrade
> ($49/month, not in the figures) for the bot.

Benchmark Topstep 50K (old closed-P&L model): $44,359 real net, coin-flip median $18,046, worst dip −$3,520. "Qualifies" = real ≥ 50% of Topstep, coin flip ≥ $5,000,
worst dip no worse than 1.5× Topstep's (manual-entry products judged with a 3-minute entry delay).

### 4a. Corrected 2026-11-27 — each firm's own drawdown rule (`docs/AUDIT_PRE_LIVE_20261126.md` addendum 3, ledger AUD5)
Bot entry, backtest 2016–26. Qualifies = real ≥ 50% of Topstep Standard ($19,017), coin flip ≥ $5,000, worst dip no worse than −$5,794.
| Rank | Product (price) | How the firm checks the loss limit | Real net | Per year | Coin flip | Worst dip | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | LucidFlex 50K DLL ON ($80.50) | end of day, open losses ignored (Lucid's page) | $40,545 | $3,744 | $21,522 | −$4,108 | **QUALIFIES** (needs CrossTrade $49/mo, not included) |
| 2 | Topstep 50K, Consistency payout path ($49/mo) | real time, open losses count (Topstep's page) | $39,949 | $3,689 | $7,699 | −$3,862 | **QUALIFIES** (bot works today) |
| 3 | Topstep 50K, Standard path | same | $38,034 | $3,512 | $7,648 | −$3,862 | **QUALIFIES** |
| 4 | LucidDaily 50K ($85.40: EOD eval, intraday funded) | eval end of day; funded intraday | $35,798 | $3,305 | $8,115 | −$4,526 | **QUALIFIES** (needs CrossTrade) |
| — | DayTraders EOD 50K ($105 + $5) | real time (inferred) | $40,161 | $3,708 | −$3,389 | −$4,005 | fails (coin flip) |
| — | TTP Futures Prime 50K ($99) | real time (inferred) | $27,843 | $2,571 | $4,554 | −$5,236 | fails ($50,495 if close-only) |
| — | TradeDay 50K ($85 code) | real time (assumed) | $14,304 | $1,321 | $564 | −$5,430 | fails |
| — | LucidDaily ($165.20: EOD eval + EOD funded) | end of day | $44,558 | $4,114 | $10,241 | −$7,269 | fails (dip) |
Account limits: Topstep 5 funded accounts (Standard and Consistency share them); Lucid 5 funded per household (all Lucid types share them).
Manual entry (3-minute delay): nothing qualifies (Topstep Consistency $25,973, coin flip $4,627). The old closed-P&L table, ROI table
(PR1) and 4-firm portfolio ($195K) are superseded.

### 4b. DISAPPROVED — firm does not accept Malaysian residents (their own restricted-country lists)
| Firm | Best product and figure (would have qualified) | Source |
|---|---|---|
| FuturesElite | Prime 50K $52,176, Nitro $48,463, Elite $33,645 (manual) | `docs/PROP_VERIFY_20261122.md` §1 |
| Blue Guardian Futures | Elite 50K $43,877, Reserve $41,251 (manual) | §1 |
| Alpha Futures | Standard 50K $40,155 (manual; dip misses by $132) | §1 |
| MyFundedFutures | Rapid EOD, Pro, Builder (was in the old 3-firm plan) | §1 |
| Goat Funded Futures | GOAT Daily | §1 |
| Tradeify | Select Flex (restricted per Jx) | §7 |
| FundedNext Futures | Rapid / Flex / Direct | §8 |
| The Futures Desk | unverified → kept out | §7 |

### 4c. DISAPPROVED — eligible but does not qualify
| Product | Real net | Why it fails | Source |
|---|---|---|---|
| LucidDaily 50K EOD at $122 list | $51,557 | worst dip −$5,368 (by $88) | §6 |
| LucidFlex 50K DLL OFF | $34,770 | worst dip −$5,648 | §7 |
| DayTraders S2F 50K ($342 promo / $570) | $44,692 / $27,820 | dip −$7,524 / coin flip negative | §6 |
| TTP Futures Instant 50K ($499) | $43,076 | dip −$11,214 | §4 |
| FTMO Futures Growth 50K | $34,236 | coin flip $1,906 | `docs/RADAR_RESULTS_SUMMARY.md` |
| FTMO 2-Step CFD 50K / 100K | $49–86K | coin flip ≈ 0, dips −$45K to −$70K | `docs/PREREG_BATCH10_20261122.md` (#296) |
| Blueberry Ascent 50K ($98/mo) | $30,747 | coin flip $3,395 (30-day expiry rule decides) | §7 |
| Traders Launch 100K / 200K; Bulenox | $722 / $4,371; −$4,139 | lose or near zero | summary |
| Take Profit Trader | not priced | bots banned (manual only); rules being read | pending |

### 4d. Manual entry (you place trades from alerts; 3-minute delay; compare with Topstep at 3 minutes $37,348)
| Product | Real net | Coin flip | Worst dip | Qualifies | Note |
|---|---|---|---|---|---|
| LucidDaily 50K EOD $85.40 | $48,761 | $18,582 | −$2,818 | yes | bots also allowed |
| DayTraders EOD 50K $105 | $41,112 | $9,250 | −$3,083 | yes | bots also allowed |
| LucidFlex 50K DLL ON $80.50 | $40,494 | $16,365 | −$3,228 | yes | bots also allowed |
| Topstep 50K Consistency | $39,978 | $13,795 | −$3,094 | yes | bots also allowed |
| TTP Futures Prime 50K | $35,554 | $13,397 | −$4,070 | yes | bots also allowed |
| **Top One Elite ACCESS 50K ($39 promo)** | $21,566 | $5,436 | −$3,427 | yes (barely) | **manual only** (bots banned); fails at $189 list ($15,459) |
Not priced (help centres did not render): Take Profit Trader, Purdia, Phidias, Hola Prime, The5ers Futures; YLOS (rules incomplete).
AquaFunded: Malaysia allowed on Instant Funding only (max $50K). Source: `docs/PROP_VERIFY_20261122.md` §8.

---

## 5. Liquidation strategy (workstream B, separate session)
| Question | Answer | Source |
|---|---|---|
| Is there money? | Yes: $45M (Aave, 5 chains) + $54M (Morpho Base) of bonuses in 24 months | `docs/NOTES_JX.md` "Liquidation test #100" |
| Can a new free bot get it? | Mostly no: 64–98% of liquidations happen in the same block as the price update; professionals hold 75–77% | "Liquidation levers: final table" |
| Expected profit for a new small bot | $0–$100/month now; $100–$600 averaged over a cycle with crash months (estimate) | same |
| Decision | Don't build yet; free shadow test (kill check 2026-11-28, verdict 2026-12-19) | `docs/PREREG_LIQ_SHADOW_20261121.md` |
| How lumpy is it? | Very: the 5 biggest of 24 months paid 70% of Aave bonuses (Morpho 89%); a typical non-top-3 bot beats $1,000 in only 4% of months and makes $200+ in 29% (M). Big crash months came about every 6 months in the data (Feb 2025, Oct–Nov 2025, Feb 2026) | `docs/NOTES_JX.md` "Liquidations: crash months" |
| Can crash months be predicted? | No. They can be detected as they start (fast price drops, health factors falling toward 1.0); the watcher logs debt near the liquidation line hourly (`data/shadow/<chain>/near_line.jsonl`) and opens a GitHub issue if a chain goes unwatched > 60 min | `docs/PREREG_LIQ_SHADOW_20261121.md` addendum 4 |
| What about crashes after the test? | Log-only extension: the watcher keeps running after the verdict until the first 30-day window with > $1M of bonus (or 2027-06-30) and reports it separately (CRASH-WORTHWHILE needs fire-first ≥ 10% and simulated net ≥ $2,000) | same |
| Risk to the verdict | Watcher uptime ~57% of wall time per chain so far; below 75% the registered rules make the verdict INCONCLUSIVE and extend 2 weeks | `docs/NOTES_JX.md` (2026-11-24) |

---

---

## 6. Own-capital strategies (non-prop) — sorted by verdict
Bar for the older batches: ≥ 8%/yr on capital in both halves (risk-premium families ≥ 10% and drawdown no worse than the S&P). The
uncharted batch uses staged kill-only tests (section 10) with dollar bars on a $15K pot. Full list: `docs/CANDIDATES.md`.

### 6a. Passed a full test
| # | Idea | Result | Can Jx use it? |
|---|---|---|---|
| 351 | Futures cross-sectional momentum (21–26 CME futures, monthly) | 20.72%/yr 2016–26 walk-forward, halves 26.94% / 14.97%, worst drawdown −22.3% (S&P −23.9%) | **No, not at $10–50K** (whole-contract version fails at $15K and $50K); ~$250K+. `PREREG_FUTURES_TREND_CARRY_20261123.md` add. 3 |

(#303 S&P 500 additions passed on paper but was withdrawn: it bought before S&P's announcements; tradeable version +0.17%/event.)

### 6b. Passing so far — not yet usable (stages left)
| # | Idea | Results so far | What is left | File |
|---|---|---|---|---|
| **389** | Resting bids 15% under the previous close on every Hyperliquid perp, sold at the day's close (liquidity to forced liquidations) | Hyperliquid 2023–26: 4,350 fills, +2.61%/fill (t 15.5), $19.6K/yr ($18.8K with no look-ahead sizing), every year positive; **Binance 2020–26 out-of-sample: +1.48%/fill, t 15.0, $15.8K/yr, 6/6 years positive**; worst HL drawdown −$2,480 | S2c forward paper to 2027-01-26; S2d resolved (no margin reservation). **Warning:** loses in crash regimes (Binance −$22K over 2025-09 → 2026-07; 2022H2 and 2025H2 negative on both venues) — any live version needs a pre-registered loss limit | `PREREG_UNCHARTED_20261125.md` |
| **397** | Cascade-day reversal: on days when ≥ 25% of perps wick ≥ 15%, buy those perps at the close, hold 3 days | Hyperliquid: 26 events, +3.27%, 62% positive (t 1.95); **Binance 2020–26: 72 events, +3.73%, t 2.69, 62% positive** | forward check (rare: ~7–8 a year); small dollars | `PREREG_UNCHARTED_WAVE3_20261125.md` |
| 385 | Short Hyperliquid pre-launch perps from listing to token launch + 7 days | 27 events, +18.3% mean, +24% median; 2024–25 ≈ +30% | 11 of 27 would be liquidated at 1× isolated margin → small sizes only (~$4K/yr); forward watch (radar N11) | `PREREG_UNCHARTED_20261125.md` |
| 383 | Launch-phase perp-DEX house vaults (first 12 months) | median first-year hedged 32% (JLP 83%, HLP 87%, ZLP 32%); year 1 beat year 2 in 4/4 | below the 40% bar; only 3 true perp vaults with prices; parked | same |
| 384 | Withdrawal-queue discounts (HYPE LSTs, LRTs, sUSDe) | KILL on the registered data (6 months only) | inconclusive: needs on-chain swap history (Stage 1b) | same |
| 324 / 339 | Newer perp/options vaults; tokenised gold premium | 95% advertised APY; redemption floor | need real share prices / not credible as measured | older batches |

### 6c. Failed — closest misses first
| # | Idea | Best result | Why it failed | File |
|---|---|---|---|---|
| 396 | Short when Binance launches a perp on a token already on Hyperliquid | 17 events, +8.7% mean | t 0.99 < 1; one −92% loss | `PREREG_UNCHARTED_WAVE3_20261125` |
| 391 | Hong Kong IPO one-lot applications | day-one +35.6% average | allocation odds priced: −US$277/yr (+$1,092 with zero fees) | `PREREG_UNCHARTED_20261125` |
| 387 | Uniswap token auctions (CCA) | 16 real of 1,152 | median 7-day −39% | same |
| 370 | Crypto perp trend / momentum (918 coins, 52 settings, walk-forward) | 30.8%/yr | −90.6% drawdown, losing first half; 2026 windfall only on Binance-only meme coins | `PREREG_CRYPTO_TREND_20261124` |
| 363 | Hedged Jupiter JLP (house side of perp traders' losses) | 70.8% in 2024, 23.0% 2025, 8.0% 2026 | Stage 1 9.7% < 20%: yield competed away as capital poured in | `PREREG_JLP_20261123` |
| 361 | CoW solving, median solver | $3,213/yr (top 10 earn $176K+) | winner-take-most; see #364 | `PREREG_SOLVER_RELAY_20261123` |
| 362 | Across relaying | 6th relayer $8,790/yr | top 5 take 95% of a $0.8M/yr market | `PREREG_SOLVER_RELAY_20261123` |
| 350 / 352–354 | Futures trend+carry, value, skew, multi-factor | 11.7% / 0.5% / 8.8% / 1.1% | a half below 10% or drawdown worse than S&P | `PREREG_FUTURES_TREND_CARRY` |
| 208 / 280 | Cross-venue funding gaps | 20.3% / 11.9% on paper | execution: $10K orders cost 23–55 bps per side | `PREREG_BATCH7`, `PREREG_BATCH8` |
| 276 | Hedged HYPE staking | 23.4% / 9.3% | short gets liquidated (12×) | `PREREG_BATCH7` |
| 293 / 295 | FX carry; levered stock–bond | 13.6%; 13.5%/yr | one half below 10%, drawdown −43% | `PREREG_BATCH9` |
| 225 | Gains vaults | 9.6% / 14.1% on APY | real token price fell | `PREREG_BATCH7` |
| 288 | Hyperliquid user vaults | 27% pilot | −5.6% / −4.9% with closed vaults | `PREREG_BATCH8` |
| 303 | S&P 500 additions | +3.9%/event | look-ahead | `PREREG_BATCH10` addendum 2 |
| 291 | Friend's trades as options | — | options fairly priced (coin flip −$75K) | `PREREG_OPTIONWRAP` |
| … | ~90 more (stable yields, loops, LPs, VIX, memecoin-adjacent, listings, unlocks …) | | each row in `docs/CANDIDATES.md` (#200–#346) | |

### 6d. Not testable (no free data) or excluded by the repo's rules
Memecoin history beyond 2 days (pump.fun), index-token NAV, spin-off lists, BNB / Solana liquidations, prediction markets (Malaysia),
launchpools (Malaysia), creator / marketing ventures (rule), #386 delisting shorts (2 events; Upbit blocks US servers), token-sale platforms
(no free per-sale data), incentivised testnets and pre-IPO perps (forward only). See `docs/PREREG_SWEEP4_20261122.md`,
`docs/IDEAS_SWEEP2_20261122.md`, `docs/IDEAS_UNCHARTED_20261125.md`.

---

## 7. Approval-gated roles (a business, not a deposit) — PARKED (Jx 2026-11-26: no-approval rule applies to new ideas only; #364 CoW and #371 UniswapX stay parked as viable if approved)
These pay a role (solver, quoter) out of protocol fees or spreads. Newcomers can earn, but only after the protocol approves them.

| # | Role | What was measured | Verdict / status | File |
|---|---|---|---|---|
| 371 | **UniswapX quoter (Arbitrum, RFQ since 2026-06)** | Stage 1: top-3 fillers 89% of fills (Aug–Oct 2026). Stage 2: newly approved quoters took 9.9% / 9.7% / 5.2% of monthly fills. Stage 3: $191.9M in 92 days = **$761M/yr**. Stage 4: 5,051 fills, volume-weighted gross spread 8.62 bps; newcomer A **$85,116/yr**, B **$51,884/yr** gross (gross ≠ net). Stage 5: open-competition plan dropped (orders go to an exclusive quoter). **Stage 5b (live paper, interim at 22 h):** a public KyberSwap route matched or beat the winning quoter on 61% of 80 orders (median gap 0.9 bps), but only 1 of 153 fills (0.7%) went to a non-exclusive filler | passes every volume/margin check; **reachable only as an approved quoter** (outsider route: KILL). Approval rate unpublished; aimed at experienced teams. Verdict 2026-11-26 | `PREREG_UNISWAPX_20261124.md`, `data/uniswapx_paper/` |
| 364 | CoW Protocol solver | genuine new solvers' first-year net median ~$48K–$96K (11 teams; upper bound) | registered rule met | `PREREG_COW_ENTRANTS_20261123.md` |
| 365 | CoW gate tests | rewards $6.4M/yr (2026) vs $10.6M (2025); top solver 50%, top 3 78–99% | Stage 0 + 1 passed with warnings | `PREREG_COW_GATE_20261124.md` |
| 366 / 368 | CoW live shadow / staging | production auction feed HTTP 403; staging 2,072 auctions, 0 usable | not runnable without CoW | `PREREG_COW_SHADOW_*`, `PREREG_COW_BARN_*` |
| 367 | Who CoW's solvers are | 6 small teams made $23K–$386K/yr in 2026 (9% of rewards); big firms take most | small teams can earn | `PREREG_COW_WHO_20261124.md` |
| — | CoW onboarding | CoW (Telegram): onboarding paused for some weeks | reminder 2026-12-15 | `NOTES_NONPROP.md` |
| 361 / 362 | CoW median solver; Across relayer | $3,213/yr; 6th relayer $8,790/yr | KILL (winner-take-most) | `PREREG_SOLVER_RELAY_20261123.md` |
| 372–376, 377–381 | 1inch, deBridge, Drift, RFQ market makers, ZK provers, UMA, redemption bots | desk | dismissed or approval-gated | `docs/NICHE_SWEEP_20261124.md` |

---

## 8. Uncharted search (2026-11-25): 28 ideas, 16 testable and worth testing
Ideas and reasons: `docs/IDEAS_UNCHARTED_20261125.md`. Tests: `docs/PREREG_UNCHARTED_20261125.md` (#383–#391),
`docs/PREREG_UNCHARTED_WAVE3_20261125.md` (#392–#401).

| # | Idea | Verdict |
|---|---|---|
| 389 (U17) | Resting bids under wicks | **passing** (S1, S2a, S2b, S2d); S2c open |
| 397 (U27) | Cascade-day reversal | **passing** (S1 + Binance S2) |
| 385 (U8) | Short pre-launch perps | survives S1, small |
| 383 (U1) | Launch-phase vaults | survives S1, below bar |
| 384 (U5–U7) | Withdrawal-queue discounts | KILL on registered data, inconclusive |
| 387 (U2) | Uniswap token auctions | KILL |
| 391 (U21) | Hong Kong IPOs | KILL |
| 396 (U26) | Binance perp launches | KILL |
| 392–395, 398–401 | Binance monitoring tags, Binance listings fade, airdrop-listing dumps, Korean listings fade, BNB launchpool demand, crypto net-nets, CoW AMM, LBPs | running (data fetch `uwave3`, 2026-11-25) |
| 386 (U9) | Upbit/Binance delisting shorts | not testable (2 events) |
| U3, U10, U11, U13–U16, U19, U20, U22 | token sales, testnets, pre-IPO perps, RFQ desks, Timeboost, DRIPs, builder codes, treasury-company premiums, locked-token OTC, Japan perks | not testable, dismissed at desk, or excluded |

---

### 8b. Later the same day (2026-11-25): scale-ups and the hunt for more distinct families
Counting variants of one mechanism as one idea. Files: `docs/PREREG_WICK_SCALE_20261125.md`, `docs/PREREG_FIVE_HIGH_20261125.md`,
`docs/PREREG_DISTINCT_20261125.md`, `docs/PREREG_UNCHARTED_WAVE3_20261125.md`.

| Family | Members | Out-of-sample | Status |
|---|---|---|---|
| **1. Buying forced selling** | #389 (HL), #403 (dYdX: +4.16%/fill, t 6.45, ~$16.5K/yr; ~$11.2K with guard G2; #529 on dYdX R9 robust + R10 fills real, but R12: 100-order cap per $15K subaccount → ~$10K/yr; not on SC list), #410 deeper ladder, #397 cascade reversal, #406 spot | **passed twice** (Binance 2020–26; dYdX unseen) | forward paper N10 to 2027-01-26; margin check (Jx) |
| 2. Shorting after listing hype | #395 Korean listings (2023–26: 96 events +8.1%, t 6.5), #394 airdrop listings, #393 | **failed** (2020–23: #395 t 0.91; #394 2 events; #393 none) | forward paper N12 |
| 3. Pre-launch perp shorts | #385 | **failed** (Binance pre-market t 0.86) | watch N11 |
| 4. New-venue house vaults | #383 | — (too few vaults) | parked |
| Killed / invalid today | #402 hourly, #405 dislocations, #407 new-listing wicks, #408 reversal, #411 HIP-3, #412 Korean premium, #414 lottery shorts, #416 crowd flags; #409 and #413/#415 invalid or not testable | | |

### 8c. 2026-11-26: batches C–I (ten individual ideas each; only passes of ≥ ~$10K/yr on $15K count)
| Batch | Ideas | Out-of-sample passes | $10K+? |
|---|---|---|---|
| C | #429–#442 | 0 | — |
| D | #443–#446 | 0 | — |
| E | #447 | 0 (8-pt variant holds, ~10 events/yr) | — |
| F | #448–#457 | #455 mid-month 401(k) (~$3.2K/yr), #451 Treasury month-end (~$0.7K/yr) | no |
| G | #458–#467 | 0 (#461 carry t 1.49; #462 1st/15th variant t 2.20, ~$7.2K, report-only) | no |
| H | #468–#477 | #468 passed its own sample (~$23.9K/yr) but **failed confirmation** on 110 unseen perps | no |
| I | #478–#487 | 0 of 10 (FX/gold on partial Dukascopy data; #486 AUD month-end t 1.84 ~$850/yr) | no |
| J | #488–#492 (Coinalyze OI/liquidations) | 0 (nothing replicated on unseen perps) | no |
| K | #493–#500 (last batch for now; part 2 = stronger bar) | 0 of 8 (#495 reverses on unseen perps; #497/#498 significant the opposite way) | no |

Families at $10K+: wick only (#389/#403). Files: `docs/PREREG_BATCH_{C..I}_20261126.md`, `docs/PREREG_468_CONFIRM_20261126.md`.

## 9. Radar and monitoring (runs daily on GitHub, 02:41 UTC)
| Watch | What it does | Output |
|---|---|---|
| Prop-firm pages (~120) | diffs rules and prices | `data/radar/changes.parquet` |
| N1–N9 non-prop leads | stablecoin depegs, extreme funding, new CoW solver payouts, audit-contest prizes, governance posts about incentives/bot roles (23 forums), perp-venue volume surges, Malaysia access pages | `data/radar/leads.parquet` |
| **N10 (new)** | #389 rule applied to every live Hyperliquid perp from 2026-12-01 (paper) | `data/radar/wick_paper.parquet` |
| **N11 (new)** | perps newly listed on Hyperliquid (pre-launch candidates for #385) | leads |
| #371 paper filler | UniswapX orders vs public routes (chained 5.5 h sessions) | `data/uniswapx_paper/` |
Rules: `docs/PREREG_RADAR_NONPROP_20261124.md` (addenda 1–4).

---

## 10. How tests are run (so a result can be trusted)
- **Pre-registered:** question, data, exact rule, costs and pass/kill bars are committed before data are fetched (`docs/PREREG_*`).
- **Staged:** Stage 0 desk check → Stage 1 cheap kill-only test → Stage 2 full / out-of-sample test. A stage may kill early, never pass early;
  rules never change after data are seen (mechanical bug fixes are allowed and recorded).
- **Reproducible:** every figure comes from a command; raw output in `docs/jx_runs/`; each script is re-run once and must print identical
  output; figures go in `docs/FIGURES_LEDGER.md`.
- **Honest labels:** verified (official pages, on-chain) vs third-party vs assumed; survivorship and look-ahead are checked and reported.
- **Data:** the sandbox blocks most sites, so fetches run on GitHub Actions (`scripts/fetch_fallback.py`, `scripts/fetch_uncharted.py`).

---

## 11. Where everything lives
| You want | Open |
|---|---|
| Prop firm rules checked against official pages | `docs/PROP_VERIFY_20261122.md` |
| All prop products compared (62 rows) | `docs/PROP_COMPARISON_20261122.md` |
| Frozen prop inputs (edit prices here) | `docs/radar/prop_assumptions_20261122.csv` |
| Every non-prop idea and verdict | `docs/CANDIDATES.md`, `docs/RADAR_RESULTS_SUMMARY.md`, `docs/NOTES_NONPROP.md` |
| Every number and the command that produced it | `docs/FIGURES_LEDGER.md` |
| Map by workstream | `docs/INDEX.md` |
| Uncharted ideas and their tests | `docs/IDEAS_UNCHARTED_20261125.md`, `docs/PREREG_UNCHARTED_20261125.md`, `docs/PREREG_UNCHARTED_WAVE3_20261125.md` |
| Approval-gated roles (CoW, UniswapX) | `docs/PREREG_COW_*`, `docs/PREREG_UNISWAPX_20261124.md`, `docs/UNISWAPX_PAPER_FILLER_GUIDE.md` |
| Radar rules and reviews | `docs/PREREG_RADAR_NONPROP_20261124.md`, `docs/RADAR_REVIEW_20261124.md`, `docs/AUDIT_ALL_AREAS_20261124.md`, `docs/NICHE_SWEEP_20261124.md` |
| Data fetch jobs (GitHub Actions) | `scripts/fetch_fallback.py`, `scripts/fetch_uncharted.py`, `.github/fallback_request.txt` |

