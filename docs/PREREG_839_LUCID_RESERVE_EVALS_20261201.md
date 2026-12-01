# PREREG #839 (2026-12-01): a reserve evaluation per Lucid account (less downtime between funded accounts)

**Why.**
- In #829 each LucidFlex account is funded only 23–40% of the time (2021–26). The rest goes to evaluations.
- Lucid's own page (11404617) allows up to 10 evaluations per household, **5 in reserve while 5 funded accounts are active,
  and reserve evaluations may be traded.**
- If each funded account has a reserve evaluation trading the same stream, a reserve that passes while the funded account is
  alive can replace it the moment it fails. Downtime falls.

**Assumed mechanics (to confirm with Lucid; support question 12):**
- A reserve evaluation that reaches its target waits, passed, and stops trading. It is activated as funded the day a funded
  slot frees.
- Only then is a new reserve evaluation bought for that slot.

**Simulation, per stream (exact pieces from `backtest/recycle.py`):**
- **Evaluation phase from time t:** `recycle()` on the stream's trades from t. Its first `passed` event gives the pass time
  and the evaluation money spent up to then.
- **Funded phase from time t:** `recycle()` with `instant_funded=True` and no fees on the trades from t. Its first
  `funded_bust` or `xfa_complete` gives the end, and the cash up to then is the payouts.
- **No reserve (validation):** eval → funded → eval … must reproduce plain `recycle()` on the stream within 1% of net
  2021–26. If not, the test stops.
- **With a reserve:** when a funded account starts at time a, a reserve evaluation starts at a.
  - If it passes before the funded account ends at e, it waits, and the next funded account starts at e.
  - Otherwise the next funded account starts at the reserve's pass time.
  - A new reserve starts whenever a funded account starts.
- Streams, fills (touch; through reported), LucidFlex 40% model and anti-hedge as #829.

**PASS (#839), 2021-01..2026-10, 5 streams** — all of:
1. validation passes;
2. net/yr ≥ 1.2 × the no-reserve net/yr;
3. HOLDOUT net/yr > no-reserve HOLDOUT;
4. cash on hand ≤ $10,000.

```
uv run python -m scripts.reserve_839_20261201 | tee docs/jx_runs/reserve_839_20261201.txt
```

## Result (2026-12-01; `docs/jx_runs/reserve_839_20261201.txt`): STOPPED, validation failed
- Chaining the recycle pieces with **no** reserve gave $120,416 for 2021–26, against $87,068 from plain `recycle()` (+38%).
  The bar was 1%.
- **So the piece simulation does not reproduce the model, and its reserve figures ($26.4K/yr against $20.7K/yr pieces-only)
  are not evidence.** Cash on hand printed as $0, a second sign of a bug.
- Per the registered rule, #839 stops here. Any fix is a new registration (#839b) with the same checks.

## #839b (registered 2026-12-01, before re-running): the bug and the fix
- **Bug:** the pieces used the timeline's `cash` column as net money. In `recycle()` that column is cumulative payouts only;
  costs are in the `cost` column (as `scripts/portfolio_20261120.daily_from_recycle` uses them).
  - So evaluation fees were dropped, which explains the +38% and the $0 cash on hand.
- **Fix:** each piece's money path is `cash − cost`. Nothing else changes: design, assumed reserve mechanics and checks are as
  #839, validation first.
- I have seen #839's (invalid) reserve figures. Since the fix only repairs the accounting the validation checks, the same
  registered checks decide #839b.

## #839b result (2026-12-01; re-run identical; `docs/jx_runs/reserve_839b_20261201.txt`): PASS, conditional on Lucid's reserve mechanics
- **Validation:** pieces with no reserve = plain `recycle()` exactly ($87,068 2021–26; holdout $42,027; through fills
  $75,708 / $34,827).

  | 5 Lucid accounts | No reserve | With a reserve evaluation |
  |---|---|---|
  | Touch fills, 2021–26 | $14,951/yr, cash $3,046 | **$19,190/yr**, cash $3,124 (+28%) |
  | Touch fills, holdout | $14,875/yr | $17,826/yr |
  | Through fills, 2021–26 | $13,001/yr, cash $3,766 | **$17,550/yr**, cash $3,902 (+35%) |
  | Through fills, holdout | $12,326/yr | **$17,719/yr** |

- **All four checks pass.**
- **Conditions:**
  - Lucid must confirm that a reserve evaluation that passes while 5 funded accounts are active waits, and then becomes funded
    when a slot frees (support question 12).
  - Each funded account and its reserve trade the same stream at the same moment. That is copying between one's own accounts,
    which Lucid permits ("trade copiers are permitted"); it is not hedging.
- **Planning figure if Lucid confirms:** about $17–19K/yr from 5 Lucid accounts plus 5 reserves, with about $3–4K of cash.
