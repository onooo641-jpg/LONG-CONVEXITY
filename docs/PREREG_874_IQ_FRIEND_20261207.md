# PREREG #874 (2026-12-07): W and his original at IQ Capital Flex 50K

**Question (Jx, 2026-12-07: "What about IQ Capital, can it work?").** What W ($1,300) and his original ($900) earn per
account per year at IQ Capital Flex 50K, under both fill-bar rules, next to Lucid and Topstep.

**Stage 0 (desk, already done in #860 and the register):** Malaysia accepted, bots allowed. The rules gate shows 0 unknown.
Compliance items that the model cannot settle are listed in the result, not priced:
- 7.8, "own" bot: the code was written by the friend; W is Jx's settings;
- account rolling ban: Q24, unanswered;
- the 15-second hold rule (7.4);
- the second DLL violation.

**Data / trades.** Databento NQ 1m, 2016-01..2026-10. Corrected AUDITW model: C1 leg fix, C2 tick snap, C3 direct sizing.
Fills are strict (`through`). Two cases are run: `fill_bar_target` `allow` and `certain_only`.

**IQ model (`XFARules`, values from `backtest/rules_register.py`):**

| Rule | Value |
|---|---|
| Target | $3,000 |
| Trailing drawdown | $2,000, end of day (`realtime_mll=False`); locks at start when profit reaches $2,000 or on a payout |
| Payout | 5 winning days ≥ $250 each; 50% of profit, capped at $1,000 (conservative); 90% split; profit since last payout required |
| Price | one-time $139 (promo); every breach is bought again at $139 |
| Monthly fee | none |
| Contract cap | 50 micros |
| Commission | micro $0.75/side: $1.50 round turn vs the engine's $1.24, so each trade is charged +$0.26 × contracts |
| API | CrossTrade $49/mo charged to one account (same as Lucid) |
| FX | 1.5% |
| Inactivity | ≥ 1 trading day in every 8-day window, both phases |

**DLL $1,300, two readings (a band):**
- **soft (upper):** each trade loss is capped at $1,300, and the account continues;
- **hard (lower):** `daily_loss_limit=1300`, so the first hit ends the account. IQ's rulebook ends it only on the 2nd
  violation, so the truth lies between.

**Windows:** 2016–26 time-weighted and HOLDOUT 2024-01..2026-10, as in AUDITW/FILLBAR.

**Knowable at decision:** orders from closed bars only (C1; replay gate v2 60/60). The account rules act on closed trades
and on end-of-day balances as they happen.

**Pass (per strategy):**
- IQ ≥ $3,000/yr in both windows, on the soft and the hard reading, under `certain_only` (until FILLBAR-B settles the
  fill-bar order);
- **and** above Lucid in the same cell.

Otherwise IQ is not added to the plan. Whatever the numbers, IQ is used only after the compliance items above get written
answers.

```
uv run python -m scripts.iq_friend_874_20261207 | tee docs/jx_runs/iq_friend_874_20261207.txt
```

## Result (2026-12-07, `docs/jx_runs/iq_friend_874_20261207.txt`, re-run identical; ledger IQ874)
| Strategy | Fill bar | Lucid | Topstep | IQ soft DLL | IQ hard DLL |
|---|---|---|---|---|---|
| Original $900 | allow | 2,464 / 5,158 | 2,667 / 5,910 | 802 / 5,125 | 802 / 5,125 |
| Original $900 | certain_only | 1,008 / 3,353 | 609 / 1,386 | −1,174 / 1,619 | −1,174 / 1,619 |
| W $1,300 | allow | 11,408 / 14,531 | 11,089 / 10,210 | 10,024 / 16,190 | −65 / −747 |
| W $1,300 | certain_only | 2,779 / 3,919 | 1,383 / 1,370 | 1,469 / 2,420 | −4,979 / −6,660 |

$/yr per account, 2016–26 / HOLDOUT.

**Decision: FAIL for both.**
- Under `certain_only`, IQ is below $3,000 and below Lucid in every cell.
- IQ's $1,300 DLL equals W's risk, so a full stop plus slippage breaks it. If that ends the account (hard reading), W
  loses money even on the optimistic engine. The rulebook's real rule (2nd violation ends it) lies between the two readings.
- Re-check only if FILLBAR-B puts W near the `allow` figures. Even then IQ is no better than Lucid, and it adds the
  compliance unknowns (own-bot 7.8, rolling ban Q24, 15-second rule).
