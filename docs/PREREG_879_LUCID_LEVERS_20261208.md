# PREREG #879 (2026-12-08): Lucid levers for Jx's own streams: account size, live bonus, payout timing, price

**Why.** Lucid is the plan's main earner: 5 LucidFlex 50K accounts on the #829 own streams, $12,200 / $11,193 per year
JUDGED / HOLDOUT (#877 Part D). Lucid caps a household at 5 funded accounts across products (11404617), so a sixth
account is not a lever. What is left is how much each account earns.

## Rules (official pages already in the repo, `data/public/help_sitemaps.json.gz` and `prop4_pages.json.gz`)
Sources (support.lucidtrading.com articles):
- 12945790 / 12945795: evaluation and funded account tables;
- 12945796: payouts;
- 12945808: funded scaling;
- 12945815: drawdown;
- 16558826: new live structure;
- 15245873: live scaling;
- 16226050: customization;
- 12890122: LucidPro DLL.

| | 50K (current) | 100K | 150K |
|---|---|---|---|
| Target / EOD MLL | $3,000 / $2,000 | $6,000 / $3,000 | $9,000 / $4,500 |
| MLL locks at (start +) | +$2,100 → +$100 | +$3,100 → +$100 | +$4,600 → +$100 |
| Eval max | 40 micros | 60 | 100 |
| Funded scaling (profit → micros) | <1K 20, <2K 30, 40 | <1K 30, <2K 40, <3K 50, 60 | <1K 40, <2K 50, <3K 60, <4.5K 80, 100 |
| Payout: min day profit / cap per payout | $150 / $2,000 | $200 / $2,500 | $250 / $3,000 |
| Payouts before live | 5 | 5 | 5 |
| Live drawdown / live scaling (profit → micros) | $2,000 / <2K 20, <4K 30, 40 | $3,000 / <2K 30, <4K 40, <6K 50, 60 | $4,500 / <2K 40, <4K 50, <6K 60, <9K 80, 100 |
| DLL (DLL-on configuration) | $1,200 (modelled since #841) | **$1,800 assumed** | **$2,700 assumed** |
| Price, base (list × 0.70, as Jx's 50K checkout $80.50 vs $115) | $80.50 / reset $80 | $195 / reset $195 | $265 / reset $265 |
| Price, list (sensitivity) | $115 / $90 | $279 / $195 | $379 / $265 |

- **Assumed DLL:** the Flex pages do not state DLL amounts for 100K/150K. $1,800 / $2,700 are the LucidPro values, and
  LucidPro also uses $1,200 at 50K. **Support question Q26.**
- **Prices:** the $279 / $379 list prices are from the 2026-11-20 structure scan, not today's checkout. **Jx confirms at
  checkout.** Both rows are register entries marked "risk", not "unknown".
- Everything else is as the 50K model (`scripts/lucid_live_843_20261201.py`: real-time-free EOD MLL, LOCK_FIRST,
  move-to-live at the first payout 5, 14-day cooldown, micros $0.50/side per #850, AUDITW C1–C5, FX 1.5%, CrossTrade
  $49/mo per user).

## Variants (5 accounts, one #829 NQ/ES stream each, through entries, `certain_only`, anti-hedge as #877)
- **S50:** LucidFlex 50K at $1,300 risk (current plan, #877 Part D).
- **S100a / S150a:** 100K / 150K at the same $1,300 risk.
- **S100b / S150b:** 100K / 150K with risk scaled to the MLL: $1,950 / $2,925. The per-trade DLL cap is scaled the same way.
- **Live bonus (information; each size's best risk):** repeatable bonus of 50% of the live profit target, 90% to the
  trader. Targets: 50K $4,000 → $2,000; 100K $6,000 → $3,000; 150K $9,000 → $4,500.
  - It is paid when cumulative live profit (payouts not deducted) reaches n × target and the live account has traded ≥ 20n
    days.
  - Computed from the live account's trades with the live scaling cap applied pro rata (contracts above the cap cut the
    trade's P&L in proportion). This is an approximation outside `recycle()`, so it is reported separately and never
    added to a headline figure.
- **Payout timing (information):** S50 with `Policy.IMMEDIATE` instead of `LOCK_FIRST` on funded accounts.

Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (kill-only), plus JUDGED 2021-01..2026-10. Net $/yr
for 5 accounts.

## Decision
A bigger size replaces 50K only if all of these hold at the **base** price:
1. its SEARCH and VALIDATE are both ≥ S50's;
2. its HOLDOUT is ≥ S50's (kill-only);
3. cash for the Lucid half is ≤ $10,000 (Jx's budget, 2026-12-08).

If the list price reverses the comparison on VALIDATE, the result is "price-dependent": Jx checks the checkout before
buying. Between a and b, the same rule picks a (fewer assumptions) unless b beats a on SEARCH and VALIDATE.

No pass from history. An adopted size goes into the plan as a forward-logged variant.

## When each input is known
- Stream signals: bar by bar (#829 replay).
- Account rules and prices: fixed before the run.
- Move-to-live: on the first payout-5 event, as it happens.
- Bonus: when its two conditions are met in time order.

## Execution
- `uv run python -m scripts.lucid_levers_879_20261208 | tee docs/jx_runs/lucid_levers_879_20261208.txt`
- Re-run once and confirm identical output.
- Records: ledger LUC879, CANDIDATES #879, rules register entries "LucidFlex 100K/150K (own streams #829)".

## Result (2026-12-08; `docs/jx_runs/lucid_levers_879_20261208.txt`, re-run identical)
**Keep LucidFlex 50K at $1,300. No bigger size qualifies.**

Net $/yr for 5 accounts at the base price, SEARCH / VALIDATE / HOLDOUT / JUDGED:

| Variant | SEARCH | VALIDATE | HOLDOUT | JUDGED | Max cash |
|---|---|---|---|---|---|
| S50 | $4,476 | $13,104 | $19,123 | $16,370 | $5.8K |
| S150b ($2,925) | $2,900 | $13,348 | $26,364 | $20,299 | $21.2K |
| S100b ($1,950) | $1,865 | $12,016 | $18,466 | $15,658 | $17.3K |

The same-risk sizes (S100a, S150a) are far worse. S150b fails twice: its SEARCH is lower and it needs $21K of cash (bar
$10K). List prices lower every row by roughly $0.7–3K and change no decision.

- **Live bonus: $0 in every variant.** This is genuine, not a bug: a diagnostic of S50 JUDGED's 10 live accounts shows
  they last 2–14 trading days, and the bonus needs 20.
- **Payout timing:** IMMEDIATE vs LOCK_FIRST differs by under $550/yr either way (SEARCH −$143, VALIDATE +$532, JUDGED
  +$274). Kept LOCK_FIRST.

**Note for the plan.** #877 Part D's Lucid figure ($12,200 / $11,193) was at $900 risk. At the adopted $1,300 the Lucid
half is $16,370 JUDGED / $19,123 HOLDOUT, after FX and CrossTrade.
