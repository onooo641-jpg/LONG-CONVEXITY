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
