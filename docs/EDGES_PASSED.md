# Edges that passed: non-prop, own capital or approval-gated (updated 2026-11-29)

**"Passed" means:** an edge passed a pre-registered backtest, held on data it had never seen, and survived the robustness checks
(harsh fills, minute-level fill reality, capacity, venue order limits).
**None has traded live yet.** The forward paper test, 2026-12-01 → 2027-01-26, is the gate before real money.
All figures use **harsh fills** (price must trade 2% through the bid, costs × 3) unless marked otherwise. Each figure has a row in
`docs/FIGURES_LEDGER.md` and raw output in `docs/jx_runs/`.

## The six main ideas, and where each sits on this page
| # | Main idea | Status | Section |
|---|---|---|---|
| 1 | Prop-firm recycling (Topstep, Lucid) | works; prop workstream | `docs/START_HERE.md` section 4 (not repeated here) |
| 2 | Buying forced liquidations (wick bids: #529, #636, plus #569/#536/#555) | **passed** | A and B |
| 3 | Approved order-flow roles (UniswapX, CoW) | profitable for approved players | C |
| 4 | Hedged public token sales (NF43) | profitable in all 6 past sales | C |
| 5 | Zero-fee market-making on Lighter (NF40) | **not passed**: Stage 2 sessions 2026-11-30 and 12-02 | D |
| 6 | Bittensor subnet momentum (#627) | **not passed**: near-miss (t 1.77), forward only | D |

## A. Passed every check so far (run these)
| Rank | Edge | $/yr, $15K pot, harsh | Evidence | Gate left | Main risks |
|---|---|---|---|---|---|
| 1 | **#529 resting bids under liquidation wicks, Hyperliquid** (#389 + #522 on one pot) | **~$15–16K** (R12 $15,118; scales to ~$61K on $60K, R7) | out of sample 2025–26 +2.66%/fill (t 10.6); eras 2018–26 (D1/D4); R1, R2, R6, R7; R8 minute fills real (median $4M at the bid); S2d no margin reserved; R12 order limits fit | forward N10/N10b/N10c to 2027-01-26 | SC Malaysia Investor Alert List names Hyperliquid; crash regimes; competition for wicks |
| 2 | **#529 on dYdX** (not on the SC list) | **~$10K** (R12: 100-order cap, real fills only) | R9 robust ($27.7K/yr uncapped); R10 83% fills real; R12 dYdX tier caps a $15K subaccount at 100 stateful orders | forward N18 (scored with the cap) | thin depth (median $2.8K at the bid); ~$16K needs 300 orders (unproven) |
| 3 | **#636 wick bids on Paradex** | **~$3.4K** (fees charged; bot orders are "Pro") | R5 unseen 2024–26; R9 robust; R12 limits fit | forward N15 | small |

### #529 capital and start risk (2026-11-29)
- **Per year on the pot, harsh fills** (R13, Hyperliquid 2024–26; per-fill cap = pot ÷ 10):

| Pot | Per year |
|---|---|
| $5K | ~$5.2K |
| $10K | ~$10.2K |
| $15K | ~$15.1K |

  The return is about 100% at every size. **R13 PASS:** funding on overnight holds pays longs on crash days (+$0.9K/yr), and all frictions together give $15.8–17.8K/yr on $15K.
- **Money needed to start** (`docs/PREREG_529_START_RISK_20261129.md`, $15K pot):
  - deepest drop below the start: 1 in 10 worse than −$3,150, worst −$7,423 (Binance 2020–26 path);
  - 12-month result: losing in 4% of starts (worst −$993);
  - **keep a reserve of ~20% of the pot.**
- **Frictions checked (R13):**
  - open-gap rejections: 1 fill of 3,125;
  - delisted holds: 2 fills (−$0.3K/yr if counted at −50%);
  - venue order limits: R12.

**Running A together:** about **$28K/yr on ~$30K capital** (HL + dYdX + Paradex, separate accounts; monthly HL–dYdX correlation −0.04).
Without Hyperliquid it is about **$13K/yr**. #389, #520 and #522 are parts of #529, not extra income.

**Tool:** `tools/wick529/planner.py`.
- Dry run only. Flags: `--dydx`, `--paradex`, `--no-hyperliquid`, `--pot`.
- dYdX is capped at 100 orders.
- Go-live steps are in `docs/HANDOFF_529_GO_LIVE.md`.

## B. Passed, but small, overlapping or fragile (forward test only, no money yet)
| Edge | Estimate | Why not in A |
|---|---|---|
| #569 hourly forced-flow bids on HL | ~$4.4K/yr (out of sample t 2.74) | **not durable** (D3: 2022 −0.30% on Binance 2020–23); forward N14 only |
| #536 new-listing wick bids (Aster/dYdX, first 30 days) | out of sample +1.74%/fill (t 2.29) | fragile: the top 10 fills are 109% of profit; durable on Binance 2020–23 (D3) but not on 2018–19 spot (D4); forward N13 |
| #555 Upbit pump-day short | ~$3.9K/yr | **not durable** (D13: 2020–23 −5.4%, 2021 mania −7.2%); regime bet; forward N12b only |

## C. Profitable, but only with approval or on events
| Edge | Evidence | What it needs |
|---|---|---|
| **NF43 hedged public token sales** | all 6 2025 sales with an HL pre-launch market traded above the sale price; cost-lock hedge median +108% of allocation (worst +18%) | Jx's KYC on Sonar/Echo, Legion and Buidlpad; per-sale Malaysia eligibility; hedge only if the terms allow it; ~5 sales/yr; forward log `docs/NF44_SALE_LOG.md` |
| **UniswapX quoting #371** (Arbitrum) | newly approved quoters kept about $52–85K/yr gross; quoter server and executor built and tested | Uniswap Labs approval (intake form; `docs/UNISWAPX_QUOTER_APPLICATION_DRAFT.md`) |
| **CoW Protocol solving #364–#368** | new small teams earn $23K–386K/yr | CoW onboarding is paused; reminder 2026-12-15 |

## D. Main ideas still being tested (not passed, no money)
| Edge | Where it stands | Decides |
|---|---|---|
| NF40 zero-fee market-making on Lighter | session 1: about +1 bps on minor coins before real fills; likely ~0 after | Stage 2 sessions 2026-11-30 and 12-02 (`docs/PREREG_BATCH_NF40_20261128.md`) |
| #627 Bittensor subnet alpha momentum | Stage 2 +6.93%/month, t 1.77 (bar 2.0); about half the return is staking yield; TAO hedge would run on Hyperliquid | forward radar N16 from 2026-12-01, first review 2027-03-31 |

## E. Dropped from the list after robustness checks (for the record)
- #397 cascade-day reversal: NOT DURABLE (D12). It loses in bear markets: 2018–19 −0.36%, 2022 −4.28%.
- #683 new-listing hourly bids: NOT ROBUST under harsh fills (R9).
- Aster #529: not robust (R9).
- #385 pre-launch perp short: Stage 2 FAIL.
- Everything else is in `docs/START_HERE.md` sections 6–8.

## Calendar
- **Paper logs start 2026-12-01:**
  - N10/N10b/N10c (#529 HL);
  - N13–N19 (dYdX, Paradex, Luno, #536, #569);
  - N20–N23.
- **Reviews:** #529 on 2027-01-26, NF42 on 2027-01-31.
- **CoW reminder:** 2026-12-15.
