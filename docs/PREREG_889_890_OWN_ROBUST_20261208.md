# PREREG #889 + #890 (2026-12-08): two robustness checks on Jx's own session streams (kill-only, no parameter changes)

**Plan under test:** the #829 streams on 5 LucidFlex 50K at $1,300 (#879 S50):
- NQ ASIA 30, NQ LONDON 30, NQ NY 15, ES NY 15, ES LONDON 30;
- session ORB, 1.25R, #832 range filters, through entries;
- the S50 pipeline: `C850.recost(scaled(t, 1300/900), "A")`, `M.capped(…, 1200)`, `L.plan`, after FX and CrossTrade.

`gap_nq_886` (GAP NQ 0.25/0.5/0.5, `C875.FILLS`) is reported as a paper row only.

## #889 Out-of-sample 2010-06-07 .. 2016-01-01 (never used to choose anything)
- **Data:** the same Databento 1-minute files as #869. NQ and ES both start 2010-06-06. The Asian session is thin before
  about 2013 (#869 caveat).
- **Per stream** (fixed settings, trades with entry in the window):
  - raw trade net $/yr at $1,300 after Lucid costs;
  - win rate;
  - one-account Lucid recycle $/yr (`L.plan` on that stream alone);
  - single-account coin-flip median (`M.single`: same sizes, random sign, commission kept, 200 runs, seed 1) vs real.
- **Plan:** all 5 streams together, after `no_cross_hedge` among them. There is no friend or W filter: W at Topstep is
  not in the plan.
- **KILL** a stream if both its raw net and its Lucid $/yr are ≤ 0 over 2010–15. A killed stream is flagged to Jx; the
  plan figure without it is reported. No pass is declared from this check.
- **Decision times:** entries, sizes and exits come from each stream's own bars (the replay-gated #829 code). Nothing
  is selected in this check.

## #890 Selection haircut (as SELBIAS did for W)
- **Pool:** every candidate the #826/#828/#829/#832 selections chose from. That is the #832 pool: NQ/ES/YM/RTY ×
  ASIA/LONDON/NY × 15/30/60 = 36 streams. Same code, same through entries, $1,300, S50 pipeline, one LucidFlex account
  each.
- **Score S** = SEARCH 2016–20 $/yr, known at the end of 2020. **Outcome H** = JUDGED 2021-01..2026-10 $/yr (HOLDOUT
  2024–26 also reported).
- **Rule:**
  1. Spearman between S and H over the 36, with its p-value.
  2. Median H of: all 36; the top 5% by S (= top 2); the top 5 by S (sensitivity, the plan's own size).
  3. The kept 5 streams' mean H, and each kept stream's percentile among all 36 by H.
  4. **Haircut** = 1 − (median H of the top 5% by S) / (mean H of the kept 5). The top-5 version is also reported.
  5. **Plan figure after the haircut** = S50 JUDGED $16,370 × (1 − haircut), and HOLDOUT $19,123 × (1 − its own
     HOLDOUT haircut).
- **Flag** (not a kill) if the haircut-corrected JUDGED plan figure falls below $10,000/yr.

## Records
- Command: `uv run python -m scripts.own_robust_889_890_20261208 | tee docs/jx_runs/own_robust_889_890_20261208.txt`.
  Re-run once and confirm identical output.
- Results go to START_HERE "Other things worth knowing", NOTES_JX, FIGURES_LEDGER (ROB889, SEL890) and CANDIDATES.

## Addendum A (mechanical, before any output)
`scipy` is not installed. The Spearman rho is computed from pandas ranks. Its p-value is a two-sided permutation test
(10,000 shuffles, seed 1). No rule changed.

## Addendum B (after seeing 2010-15 trade counts, before any dollar result)
- **What happened:** the first run crashed because the Lucid plan has no events when a stream barely trades. The fixed
  range filters are absolute points (NQ 20–150, ES 8–60), and prices in 2010–15 were 3–8× lower.
- **2010–15 trade counts:**

  | Stream | Trades 2010–15 | Note |
  |---|---|---|
  | NQ ASIA 30 | 4 | not informative |
  | NQ LONDON 30 | 11 | not informative |
  | NQ NY 15 | 120 | mostly 2014–15 |
  | ES NY 15 | 125 | mostly 2014–15 |
  | ES LONDON 30 | 26 | not informative |
  | gap_nq_886 | 400 | |

- **Mechanical fix:** a window with no account event scores $0.
- **Information-only sensitivity:** each year's range filters are scaled by that year's median close divided by the
  2016–20 median close. Nothing else changes. Its figures are reported, but no kill, pass or plan change comes from it.
  The kill rule applies to the fixed settings as registered.

## Result (`docs/jx_runs/own_robust_889_890_20261208.txt`): both checks FLAG the plan

### #889 2010–15: the two New York streams are killed by the registered rule
| Stream (fixed settings) | Trades | Raw net $/yr | Lucid 1 account $/yr | Real vs coin flip $/yr | Verdict |
|---|---|---|---|---|---|
| NQ ASIA 30 | 4 | +$474 | $0 | $0 vs $0 | not informative |
| NQ LONDON 30 | 11 | +$643 | $0 | −$14 vs −$29 | not informative |
| **NQ NY 15** | 120 | **−$4,615** | **−$374** | −$374 vs +$290 | **KILL** |
| **ES NY 15** | 125 | **−$4,470** | **−$360** | −$389 vs +$370 | **KILL** |
| ES LONDON 30 | 26 | +$1,617 | +$151 | +$294 vs −$58 | survives (few trades) |
| gap_nq_886 (paper) | 400 | −$11,253 | +$125 | −$533 vs +$587 | paper row |

- **Plan, 5 accounts, 2010–15:** −$1,154/yr. Without the two New York streams: 2010–15 −$437, 2021–26 $2,856, 2024–26
  $1,442 (3 accounts).
- **Information only (filters scaled to price):**
  - plan +$1,653/yr;
  - ES NY +$1,880 on Lucid, but raw −$6,710;
  - NQ NY −$82 on Lucid, raw −$17,183.
- **Reading:**
  - In 2010–15 the New York streams lost on raw trades and did worse than a coin flip on the same sizes.
  - Their 2016–26 profit is not a property of the rule in every market regime. The friend's strategy showed the same
    (#869).

### #890 selection haircut: 48% (JUDGED), 20% (HOLDOUT)
- **2016–20 ranking does not predict 2021–26** across the 36 candidates: Spearman 0.10 (p 0.55) for JUDGED, 0.21
  (p 0.21) for HOLDOUT.
- **Median one-account $/yr, JUDGED (HOLDOUT):**
  - all 36: $1,212 ($1,265);
  - top 5% by SEARCH: $2,029 ($3,764);
  - kept 5 mean: $3,932 ($4,684).
- **Kept streams by 2021–26:** NQ NY 15 sits at the 94th percentile and ES NY 15 at the 97th. Both ranked low on
  2016–20 (5th and 23rd), so their later strength was not what the selection saw.
- **Plan after the haircut:** JUDGED $16,370 → **$8,446/yr** (FLAG, below $10,000); HOLDOUT $19,123 → $15,369. Top-5
  sensitivity: $11,081 / $23,302.
- **Structural floor (information):** a typical session stream earns about $1.2K/yr per Lucid account (pool median),
  about $6K/yr for 5 accounts.

### What follows (no rule change; for Jx)
- Plan on **$8–11K/yr**, not $16K, for the 5-account own-stream plan.
- The New York streams carry most of the 2021–26 figure. They failed 2010–15. The forward log is the only clean test.
- Nothing is dropped automatically. The pre-registration says flag; going live stays Jx's call with these figures.
