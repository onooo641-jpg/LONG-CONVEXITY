# Batch NF45 (#760–#762): Bittensor subnet mining economics for a newcomer — measured from the chain — pre-registered 2026-11-29, before fetching

**Why (structural; someone else pays):**
- Bittensor pays about 41% of each subnet's emissions to **miners**. That is a protocol subsidy, like the DePIN hosts in NF41.
- It is permissionless (register a hotkey by burning TAO), with no KYC. It is software and hardware operation, not creative work.
- Never measured in this repo: NF20/NF21 measured staking and pool trading, not mining.
- The question is whether a newcomer at the **25th percentile** of a subnet's miners would cover registration cost plus a server.

**Data (job `ubatchnf45`, bittensor SDK on finney; current state only):**
- For every subnet:
  - metagraph per UID: hotkey, validator permit, stake, incentive, **emission per tempo**, block at registration;
  - tempo;
  - **registration burn** (`recycle`);
  - alpha price in TAO (`subnet(netuid).price`).
- **TAO/USD** from Hyperliquid's TAO perp mid price.
- Output: `batchnf45_miners.parquet` and `batchnf45_subnets.parquet`.

**Definitions:**
- **Miner:** a UID without a validator permit.
- **Daily earnings** (USD) = emission per tempo × (7,200 / tempo) × alpha price × TAO/USD. Alpha is assumed sold at the pool price;
  slippage is ignored and flagged.
- **Tenure** = (current block − registration block) / 7,200 days.
- **Burn per month** = burn × 30 / max(median miner tenure in days, 30).

| # | Server cost assumption | Subnets counted |
|---|---|---|
| 760 | $150/month (CPU/VPS-class) | all subnets |
| 761 | $600/month (single consumer GPU, power + hosting) | all subnets |
| 762 | concentration check | Gini of miner emissions per subnet; share of miners earning > $0 |

**Newcomer net per month** = p25 miner daily earnings × 30 − server − burn per month.

**Stage 1 (snapshot, kill only):**
- **KILL** #760/#761 if fewer than **3 subnets** have a newcomer net ≥ **$100/month** (with ≥ 20 miners).
- No pass from a snapshot. A survivor needs a 4-week forward log of the same metrics (emissions shift weekly), plus a desk check of
  each surviving subnet's task: whether a newcomer can produce work at the 25th percentile without proprietary models. Any spending
  needs Jx.
- **Known optimism:** p25 of *current* miners is survivor-biased (deregistered miners are gone). The tenure figure shows how fast
  they churn.

**Script/output:** `scripts/batch_nf45_20261129.py` → `docs/jx_runs/batch_nf45_20261129.txt`, re-run identical.
