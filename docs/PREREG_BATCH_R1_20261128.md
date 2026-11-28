# Batch R1 (robustness track, #713): #529 under harsher fill and cost assumptions, all three eras — pre-registered 2026-11-28, before running

**Why:**
- #529 is the only ≥ $10K/yr non-prop candidate. It is durable in three eras (D1, D4) with tolerable risk (D6).
- The assumption most likely to fail live is **fill realism**. Backtests fill a resting bid when the daily low trades **0.5%** through
  it, at full size (min($1,500, 1% of volume)). Live queues and thin books may need deeper prints, or fill only partly.

**Eras (each with its registered costs):**
- Binance spot 2018–19 (D4 data);
- Binance perps 2020-01..2023-05 (D1);
- HL 2023-06..2026-10 (WK/WK2 data, `uncharted_385_candles`, HL costs 0.015% + 0.045%).

| Scenario | Change |
|---|---|
| base | as registered (0.5% through, full size, costs × 1) |
| S1 | **1.0% through** |
| S2 | **2.0% through** |
| S3 | **half size** unless the low trades ≥ 1% through (queue-position haircut) |
| S4 | **costs × 3** |
| S5 | S2 + S3 + S4 combined (worst case) |

**Pass ("robust"):**
- In **every era**, scenario S5's mean per fill > 0 and its $/yr ≥ 50% of base.
- Every scenario is reported for every era.

**Script/output:** `scripts/batch_r1_20261128.py` → `docs/jx_runs/batch_r1_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_r1_20261128.txt`, re-run identical): **ROBUST**

| Era | base mean / $/yr | 2% through | costs ×3 | S5 worst case | S5 / base |
|---|---|---|---|---|---|
| Binance spot 2018–19 | +4.52% / $42,396 | +4.00% / $29,428 | +4.12% / $38,905 | **+3.60% / $26,712** | 63% |
| Binance perps 2020-01..2023-05 | +4.87% / $31,483 | +4.07% / $19,147 | +4.73% / $30,580 | **+3.93% / $18,463** | 59% |
| HL 2023-06..2026-10 | +4.56% / $29,908 | +3.96% / $17,135 | +4.44% / $28,977 | **+3.84% / $16,415** | 55% |

**Reading:**
- **Costs barely matter.** At ~4.5% per fill, tripled fees cost about 0.1–0.4 points.
- **Fill depth matters most.** Requiring 2% through drops about 20–30% of fills and about 40% of $/yr, because the dropped fills are
  the shallow ones that still pay. Even then, every era stays above $16K/yr.
- **The queue haircut (S3) is small** (−5% to −7% $/yr). Most fills trade well over 1% through the bid.

**Caveats (honest):**
- S3 is a no-op inside S5 by construction: a fill that needs 2% through is always ≥ 1% deep. So S5 is effectively S2 + S4. This flaw
  in the pre-registration was noticed after running; the verdict is unchanged, since S3 alone costs only 5–7%.
- The HL base here is $29.9K/yr vs $26.7K previously reported. The window and universe differ slightly (this run: all 235 HL markets,
  2023-06..2026-10). The earlier figure stays the reference.
- **Daily bars cannot show whether a low was one print or real size.** The HL forward test (N10) is still the deciding evidence.
