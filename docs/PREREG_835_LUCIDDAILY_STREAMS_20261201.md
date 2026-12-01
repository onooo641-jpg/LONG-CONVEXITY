# PREREG #835 (2026-12-01): #829's five streams on LucidDaily at its best shape (1.5R)

**Why.**
- #829 fills Lucid's 5-account household cap with LucidFlex.
- If the cap counts per product (an open question to Lucid support), LucidDaily could hold 5 more accounts.
- #826 found LucidDaily pays zero-edge trades best at 1.5R ($3.0K/yr per account at about 200 trades a year).

**Streams.** NQ ASIA 30m, NQ LONDON 30m, NQ NY 15m, ES NY 15m, ES LONDON 30m.
- Exactly #829's sessions, ranges and filters. Only the target changes, to 1.5R (from #826, not from any result).
- Anti-hedge across the 5.

**Product.** LucidDaily $85.40 (`LD` model: 50% evaluation consistency, as modelled since prop search 3).

**PASS (#835), 2021-01..2026-10** — all of:
1. net ≥ $8,000/yr;
2. HOLDOUT > 0;
3. cash ≤ $10,000;
4. coin-flip portfolio median > 0 on VALIDATE;
5. replay gate: the targets change, so 2 days per stream are spot-checked with the #828 replay (≥ 98%).

**Also reported:** the combined 10-account figure (#829 on LucidFlex + #835 on LucidDaily), as information. Both stream
sets trade at the same times in the same direction, so the anti-hedge filter does not apply between them. The two accounts
running a stream hold the same position.

```
uv run python -m scripts.luciddaily_835_20261201 | tee docs/jx_runs/luciddaily_835_20261201.txt
```

## Result (2026-12-01; re-run identical): PASS, usable only if Lucid counts the cap per product
**Run:** `docs/jx_runs/luciddaily_835_20261201.txt`.
- **5 LucidDaily accounts at 1.5R:** 2021–26 **$12,693/yr**, cash on hand $5,466. HOLDOUT $10,649/yr; VALIDATE
  $14,535/yr.
- **VALIDATE coin-flip portfolio:** median $8,255/yr (> 0).
- **Replay gate:** all 5 streams at 1.5R, 60 of 60 days identical (`docs/jx_runs/replay_835_nq_20261201.txt`,
  `replay_835_es_20261201.txt`). That is more than the registered 2-day spot check.
- **Information:** 10 accounts (#829 on LucidFlex + #835 on LucidDaily) make **$27,645/yr** (holdout $25,524) with $6,471
  cash on hand. Each stream trades on two accounts with the same direction and timing.
- **Condition:** Lucid's support must confirm that the 5-funded-account cap counts per product (question 9). If the cap
  counts across products, #835 cannot be used.

## Closed (2026-12-01): Lucid's cap counts across products
- Lucid's own page (support.lucidtrading.com 11404617 "Maximum Number of Accounts", captured in
  `data/public/help_sitemaps.json.gz`): "Up to 5 active funded accounts per household … **Different types of funded accounts
  combined may not exceed 5 accounts total.**"
- So #835's second set of 5 LucidDaily accounts **cannot be used**. #835 stays recorded as a backtest PASS, but it is not
  usable. Support question 9 is answered.
- **Noted for later:** the same page allows up to 10 evaluation accounts, with 5 kept "in reserve" (and tradeable) while 5
  funded accounts are active. A reserve evaluation that is already passed could replace a failed funded account at once,
  cutting the evaluation downtime in #829's recycling. Modelling it needs a recycle change: a candidate test, not run.
