# START HERE: what matters (updated 2026-12-07)

Three things matter. Everything else (small open items, every prop firm checked, every failed idea) is on
[`OTHER_RESULTS.md`](OTHER_RESULTS.md). Daily summaries: [`docs/updates/`](updates/).

| # | Thing | Status in one line |
|---|---|---|
| 1 | **The friend's NQ strategy on prop firms** (Topstep, Lucid) | Works in backtest; the bot is built. **W** is its best setting. 3,000 more settings found nothing clearly better. |
| 2 | **#820 UniswapX quoter** | **On HOLD (7 Dec).** Two shadow windows passed, but the profit relies on one quote source (OpenOcean). Without it: about break-even. #820c now tests real simulated swaps. |
| 3 | **Wick bids (#522)** | Backtest ~$9.8K/yr on $15K, but decaying and fails in crashes. Forward paper test only, no money. |

---

## 1. The friend's strategy on prop firms

**How it makes money.** The strategy is about break-even on its own. The money comes from the prop firms' rules:
- losses are capped at the evaluation fees;
- payouts come from the funded accounts that survive.

See [`README.md`](../README.md) for the business.

### His original vs our best settings (backtest, $ per year per account)
- **Data:** 2016-01 to 2026-10. "2024–26" is the held-out period that W was never chosen on.
- **Ratio:** 2016–26 $/yr divided by his original ($900 risk, 1:1 target), under the same fills.
- **Fills:** *strict* means a price must trade one tick through our limit. It is the realistic case; *touch* is optimistic.
- **Figures:** [`jx_runs/compare_friend_top_20261203.txt`](jx_runs/compare_friend_top_20261203.txt), ledger
  CMPTOP.

**Strict fills (realistic):**
| Setting | Lucid 2016–26 | Lucid 2024–26 | Ratio | Topstep 2016–26 | Topstep 2024–26 | Ratio |
|---|---|---|---|---|---|---|
| His original (1:1 target, $900 risk) | $2,876 | $5,926 | ×1.00 | $2,938 | $6,498 | ×1.00 |
| His original at $1,300 risk | $5,479 | $11,276 | ×1.90 | $4,342 | $10,240 | ×1.48 |
| His at 0.75R target, $1,300 (#866) | $7,001 | $12,572 | ×2.43 | $5,393 | $10,959 | ×1.84 |
| **W (#868 pass, top 1)** | **$10,815** | **$15,152** | **×3.76** | **$9,817** | **$11,703** | **×3.34** |
| #868a (top 2, runner-up) | $10,986 | $13,008 | ×3.82 | $9,504 | $10,091 | ×3.23 |
| #868c (top 3, runner-up) | $9,990 | $12,453 | ×3.47 | $10,501 | $12,191 | ×3.57 |
| #872i (info only, see warning) | $12,966 | $21,072 | ×4.51 | $14,182 | $23,975 | ×4.83 |

**Touch fills (optimistic):**
| Setting | Lucid 2016–26 | Lucid 2024–26 | Ratio | Topstep 2016–26 | Topstep 2024–26 | Ratio |
|---|---|---|---|---|---|---|
| His original (1:1, $900) | $3,471 | $6,396 | ×1.00 | $3,749 | $7,317 | ×1.00 |
| **W** | **$13,995** | **$19,680** | **×4.03** | **$14,078** | **$19,185** | **×3.76** |
| #868a | $13,138 | $14,792 | ×3.79 | $13,641 | $16,792 | ×3.64 |
| #868c | $12,389 | $15,005 | ×3.57 | $13,171 | $14,380 | ×3.51 |
| #872i (info only) | $15,483 | $23,067 | ×4.46 | $18,491 | $28,633 | ×4.93 |

The script also scores every setting with entries 1 minute late. W keeps ×3.2 (Lucid) and ×4.9 (Topstep) there.

**Why W and not #872i, though #872i shows higher numbers:**
- #872i turns off the "change of character" check (CHoCH). Without it, a setup can appear and later vanish as new bars
  arrive.
- On 30 Nov the live engine sent a trade that the backtest's whole-day replay later dropped. So **#872i's backtest
  figures are not trades the live bot would make**: it fails the replay gate.
- It stays in the forward log only to measure what really happens live.
- **W passed the replay gate on 60 of 60 sessions.**

### W's settings (changes from his originals)
| Setting | His original | W |
|---|---|---|
| Liquidity pool: last N 15-min candles | 4 | 6 |
| Sweep must poke through by (points) | 0.25 | 2.0 |
| Confirmation within (1-min bars) | 30 | 45 |
| Stop buffer (points) | 1.0 | 0.5 |
| Target (× stop) | 1.0 | **0.5** |
| Largest stop allowed (points) | 120 | **60** |
| Risk per trade | $900 | $1,300 |

Unchanged: gap size 0.5, mid-gap entry, CHoCH required, 09:30–15:00 ET. Bot setting:
`BRIDGE_STRATEGY=ltf_sweep#868W`, `--risk 1300`.

**W's checks:** it passed a 1-minute-late entry, touch fills, a coin flip and the live-engine replay gate. Files:
`PREREG_868_FRIEND_COMBO_SEARCH_20261202.md`, `jx_runs/robust_868_20261203.txt`.

### Is there anything better than W?
**No, not by a wide margin.**

| Search | Tried | Result |
|---|---|---|
| #865 | 12 other strategies × NQ/ES/YM | None beats his NQ strategy |
| #867 | His rules, one at a time | Keep each original; only combinations helped |
| #868 | 1,000 combinations | **W passed** |
| #872 | 1,000 around W | Winner collapsed with a 1-minute-late entry |
| #873 | 1,000, scored on the worst fills, bar +20% | None passes (best: Lucid −9%, Topstep +10% vs W) |

**Caveats:**
- **The edge is recent.** On 2010–15 data the strategy and every change make about $0 (#869).
- **The same history picked W.** All settings were chosen on the same 2016–23 history, so only the forward log can
  confirm W.

### Money (one account each, $1,300 risk, W, strict fills, 2024–26)
- **Topstep 50K Consistency** (up to 5 accounts) about $11.7K/yr per account.
- **LucidFlex 50K** (up to 5 per household, needs CrossTrade $49/mo) about $15.2K/yr per account.
- **What the Lucid figures include:**
  - Lucid's funded scaling plan (#842);
  - the daily loss limit on open losses;
  - the 40% consistency rule.
- **Cash:** evaluation fees and resets only, about $1–4K per account in the worst historical starts.

### What only Jx can do
1. **Decide on switching the bot to W.** Start with one account and watch the forward log against the backtest.
2. **Send the support emails** in [`SEND_THESE_MESSAGES.md`](SEND_THESE_MESSAGES.md) (Topstep, Lucid, Finotive, IQ
   Capital). The Uniswap Labs one (section 7) can wait for #820c.
3. **CrossTrade's free trial ended (4 Dec).** The nightly practice run now fails with "account inactive". Renewing
   costs $49/month and is only needed for Lucid. Decide whether to renew now (to keep testing) or when Lucid goes live.
   NinjaTrader and the PC were fine.

**Going live:** [`HANDOFF_GO_LIVE_CROSSTRADE.md`](HANDOFF_GO_LIVE_CROSSTRADE.md), `GO_LIVE.md`, `bridge/README.md`.

---

## 2. #820 UniswapX quoter (on HOLD; approval-gated; no money in any test)
**What it is:**
- On UniswapX (Arbitrum), approved "quoters" offer prices for users' swaps.
- If our quote wins, we fill the swap by buying the tokens on a public DEX route in the same transaction. We keep the
  difference.
- Uniswap Labs must approve each quoter.

**Shadow tests (no money), 3 bps margin:**
| Window | Orders | Win share | Mean per win | Median | Shadow $ | Without OpenOcean: mean / $ |
|---|---|---|---|---|---|---|
| #820 (1–3 Dec) | 205 | 44% | +6.6 bps | +3.1 bps | +$398 | **−42 bps / −$856** |
| #820b (3–4 Dec) | 162 | 58% | +30.9 bps | +4.5 bps | +$1,648 | **+1.7 bps / +$56** |

**Why HOLD (audit, 7 Dec):**
- Both windows passed their pre-registered rule.
- But every big win (+50 to +300 bps) comes from OpenOcean's quote API, which is often far above KyberSwap and ParaSwap
  (once by +2,974 bps).
- A quote API is not a trade, so we don't know if those prices were real.
- Odos returned errors on every call in both windows.
- **What holds up:** the typical (median) win is about +3 bps in both windows, with or without OpenOcean. That is
  about $1 on a $3K order, before the quoter's own costs.

**Now:**
- **#820c** simulates each source's actual swap transaction on Arbitrum (no money, nothing sent) and scores those.
  - Pass rule: [`PREREG_820C_UNISWAPX_EXECUTABLE_20261207.md`](PREREG_820C_UNISWAPX_EXECUTABLE_20261207.md).
  - Pass → back to GO. Fail → #820 stops.
- **Stage 1 plan** (only after a #820c pass): [`PLAN_820_STAGE1_QUOTER_20261203.md`](PLAN_820_STAGE1_QUOTER_20261203.md).
  - Jx's email to quoters@uniswap.org (section 7 of `SEND_THESE_MESSAGES.md`) can wait for #820c.

**Files:** [`PREREG_820_UNISWAPX_SHADOW_20261201.md`](PREREG_820_UNISWAPX_SHADOW_20261201.md),
[`PREREG_820B_UNISWAPX_SHADOW_CONFIRM_20261203.md`](PREREG_820B_UNISWAPX_SHADOW_CONFIRM_20261203.md) (audit in its result),
`HANDOFF_UNISWAPX_QUOTER.md`, tool `tools/uniswapx_shadow.py`.

---

## 3. Wick bids (#522, own capital on Hyperliquid)
**What it is:**
- Resting buy orders far below the price on every Hyperliquid perp. They catch forced-liquidation wicks.
- Each fill is sold at the next day's close.

**Results:**
| Check | Result |
|---|---|
| Backtest, HL 2024–26 (real executor, no look-ahead) | about **$9.8K/yr on $15K** |
| The earlier "$26.7K/yr" (#529) | Had a look-ahead; withdrawn |
| Durability | **Fails.** Binance 2022: −5.9% per fill. A start like 2025–26 risks −$13–25K on a $15K pot |
| Trend | **Decaying.** Fewer and shallower wicks since 2025 (#800) |
| Regulator | Hyperliquid is on the Securities Commission Malaysia Investor Alert List |

**Forward paper test:** 1 Dec 2026 to 26 Jan 2027, `tools/wick529/executor.py --rules 522` (dry run). After 7 days (to 7 Dec):
1,253 resting bids, **0 fills**. No money unless the forward test is clearly positive and Jx approves.

**Files:** [`PREREG_529_EXECUTOR_20261201.md`](PREREG_529_EXECUTOR_20261201.md),
[`PREREG_522_REGIME_20261201.md`](PREREG_522_REGIME_20261201.md), `HANDOFF_529_GO_LIVE.md`, journal
`data/wick529/dryrun_journal_2026-12.jsonl`.

---

## Other things worth knowing
- **Jx's own session strategies (#829):**
  - Passed: about $12.9K/yr on 5 Lucid accounts (realistic fills), about $3–5K cash.
  - They compete with the friend's strategy for Lucid's 5 slots and need Lucid's answer first.
  - Details in [`OTHER_RESULTS.md`](OTHER_RESULTS.md).
- **The previous long version of this page** (every table, 29 Nov):
  [`archive/START_HERE_full_20261129.md`](archive/START_HERE_full_20261129.md).
- **Rules every test follows:** `CLAUDE.md`. **Every figure and its command:** `FIGURES_LEDGER.md`.
