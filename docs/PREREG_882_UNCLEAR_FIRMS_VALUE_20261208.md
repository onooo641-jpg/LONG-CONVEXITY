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

## Addendum A (2026-12-08, before the run): Earn2Trade Access 50K values read from `prop7_render_e2taccess.json.gz`

**Price:** $165 one-time, reset $160 (article 2159050 / 11183609). Promo $99 / reset $94 (code GETACCESS, 40% off), as a
sensitivity only.

**Rules, as modelled:**
- **Target $3,000, assumed.** The /access page rendered only the 25K tab ($1,500 target, $1,000 DD, 2 contracts). Every
  other 50K figure is exactly 2× the 25K one ($2,000 DD, 4 contracts, $2,000 payout cap).
- **Drawdown:** EOD floor $2,000, locking at +$100. Open losses count (18682478), so `realtime_mll=True` in both phases.
  This is stricter than Lucid's EOD.
- **No DLL**, so trades are not capped. The Lucid book's $1,200 cap is dropped.
- **Contracts:** 40 micros fixed, no funded ladder.
- **60-day term:** `combine_max_days=60`.
- **40% eval consistency.**
- **Payout:**
  - 5 winning days ≥ $150 and a positive cycle;
  - the request is min(profit, $2,000) for payouts 1–2 and $2,500 from payout 3; 50% of the request is paid, 90% split.
  - In `recycle()` this is `payout_share=0.5` with a gross cap of $1,000 for payouts 1–2 and $1,250 from payout 3.
  - `recycle()` has one cap, so the run reports both caps as **bounds**; the decision uses the $1,000 (low) bound.
  - Minimum gross payout: $250.
- **Funded life:** after 3 payouts the account is "eligible for review" for Live; staying on LiveSim is allowed.
  - Main case: stay on LiveSim (no payout limit).
  - Sensitivity: the account ends after 3 payouts.
- **1 trade per 7 days:** not modelled. Most streams trade on most days.

**Official wording found, not a verdict here (it is what the batched question would be about):**
- Terms and conditions: "You shall not create or use any program, tags, markers, bots ... to automatically access or
  manipulate the Service".
- Prohibited conduct (9286647): "Utilizing software, artificial intelligence, or ultra-fast data entry techniques that
  could ... provide an unfair advantage".
- Copier ban (12034590): "batch execution across multiple accounts is not permitted".

Eligibility: non-US citizens are eligible via W-8BEN, except sanctioned countries. Malaysia is not sanctioned.

## Result (2026-12-08; `docs/jx_runs/e2t_access_882_20261208.txt`, re-run identical)
**FAIL, even if bots were allowed. Dropped, no email.**

The top 3 streams by SEARCH were ES:LONDON, ES:NY and NQ:ASIA. Every single stream loses at Access in SEARCH.

| Case (3 accounts, net $/yr after FX) | SEARCH | VALIDATE | HOLDOUT | JUDGED | max cash |
|---|---|---|---|---|---|
| $1,000 cap, list $165 (decision case) | −$1,093 | −$2,178 | −$356 | −$1,017 | $13.1K |
| $1,250 cap, list | −$1,132 | −$3,339 | −$5,597 | −$4,296 | $25.5K |
| $1,000 cap, promo $99 | $600 | $1,888 | $3,653 | $2,905 | $6.4K |
| $1,000 cap, ends after 3 payouts | −$1,933 | −$7,759 | −$7,142 | −$7,403 | $43.2K |

**Why it fails where Lucid works:**
- Open losses count against the floor (Lucid's EOD floor ignores them).
- There is no DLL to cap a bad day.
- Only half of each request is paid out, against a $165 fee.

Even the 40%-off promo gives $2.9K/yr, below the $5K bar.

**The other unclear firms** (OneUp, TradersYard, LifeUp, TickTickTrader, EmergeProfit, Savius, Leeloo, Swiss Firmup)
cannot be priced from official pages (Stage 0 table above), so they are dropped. **Money left on the table by not
emailing: none found.**
