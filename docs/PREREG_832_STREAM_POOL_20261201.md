# PREREG #832 (2026-12-01): choosing the 5 Lucid streams from a wider pool (configuration search)

**Why.** #829's five streams are fixed: 3 NQ from #828, plus the 2 ES chosen in #829. Two are weak: ES LONDON (about
$0.8K/yr per account in 2021–26) and NQ ASIA (about $2K). A wider pool, chosen only on SEARCH years, may fill Lucid's 5 slots
better.

**Pool (36 configurations).**
- Markets: NQ, ES, YM, RTY (micro contracts).
- Sessions: ASIA, LONDON, NY. Range L ∈ {15, 30, 60}.
- Strategy and target: `strategies/session_orb.py`, 1.25R.
- Range limits per market, from #826's commission rule (≤ ~22 micros at $900 risk) plus a floor of ~3 micros:

  | Market | Range limits | Point value per micro |
  |---|---|---|
  | NQ | 20–150 | $2 |
  | ES | 8–60 | $5 |
  | YM | 80–600 | $0.5 |
  | RTY | 8–60 | $5 |

- Costs: micro commission as for MNQ. Tick values in the engine's 0.25-point units: YM 0.125 with a 4-tick exit slip;
  RTY 1.25 with a 0.4-tick slip.

**Product.** LucidFlex 50K DLL ON, 40% rule.

**Selection (SEARCH 2016–20 only):**
- For each (market, session), the best L by SEARCH real, among those with real > 0 and coin-flip median > 0.
- Then the 5 (market, session) pairs with the highest SEARCH real.

**Judged on 2021-01..2026-10 against #829's P5** ($14,951/yr; holdout $14,875/yr). PASS (#832) needs all of:
1. net/yr ≥ $16,951 (P5 + $2,000);
2. HOLDOUT net/yr > $14,875;
3. cash on hand ≤ $10,000;
4. each selected configuration has a positive VALIDATE coin-flip median;
5. replay gate (60 days, ≥ 98% identical) for every selected configuration not already gated.

If #832 fails, #829's P5 stays the plan.

```
uv run python -m scripts.stream_pool_832_20261201 | tee docs/jx_runs/stream_pool_832_20261201.txt
```

## Result (2026-12-01; re-run identical; `docs/jx_runs/stream_pool_832_20261201.txt`): FAIL; #829's P5 stays the plan
- **Selected on SEARCH:** RTY NY 30m, ES NY 15m, YM NY 15m, ES LONDON 30m, YM ASIA 30m.
- **Three of them are New York streams in correlated markets.** They trade at the same time, so the anti-hedge filter skipped
  309, 121 and 121 of their trades.
- **2021–26:** $9,257/yr against P5's $14,951; HOLDOUT $9,799 against $14,875. YM ASIA's VALIDATE coin flip is negative.
- **Lesson:** under a 5-account cap with the hedge ban, streams separated in time beat streams with the highest SEARCH score.
  YM and RTY outside the New York session trade too rarely (7–58 a year) to matter.
