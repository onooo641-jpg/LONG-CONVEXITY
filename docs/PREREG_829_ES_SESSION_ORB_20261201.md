# PREREG #829 (2026-12-01): ES session opening-range for Lucid's two free slots

**Why.** #828 uses 3 of Lucid's 5 household accounts (NQ ASIA, LONDON, NY). The same #826-shaped design on **ES (MES
micros)** could fill the other two without the friend's strategy.

**Strategy.** `strategies/session_orb.py`, unchanged, on ES 1-minute bars (`D.load_raw("ES_v_0_1m_*.parquet")`).
- Same sessions (ASIA, LONDON, NY), retest entry, stop at the opposite edge, target 1.25R, L ∈ {15, 30, 60}.
- **Commission rule scaled to MES** ($5 a point): ≤ ~22 micros at $900 risk means a range ≥ 8 ES points. The maximum is 60
  points. Both are fixed here from #826, not from any result.
- Costs: `scripts/es_test.config_for("ES")`.

**Product.** LucidFlex 50K DLL ON with the 40% rule (as #828).

**Decision-time table.** As #828. The choice of L per session is made on SEARCH 2016–20 (real > 0 and coin-flip median > 0,
highest real). If more than 2 sessions qualify, the 2 with the highest SEARCH real are kept (Lucid's cap).

**Portfolio and verdict.** P5 = #828's 3 NQ accounts + the kept ES accounts, with the anti-hedge filter across all 5. NQ and
ES move together, so opposite positions at the same time count as a hedge; the earlier entry wins.

**PASS (#829)**, 2021-01..2026-10, all of:
1. ≥ 1 ES account kept;
2. P5 net/yr − #828's 3-account net/yr ≥ +$2,000;
3. that increase > 0 on HOLDOUT 2024–26 too;
4. P5 cash on hand ≤ $10,000;
5. each kept configuration has a positive VALIDATE coin-flip median;
6. replay gate: 60 days per kept configuration, ≥ 98% identical (`scripts/replay_828_20261201.py` with ES bars).

```
uv run python -m scripts.es_session_orb_829_20261201 | tee docs/jx_runs/es_session_orb_829_20261201.txt
```

## Result (2026-12-01): PASS
**Run:** `docs/jx_runs/es_session_orb_829_20261201.txt` (re-run identical).
- **Kept on SEARCH:** ES NY 15m (SEARCH real $16.6K, coin flip $5.8K) and ES LONDON 30m.
- **P5** (3 NQ + 2 ES Lucid accounts), 2021–26: **$14,951/yr, $2,885 cash on hand.** #828's 3 accounts made $10,502/yr, so
  the increase is +$4,449.
- **HOLDOUT:** $14,875/yr (increase +$8,051). All five checks passed.
- **Replay gate** (`docs/jx_runs/replay_829_20261201.txt`): ES NY 15m and ES LONDON 30m, 60 of 60 days identical each.

**Robustness** (`docs/jx_runs/p5_robust_829_20261201.txt`; reported):
- **Entries late:** 1 minute late $9,331/yr; 3 minutes late $9,274/yr.
- **By year:** 2016 −$186, 2017 $2,666, 2018 $10,851, 2019 $5,153, 2020 $10,974, 2021 $25,240, 2022 $21,038, 2023 $2,850,
  2024 $6,556, 2025 $20,122, 2026 $16,174. Full 2016–26: $11,218/yr.
- **Start-month risk:** worst dip −$3,046; 12-month net median $9,312; 11% of starts lose in year one.
- **Coin-flip portfolio:** median $13,006/yr, 10th percentile $8,825/yr, 100% positive. Mostly the firm's structure.
- **Information only:** with 1 Topstep account on the friend's strategy added, $17,653/yr (holdout $18,775), $2,620 cash.

**Realistic expectation:** about $9–15K/yr from 5 LucidFlex accounts of Jx's own strategies, with about $3K of cash.

## Addendum B (2026-12-01, before running): sensitivity to Lucid rule changes (descriptive)
- P5 (the 5 streams, anti-hedged) re-priced under:
  - evaluation price $80.50 (base), $120 and $160 (resets at the same price);
  - evaluation consistency 40% (base) and 30%;
  - payout cap $2,000 (base) and $1,500.
- One change at a time, plus the worst combination ($160, 30%, $1,500).
- Reported per case: 2021–26 $/yr and cash on hand. No pass/fail. It shows how much of a rule tightening #829 can absorb.

### Addendum B result (re-run identical; `docs/jx_runs/p5_rules_829_20261201.txt`)
| Lucid rule | P5 $/yr, 2021–26 | Cash on hand |
|---|---|---|
| base ($80.50, 40%, cap $2,000) | $14,951 | $2,885 |
| price $120 | $12,106 | $4,320 |
| price $160 | $9,248 | $8,393 |
| consistency 30% | $10,997 | $4,369 |
| payout cap $1,500 | $12,894 | $2,564 |
| **all three at once** | **$4,166** | **$13,242** |

**Reading:**
- #829 survives any single tightening at $9–13K a year. All three together would cut it to about $4K and need $13K of cash.
- **Rule:** if the radar's rule-page watch flags a LucidFlex change, re-run this script with the new values before buying
  another evaluation.

## Addendum C (2026-12-01, before running): fill realism
- Every #828/#829 figure used the engine's default "touch" fill: a limit fills when price reaches it. Live, a touch often does
  not fill.
- **Re-run of P5 with `entry_fill_mode="through"`** (price must trade one tick beyond the limit). Same streams, sessions,
  anti-hedge and LucidFlex 40% model.
- Reported: 2021–26 and HOLDOUT $/yr and cash on hand, beside the registered touch figures. Descriptive.
- **Prior expectation:** this is the realistic case for a retest limit, so it is the number to plan with if it is lower.

### Addendum C result (`docs/jx_runs/p5_through_829_20261201.txt`)
| Fill rule | 2021–26 $/yr | Holdout $/yr | Cash on hand | Filled trades 2016–26 |
|---|---|---|---|---|
| touch (registered) | $14,951 | $14,875 | $2,885 | 6,568 |
| **through (realistic)** | **$13,001** | **$12,326** | **$3,605** | 6,505 |

**Planning figure:** about $12–13K/yr from 5 Lucid accounts on about $3.6K of cash. With entries 1–3 minutes late as well,
expect less (about $9K, addendum R1).

## Corrections after the result (2026-12-01/02; the verdict stands)
| Correction | 2021–26 $/yr touch / through | Holdout touch / through | Source |
|---|---|---|---|
| As registered | $14,951 / $13,001 | $14,875 / $12,326 | es_session_orb_829, p5_through_829 |
| + Lucid funded scaling plan (#842) | $14,943 / $13,005 | unchanged | lucid_scaling_842 |
| + Lucid move-to-live event (#843) | $13,259 / $12,237 | $13,096 / $11,141 | lucid_live_843 |
| + Lucid's real micro commission (#850) | **$13,926 / $12,920** | **$13,730 / $11,812** | lucid_comm_850 |

- Still passes bars 2–4: cash $3.4–3.8K; +$2–3K over #828's three accounts under #843.
- Entries 1 minute late: $9.3K/yr (#843 addendum B).
- **Open compliance question:** the NY streams are opposite the friend's trades 31–38% of the time (#845/#846; support Q17).
