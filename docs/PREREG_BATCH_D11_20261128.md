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
