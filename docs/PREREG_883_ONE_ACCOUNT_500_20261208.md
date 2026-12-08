# PREREG #883 (2026-12-08): one account on $500: which strategy and settings

**Why.** Jx has $500 and can run only one account. He asks which strategy (W, the friend's original, or the #829 session
streams), with which settings, gives the best outcome with the highest certainty.

## Account
- One LucidFlex 50K: $80.50, reset $80, the Lucid model of #879 S50.
- DLL $1,200 cap, #850 micro commission, move-to-live at payout 5.
- CrossTrade $49/mo is counted, because any bot at Lucid needs it.
- Topstep is out (no-email rule).

## Candidates (all `certain_only`, strict through/through fills, AUDITW C1–C5)
1. **W** at $1,300 and at $900.
2. **The friend's original** at $1,300 and at $900.
3. **Each #829 stream alone** at $1,300: NQ ASIA, NQ LONDON, NQ NY, ES NY, ES LONDON.
4. **Non-overlapping session bundles on one account at $1,300:**
   - NQ3 (NQ ASIA + LONDON + NY);
   - ES2 (ES LONDON + NY);
   - MIX3 (NQ ASIA + ES LONDON + ES NY).
   - The sessions in a bundle never overlap, so one account holds one position at a time.

## Method
Measures:
- One start on the 1st of each month, 2016-01..2025-10 (118 starts), as in #881.
- Per start:
  - the deepest cash including CrossTrade;
  - whether **$500 covers it**;
  - the 12-month net after CrossTrade;
  - days to the first payout.
- Window $/yr (SEARCH / VALIDATE / HOLDOUT / JUDGED) after FX and CrossTrade, from one continuous run as in #879.

## Decision
1. **Eligible:** JUDGED > $0 and HOLDOUT > $0 after CrossTrade.
2. **Pick:** among eligible candidates, the highest share of starts that $500 covers. A tie within 5 points goes to the
   higher median 12-month net. The 2024–25 starts are reported alongside.
3. **Selection bias:** choosing among 13 candidates on the same history makes the winner look better than its future.
   The result is a choice, not a pass. The winner is already in, or gets, a forward log.

## When each input is known
- Signals are bar by bar.
- Rules and prices are fixed before the run.
- Each start uses only trades after it.

`uv run python -m scripts.one_account_883_20261208 | tee docs/jx_runs/one_account_883_20261208.txt`. Re-run once, identical.

**Addendum A (before any result):** `recycle()` walks the end-of-day limit one trade per day. Bundles are therefore
collapsed to one row per day with #877 addendum A's `daily()`, which is exact for trades that never overlap. The $1,200
DLL cap is then applied to the day's total.

## Result (2026-12-08; `docs/jx_runs/one_account_883_20261208.txt`, re-run identical)
**Pick: ES NY session stream (#829) at $1,300.** No candidate is safe on $500.

| Candidate (1 Lucid account) | JUDGED $/yr | HOLDOUT $/yr | $500 covers | 12-month net, median | below $0 at 12 months | cash for 90% |
|---|---|---|---|---|---|---|
| **ES NY $1,300 (Jx #829)** | **$7,304** | **$10,269** | 20% | **$2,600** | 34% | $2,911 |
| W $1,300 (Jx) | $6,290 | $5,913 | 24% | $2,198 | 45% | $4,363 |
| Friend original $1,300 | $4,639 | $5,794 | 24% | $1,807 | 40% | $2,613 |
| NQ NY $1,300 (Jx #829) | $6,400 | $8,198 | 18% | $1,060 | 34% | $5,017 |
| NQ3 bundle $1,300 | $3,816 | $3,889 | 10% | $359 | 45% | $4,322 |

- CrossTrade at $49/mo, over the 140–200 days before the first payout, takes $230–330 of the $500 on its own.
- The pick was chosen from 13 candidates on the same history, so it is optimistic. ES NY's SEARCH (2016–20) was only
  $1,509/yr.
- W at $1,300: SEARCH was only $74/yr. Under `certain_only`, W is far below its old allow-rule figures ($11.4K).

## Addendum B (2026-12-08, information): cash covering 50% of starts
Jx asked for the 50% level. Same `start_job` as above (incl. CrossTrade), for the pick and W. Output:
`docs/jx_runs/one_account_50pct_883b.txt` (`uv run python -m scripts.one_account_50pct_883b`, re-run identical).

| One Lucid account | 50% | 55% | 75% | 90% | 2024–25 starts, 50% |
|---|---|---|---|---|---|
| ES NY $1,300 | $1,137 | $1,273 | $1,783 | $2,911 | $1,270 |
| W $1,300 | $1,611 | $1,826 | $3,314 | $4,363 | $1,192 |

For comparison, the 5-account plan (#881, incl. CrossTrade): 50% $2,702, 90% $5,880.

## Addendum C (2026-12-08, before running; information): levers for a $500 start
Jx has $500. Same `start_job` method, ES NY stream and W. Variables:
- risk per trade: $600 / $900 / $1,300;
- **with or without CrossTrade.** Without it means the bot runs inside NinjaTrader itself; feasibility and licence cost
  are not verified.

Reported:
- share of starts $500 covers;
- the 50% cash level;
- the median 12-month net;
- JUDGED $/yr for one account (window run, as above).

Output: `docs/jx_runs/one_account_levers_883c.txt` (`uv run python -m scripts.one_account_levers_883c`). Re-run identical.

### Addendum C result (`docs/jx_runs/one_account_levers_883c.txt`, re-run identical)
| One Lucid account | $500 covers (with CrossTrade) | $500 covers (no CrossTrade) | JUDGED $/yr (no CrossTrade) | 12-mo median (no CrossTrade) |
|---|---|---|---|---|
| ES NY $600 | 14% | 58% | $2,401 | $397 |
| **ES NY $900** | 25% | **64%** | $5,123 | $1,826 |
| ES NY $1,300 | 20% | 40% | $7,892 | $3,188 |
| W $1,300 | 22% | 34% | $6,610 | $2,731 |

- **CrossTrade is the biggest lever for a $500 start.** Its $49/mo before the first payout is most of the cash need.
- Lucid supports NinjaTrader (official 11404614) and permits automated systems (11404728), so the bot could run inside
  NinjaTrader as a NinjaScript strategy.
- **Not verified:** whether Jx's NinjaTrader licence allows automated strategies on a Lucid (CQG) connection at no cost.
- W at $1,300 here is scaled from a $900 simulation (22%), not simulated directly (24%, main table). The difference is
  rounding of contracts.
