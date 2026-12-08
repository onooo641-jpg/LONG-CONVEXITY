# PREREG #882 (2026-12-08): what the unclear firms would be worth if allowed

**Why.** The no-email rule drops firms whose pages are unclear. Jx: "I would lose money opportunities." The rule is
refined: an unclear firm is first priced **as if** the unclear point were allowed. Only a firm whose priced value clears
the bar earns a question to Jx, at most one batch, and only when money is at stake. This test does that pricing.

## Stage 0 (desk, from #878 official pages): which unclear firms can be priced at all
| Firm | Priceable? | Reason |
|---|---|---|
| Earn2Trade Access 50K | **yes** | One-time fee. Published: EOD floor $2,000 locking at +$100 (open losses count), max 40 micros, 40% eval consistency, 5 winning days ≥ $150 per payout, payout caps $2,000/$2,500, 50% of the request paid, 90/10 split, max 3 funded. The 60-day term, price and target come from the `firm:e2taccess` render. |
| OneUp Trader 50K | no (drop) | Must be flat before and during major economic releases (no official list of releases to model). Discretionary 15-day positive-balance warnings in probation. Subscription firm, the type that lost before (#54–#56). |
| TradersYard | no (drop) | No NinjaTrader/Tradovate/ProjectX path on its pages. Funded cap $100K. |
| LifeUpTrading | no (drop) | Payouts in KRW. Country page not captured. CrossTrade needs written permission (rule 1.7). |
| TickTickTrader, EmergeProfit, Savius | no (drop) | Pages block automated reads, so no rules to model. |
| Leeloo, Swiss Firmup | no (drop) | Rules not on readable official pages (#861). |
| Hola Prime, The5ers, AquaFutures, TX3, Uprofit | — | Already KILL (explicit bans). |

## Stage 1: Earn2Trade Access 50K, conditional on bots allowed
- **Book:** #829 own streams exactly as #879 S50 (through entries, `certain_only`, AUDITW C1–C5, $1,300, #850 commission),
  on 3 accounts (the firm's cap).
- **Streams:**
  - the 3 streams **not** used on Lucid would be needed, but all 5 are on Lucid. The plan already uses all 5 own streams
    there.
  - So Earn2Trade is priced as running the **same** streams on 3 more accounts (Lucid allows trading the same strategy
    elsewhere; Earn2Trade bans copiers, so each account would be driven by the bot directly, not copied).
  - The streams used are the first 3 by JUDGED Lucid net. Ranking uses SEARCH only, to avoid selecting on the judged data.
- **Rules:** `realtime_mll=True` (open losses count). The price and target are as read from the render. The 60-day term
  is modelled as a reset if the target is not reached within 60 calendar days. CrossTrade adds $0 (same user licence as
  Lucid).
- **Pass bar (unchanged #878/#861):**
  - ≥ $5,000/yr JUDGED;
  - HOLDOUT ≥ $3,000/yr;
  - cash ≤ $10,000.
- **If it passes:** one batched question to Jx. Earn2Trade's bot policy is unclear, and the copier ban's "batch
  execution" wording is the risk.
- **If it fails:** dropped, with no email.

## When each input is known
- Rules are fixed before the run.
- Stream ranking uses SEARCH 2016–20 only.
- Signals are bar by bar.

`uv run python -m scripts.e2t_access_882_20261208 | tee docs/jx_runs/e2t_access_882_20261208.txt`. Re-run once, identical.
