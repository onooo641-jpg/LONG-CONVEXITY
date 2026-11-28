# Batch D11 (#746–#748, durable track, new): alt weekend drift, volume-collapse short, breadth thrust, 2018–2026 — pre-registered 2026-11-28, before running

**Why (none tested on ≥ 5 years before):**
- **#746 weekend:** NF39 #717 tested the alt weekend on 7 months of HL only (killed at Stage 1). Thin weekend books and retail
  weekend trading could still produce a durable drift over 8 years.
- **#747 volume collapse:** #552 tested this only for *Korean* interest. The general version is a coin whose trading interest has
  collapsed and that has lost its marginal buyer.
- **#748 breadth thrust:** a classic stock-market timing signal, never tested in crypto here. It fires when the market goes from
  broadly oversold to broadly strong within days.

**Data (on disk):**
- spliced prices as D9: Binance spot USDT pairs 2018–2019, Binance USD-M 2020-01..2023-05, HL 2023-06..2026-10.
- **Point-in-time universe:** the top 50 alts by 30-day median volume that day (no BTC, ETH or stablecoins).

**Costs:** 0.20% round trip per leg in the spot era, 0.10% (Binance) and 0.09% (HL) for perps. × 1.5 stress.

| # | Idea | Rule |
|---|---|---|
| 746 | **Alt weekend drift** | Equal-weight top-50 basket minus BTC, Saturday 00:00 → Monday 00:00 UTC (daily closes), $15K. **Direction = the sign of the Stage 1 mean.** Two legs. From 2020 (perps) so that shorts are possible either way. |
| 747 | **Volume-collapse short** | Top-100-by-volume alts listed ≥ 180 days whose 30-day mean volume < 20% of their 30-day mean 90 days earlier: short the coin, long BTC, 14 days, $1,500 (1% of volume cap). No re-entry within 60 days. From 2020. |
| 748 | **Breadth thrust** | Share of top-50 alts closing above their 20-day average: when it rises from < 20% to > 80% within 10 days, buy the basket for 30 days, $15K. Long-only, so from 2018. No overlap. |

**Split:**
- Stage 1 = 2018-02 (or 2020-01)..2021-12, kill only;
- Stage 2 = 2022-01..2026-10, unseen.

**Stage 1 KILL:** mean net ≤ 0 with ≥ 8 trades (#746 needs \|mean\| > cost, else KILL).

**Stage 2 DURABLE PASS:** all of
- trades ≥ 30 (#746, #747) or ≥ 5 (#748);
- mean net ≥ 0.3% (#746), ≥ 1.0% (#747) or ≥ 3% (#748);
- t ≥ 2;
- positive in every calendar year with ≥ 3 trades;
- positive at costs × 1.5;
- positive without the best 3 (#748: best 1);
- ≥ $1,000/yr.

**Multiple testing:** three tests; t ≥ 2.5 for any forward log.

**Script/output:** `scripts/batch_d11_20261128.py` → `docs/jx_runs/batch_d11_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d11_20261128.txt`, re-run identical): **0 of 3**

**Mechanical fix before the verdict:**
- The first run entered at the Saturday candle's close. Binance and HL daily candles are labelled by open time, so that measured
  **Sunday 00:00 → Tuesday 00:00** (Sunday + Monday), not the registered Saturday 00:00 → Monday 00:00.
- The fix enters at Friday's candle close (= Saturday 00:00) and exits at Sunday's (= Monday 00:00). The verdict uses the corrected
  run.

| # | Idea | Stage 1 | Stage 2 2022–26 | Verdict |
|---|---|---|---|---|
| 746 | alt weekend (Sat→Mon), direction from Stage 1 (alts beat BTC by +0.64%) | +0.44% net (t 1.04, 97) | **−0.30%** (t −1.54); every year ≤ +0.07% | FAIL |
| 747 | volume-collapse short vs BTC, 14 d | −7.27% (t −1.65, 27) | +0.58% (t 0.80, 427) | KILL |
| 748 | breadth thrust → basket long 30 d | **+20.1% (t 2.09, 11)** | +1.02% (t 0.17, 25); 2022 −13.5%, 2025 −11.7%, 2026 −12.0% | FAIL |

**Observation, chosen after seeing the data (not a result):**
- The misaligned first run (Sunday + Monday, short alts vs BTC) showed Stage 2 +0.41% net (t 1.93), positive in every year
  2022–26, $3.2K/yr.
- It was not the registered window, and both stages have now been seen. It is recorded only as a possible future forward-only idea
  ("alts lag BTC on Sunday–Monday"), flagged as data-selected. Raw output of that run: kept in the commit message, not in the
  ledger.

**Reading:**
- The weekend premium flipped sign after 2021.
- The breadth thrust is a 2018–21 bull-market artifact, like Fear & Greed (D9).
- Volume-collapse shorts get squeezed in bull years (2020–21), the same lesson as #555/R4.
