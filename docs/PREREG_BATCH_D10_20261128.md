# Batch D10 (#738–#740, durable track, new): three untested cross-sectional anomalies in alt perps, 2020–2026 — pre-registered 2026-11-28, before running

**Why:**
- Equity-market anomalies with a retail-behaviour story have never been tested in this repo (no CANDIDATES rows):
  - the **high-volume return premium**: visibility brings buyers;
  - the **low-volatility anomaly**: lottery-seekers overpay for volatile coins;
  - **52-week-high proximity**: anchoring makes coins near their high under-react.
- Retail-dominated alt perps are where such biases should be strongest.
- Momentum (#351) passed earlier but was small; skewness (#353) and MAX (#414) failed. These three are different signals.

**Data (on disk):**
- Binance USD-M daily 2020-01..2023-05 and HL daily 2023-06..2026-10. Same splice as D8: by base ticker, the venue of the era.

**Point-in-time universe on each rebalance day:**
- alts (no BTC, ETH or stablecoins) with ≥ 90 days of history (≥ 365 for #740);
- in the top 50 by 30-day median USD volume that day;
- trading on that day.

**Portfolio:**
- **Long 10 / short 10, $750 per name** ($15K gross). Each name is capped at 1% of its 30-day median daily volume.
- Market-neutral by dollars. Each name's return is close-to-close over the hold.
- **Cost:** a full round trip per name per period (0.10% Binance, 0.09% HL), × 1.5 stress.

| # | Signal | Rebalance / hold |
|---|---|---|
| 738 | **High-volume premium:** abnormal volume = mean USD volume of the last 7 days ÷ mean of days t−67..t−8. Among names with \|7-day return\| ≤ 10%, **long the 10 highest, short the 10 lowest** | weekly (Mondays), 7 days |
| 739 | **Low volatility:** 60-day std of daily returns; **long the 10 lowest, short the 10 highest** | monthly (first trading day), to the next |
| 740 | **52-week-high proximity:** close ÷ max close over the prior 365 days; **long the 10 nearest the high, short the 10 farthest** | monthly, to the next |

**Split:**
- Stage 1 = periods starting 2020-01..2021-12 (kill only);
- Stage 2 = 2022-01..2026-10, unseen.

**Stage 1 KILL:** ≥ 12 periods and mean net per period ≤ 0.

**Stage 2 DURABLE PASS:** all of
- mean net per period ≥ **0.25% (weekly) or 1.0% (monthly)** of gross;
- t ≥ 2;
- positive in **every calendar year 2022–2026**;
- positive at costs × 1.5;
- positive without the best 3 periods;
- **≥ $1,000/yr** at $15K gross.

**Multiple testing:** three tests. Only a pass with t ≥ 2.5 goes to a forward log.

**Script/output:** `scripts/batch_d10_20261128.py` → `docs/jx_runs/batch_d10_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d10_20261128.txt`, re-run identical): **0 of 3**

| # | Signal | Stage 1 2020–21 | Stage 2 2022–26 | Years 2022 / 23 / 24 / 25 / 26 | Verdict |
|---|---|---|---|---|---|
| 738 | high-volume premium, weekly | −0.76% (44 wk) | +0.05% (t 0.26) | −0.09 / −0.10 / +0.08 / +0.53 / −0.17% | KILL |
| 739 | low volatility, monthly | −0.28% (19 mo) | +0.29% (t 0.22) | +4.51 / −3.49 / +0.22 / +1.35 / −1.40% | KILL |
| 740 | 52-week-high proximity, monthly | +0.36% (10 mo) | **+1.27% (t 1.08)**, $2.3K/yr | −0.05 / +0.73 / +1.32 / +2.43 / +2.06% | FAIL (t < 2, 2022 < 0) |

**Reading:**
- The equity anomalies do not carry over to alt perps in a tradeable way.
- #740 is the closest: positive in 2023–26 and its gain is rising. But t is only 1.1 over 58 months, and it is essentially a momentum
  variant (#351 family). It is not forward-logged (the rule needs t ≥ 2.5).
