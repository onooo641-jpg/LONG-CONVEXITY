> **Outdated (7 Dec). The current front page is [`00_JX_START_HERE/1_DASHBOARD.md`](../00_JX_START_HERE/1_DASHBOARD.md).**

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

> **7 Dec, FILLBAR: W's recommendation is withdrawn and going live is on hold.** 40% of W's trades enter and exit
> inside the same 1-minute bar, and those trades hold more than all of W's profit. The backtest let that bar's high/low
> count as hitting the target, but 1-minute bars cannot show whether the target printed before or after the entry
> filled. Counting the fill-bar target only when the fill is certain: W strict 2016–26 / 2024–26 Lucid **$2.8K / $3.9K**,
> Topstep **$1.4K / $1.4K** (from $11.4K / $14.5K and $11.1K / $10.2K); raw trade net turns negative. The truth lies
> between the two.
> **Settled the same evening (FILLBAR-B, real NQ futures trades from Databento):** the target printed after the fill in
> only 26% of W's same-minute trades (22% for the original). W: Lucid **$2.8K / $3.9K**, Topstep **$1.6K / $1.3K** a year;
> his original at $1,300: Lucid **$2.4K / $5.2K**, Topstep **$0.9K / $2.2K**. W stays withdrawn; the figures below are
> the old optimistic ones. Search #875 under the corrected rule (8 Dec) found no better setting: W and his original stay the reference.
> Details: [`PREREG_FILLBAR_20261207.md`](PREREG_FILLBAR_20261207.md), [`PREREG_FILLBAR_B_20261207.md`](PREREG_FILLBAR_B_20261207.md).

**How it makes money.** The strategy is about break-even on its own. The money comes from the prop firms' rules:
- losses are capped at the evaluation fees;
- payouts come from the funded accounts that survive.

See [`README.md`](../README.md) for the business.

### His original vs our best settings (backtest, $ per year per account; corrected 7 Dec after an external audit)
- **Data:** 2016-01 to 2026-10.
  - W was chosen without 2024–26, but later searches (#872/#873) looked at that period, so it is no longer a pristine
    test.
  - Only the forward log is clean.
- **Corrections (all applied):**
  - stop built from closed bars only (a one-bar look-ahead fixed);
  - entries and brackets rounded to ticks as the broker does;
  - each setting simulated at its own risk (not scaled);
  - Topstep API $14.50/month and Lucid CrossTrade $49/month;
  - 1.5% payout FX.
- **Ratio:** 2016–26 $/yr divided by his original **at the same $1,300 risk** and the same fills.
- **Fills:** *strict* means a price must trade one tick through our limit. It is the realistic case; *touch* is optimistic.
- **Figures:**
  - [`jx_runs/audit_w_20261207.txt`](jx_runs/audit_w_20261207.txt) (ledger AUDITW);
  - the point-by-point audit response: [`AUDIT_RESPONSE_20261207.md`](AUDIT_RESPONSE_20261207.md);
  - the old uncorrected table: `jx_runs/compare_friend_top_20261203.txt`.

**Strict fills (realistic), corrected:**
| Setting | Lucid 2016–26 | Lucid 2024–26 | Ratio | Topstep 2016–26 | Topstep 2024–26 | Ratio |
|---|---|---|---|---|---|---|
| His original (1:1 target, $900 risk) | $2,464 | $5,158 | ×0.47 | $2,667 | $5,910 | ×1.17 |
| His original at $1,300 risk | $5,216 | $9,583 | ×1.00 | $2,275 | $5,349 | ×1.00 |
| **W (top 1)** | **$11,408** | **$14,531** | **×2.19** | **$11,089** | **$10,210** | **×4.88** |
| #868a (top 2) | $10,558 | $11,623 | ×2.02 | $10,662 | $10,804 | ×4.69 |
| #868c (top 3) | $9,962 | $12,431 | ×1.91 | $9,974 | $11,280 | ×4.39 |

**Touch fills (optimistic), corrected:**
| Setting | Lucid 2016–26 | Lucid 2024–26 | Ratio | Topstep 2016–26 | Topstep 2024–26 | Ratio |
|---|---|---|---|---|---|---|
| His original at $1,300 | $6,460 | $11,965 | ×1.00 | $3,840 | $6,530 | ×1.00 |
| **W** | **$13,771** | **$19,166** | **×2.13** | **$15,774** | **$20,379** | **×4.11** |

**What the corrections changed for W** (strict, 2024–26):
- Lucid $15,152 → $14,531 (−4%); Topstep $11,703 → $10,210 (−13%).
- The look-ahead fix changed no W trade result. Tick rounding and direct sizing moved figures by a few %, and costs
  took about 5%.
- His original lost more: Topstep 2016–26 fell from $4,342 to $2,275, because whole-contract sizing at $1,300 hurts it.

**W vs his original (both at $1,300), strict:**
- **Corrected:** ×2.19 on Lucid and ×4.88 on Topstep over 2016–26; ×1.52 and ×1.91 over 2024–26.
- **Entries 1 minute late:** ×2.05 and ×2.98.
- W still passes the pre-registered bar (≥ +20% on both firms and both periods).
- #868a is close to W, so W's lead over the runner-ups is small.

**Topstep's Live call-up** (it cannot be declined; Live income counted as $0, then a new Combine):

| W on Topstep, strict, corrected | 2016–26 | 2024–26 |
|---|---|---|
| Call-up off (table above) | $11,089 | $10,210 |
| Call-up at $40K paid (Topstep's published average) | $9,975 | $10,210 |
| Call-up at $20K paid | $8,885 | $8,716 |
| Call-up after 3 payouts (worst case, older wording) | $5,528 | $7,031 |

**Why W and not #872i, though #872i shows higher numbers:**
- #872i turns off the "change of character" check (CHoCH). Without it, a setup can appear and later vanish as new bars
  arrive.
- On 30 Nov the live engine sent a trade that the backtest's whole-day replay later dropped. So **#872i's backtest
  figures are not trades the live bot would make**: it fails the replay gate.
- It stays in the forward log only to measure what really happens live.
- **W passed the replay gate on 60 of 60 sessions** (v2, 7 Dec: entry, stop and target compared too; 60/60 for W and his original, before and after the look-ahead fix).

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

### Money (one account each, $1,300 risk, W, strict fills, 2024–26, corrected)
- **Topstep 50K Consistency** (up to 5 accounts): about $10.2K/yr per account. With the Live call-up at $20K paid,
  about $8.7K.
- **LucidFlex 50K** (up to 5 per household, needs CrossTrade $49/mo): about $14.5K/yr per account.
- Both figures are net of platform fees and 1.5% FX (corrected 7 Dec).
- **Plan on less (SELBIAS, 7 Dec):** W's 2024–26 result is lucky even among the top settings. After a 22–25% selection
  haircut: **Lucid about $11.4K/yr, Topstep about $7.6K/yr** per account, still above his original.
- **Start-up cash, one account (BUDGETW):** Lucid $600 covered 90% of historical starts, $1,034 all; Topstep $1,159 / $1,675.
- **What the Lucid figures include:**
  - Lucid's funded scaling plan (#842);
  - the daily loss limit on open losses;
  - the 40% consistency rule.
- **Cash:** evaluation fees and resets only, about $1–4K per account in the worst historical starts.

### What only Jx can do
1. **Decide on switching the bot to W.** Start with one account and watch the forward log against the backtest.
   - **Before any real TopstepX order:** place one practice-account trade and check in TopstepX that the stop-loss
     rests as a *stop* order.
   - The bot sends bracket type 1, and the docs can't be reached from here to confirm what that means
     ([`AUDIT_RESPONSE_20261207.md`](AUDIT_RESPONSE_20261207.md), "new" row).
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
  - Passed: about $12.9K/yr on 5 Lucid accounts at $900 risk (realistic fills), about $3–5K cash.
  - At $1,300 risk (Jx's ~$10K cash budget, #877/#879): **$16.4K/yr 2021–26, $19.1K 2024–26**, after FX and CrossTrade.
    Start-up cash (#881): $3.2K covers 55% of starts, $5.9K 90%, worst $9.9K (incl. CrossTrade $245/mo). Bigger Lucid accounts (100K/150K) do not beat 50K (#879). Plan with 3 Topstep W accounts: about $26K/yr
    before the 22% luck haircut. Fill-bar flaw does not touch these streams (#876).
  - They compete with the friend's strategy for Lucid's 5 slots and need Lucid's answer first.
  - Details in [`OTHER_RESULTS.md`](OTHER_RESULTS.md).
- **Robustness checks on Jx's own streams (8 Dec, #889/#890):**
  - Out of sample, 2010–15: the two New York streams (NQ NY 15, ES NY 15) lost money and did worse than a coin flip,
    so they are killed by the pre-registered rule. The other three barely trade then.
  - Selection luck: ranking on 2016–20 does not predict 2021–26 (ρ 0.10). The haircut is 48%.
  - Plan on about **$8.4K/yr** (2021–26) or $15.4K (2024–26), not $16.4K.
  - The forward log (Sim) is the only clean test before money.
  - Evaluation-vs-funded risk split (#891): keep $1,300 in both phases.
  - Independent strategies at Topstep (#888): FAIL.
- **The previous long version of this page** (every table, 29 Nov):
  [`archive/START_HERE_full_20261129.md`](archive/START_HERE_full_20261129.md).
- **Rules every test follows:** `CLAUDE.md`. **Every figure and its command:** `FIGURES_LEDGER.md`.
