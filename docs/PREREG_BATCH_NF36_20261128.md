# Batch NF36 (#699–#702): crowded-side funding, traded directionally (squeeze fuel) — pre-registered 2026-11-28, before running

**Idea (new mechanism):**
- When a perp's funding stays deeply negative for a whole day, shorts are crowded and pay longs.
- A long position **collects that funding** and is positioned for the **forced covering** of the crowded shorts. That is two payers.
- The mirror case: extreme positive funding, so crowded longs; go short.
- **Untested here as a directional trade:** #323 and NF26 hedged the price away (funding only); #431/#432 covered BTC/ETH only.

**Desk checks:**
- **G5:** Aster and HL are DEXes, usable without KYC.
- **G6:** crowded-funding fades are known on CEXes, but the thin DEX alt books are less arbitraged.
- **Capacity floor:** ≥ $1K/yr. At $1,500/trade and ≈ 100 trades/yr, a +1% mean gives ≈ $1.5K.

**Data on disk:**
- Aster funding (`batchnf27_funding.parquet`, 636 perps, 2025-01..2026-11) and Aster daily candles (`wickscale_aster_1d`).
- HL hourly funding (`fivehigh_hl_premium.parquet`, 2026-07-28..2026-11-25) with HL daily candles (`uncharted_385_candles`).

**Signal:**
- **Daily funding** F(d) = sum of the day's settlements (UTC), with Aster rates as fractions per settlement; HL = sum of 24 hourly
  rates.
- Entry at day d's close; hold 3 days to the close of d+3.
- **Return** = direction × price change + funding received over d+1..d+3 (= −direction × ΣF) − costs.
- **Costs:** 2 × (0.035% taker + 0.05% slippage) = 0.17% (Aster); 0.09% + 0.10% slippage (HL). ×1.5 stress.
- **Size** = min($1,500, 1% of the day's USD volume); eligible only with day volume ≥ $200,000. One open trade per coin.

| # | Rule |
|---|---|
| 699 | **Aster long:** F(d) ≤ −0.30% (shorts paying ≈ 110%/yr annualised) |
| 700 | **Aster long, extreme:** F(d) ≤ −0.75% |
| 701 | **Aster short (crowded longs):** F(d) ≥ +0.30%. Must also beat a **placebo short** of random eligible Aster perps on the same days (the alt-short baseline rule) |
| 702 | **HL long:** F(d) ≤ −0.30% (2026-07-28..2026-11-22 only) |

**Split:**
- Aster: Stage 1 = 2025-01..2025-12 (kill only); Stage 2 = 2026-01-01..2026-11-22.
- HL (#702): one window, judged on Stage 2 rules.

**Stage 1 KILL:** ≥ 30 trades and mean ≤ 0.

**Stage 2 PASS:** all of
- ≥ 30 trades;
- mean ≥ 0.5%/trade;
- t ≥ 2;
- positive without the 3 best;
- stress mean > 0;
- ≥ $1,000/yr;
- for #701, above the placebo short's mean by ≥ 0.5%.

**Multiple testing:** four tests. Only a pass with t ≥ 2.5 goes to the forward log.

**Script/output:** `scripts/batch_nf36_20261128.py` → `docs/jx_runs/batch_nf36_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf36_20261128.txt`, re-run identical): **0 of 4**
- **Engine fix before the recorded run:** the first run's placebo loop was too slow (~45M cell lookups), so it was stopped and the
  same rule vectorised. No result had been printed.

| # | Rule | Stage 1 | Stage 2 | Funding received (Stage 2) | Verdict |
|---|---|---|---|---|---|
| 699 | Aster long, F ≤ −0.30% | +1.31% (n 251) | −0.60% (n 1,018) | +3.50% | FAIL |
| 700 | Aster long, F ≤ −0.75% | +0.36% | −0.27% (n 721) | +4.57% | FAIL |
| 701 | Aster short, F ≥ +0.30% | −0.53% | −0.54% (placebo +0.25%) | +0.70% | KILL (Stage 1) |
| 702 | HL long, F ≤ −0.30% (2026-H2) | — | −0.30% (n 112) | +2.28% | FAIL |

**Reading:**
- The crowded side does pay large funding (+3.5–5% over 3 days), but those coins keep falling by more. The crowd is usually right.
- No squeeze on average. Funding extremes are not a directional edge either.
