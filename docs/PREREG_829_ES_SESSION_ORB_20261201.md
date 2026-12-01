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
