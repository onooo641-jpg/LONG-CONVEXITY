# Batch NF41 (#734–#737): GPU-rental and DePIN node yield — measured, not assumed — pre-registered 2026-11-28, before fetching

**Why:**
- The 2026-11-24 coverage audit dismissed "oracle / validator / DePIN node operation" from a research report **without measuring
  it**.
- In compute-rental marketplaces, buyers (AI developers) pay hosts per GPU-hour. On DePIN networks, token emissions subsidise hosts:
  **someone else pays**.
- The question is whether a small host (about $15K of hardware, Malaysian electricity) nets ≥ $1K/yr and a payback within 2 years.
- **Not trading.** It is a hardware business, so the bar is economics, not a backtest.

**Data (job `ubatchnf41`; endpoints unverified, first replies saved to `batchnf41_probe.json`):**

| # | Market | Public data |
|---|---|---|
| 734 | **Vast.ai** GPU hosting | `console.vast.ai/api/v0/bundles/`: listed offers (GPU model, count, $/h); rented vs rentable counts where the API exposes them |
| 735 | **Akash** GPU providers | `console-api.akash.network/v1/gpu-prices` ($/h by model) and `/v1/gpu` (allocated vs available units by model) |
| 736 | **io.net** workers | io.net explorer public endpoints (price and utilisation by model), if reachable |
| 737 | **Akash** CPU/storage providers (non-GPU) | Akash network capacity and lease stats (`/v1/dashboard-data`, `/v1/network-capacity`) |

**Economics per GPU model (fixed now):**
- Annual net = $/h × utilisation × 8,760 × (1 − platform take) − power.
- **Power:** board power × utilisation × 8,760 × **$0.12/kWh** (Malaysian commercial tariff band, third-party; × 1.5 stress).
- **Platform take:**
  - Vast.ai 25% (if the listed price is the host's, 0%);
  - Akash 4%;
  - io.net as published.
- **Utilisation:** allocated ÷ total from the API. If missing, the rented share of listed units. If neither exists, 50%, flagged
  "assumed".
- **Hardware cost** (third-party street prices, fixed here): RTX 3090 $800, RTX 4090 $2,000, RTX 5090 $3,000, A100 80GB $9,000,
  H100 $25,000, L40S $8,000. Other models are not scored.
- **ROI** = annual net ÷ hardware cost.

**Stage 1 (snapshot pilot, kill only), per mechanism:**
- **KILL** if no GPU model with ≥ 30 listed units reaches **ROI ≥ 50%/yr** (payback ≤ 2 years) at stressed power.
- **KILL** if $15K of the best model's hardware nets < $1,000/yr.
- **No PASS from a snapshot.** Prices fall over time, so a survivor goes to a weekly forward log (radar) of price and utilisation for
  8 weeks. The decay rate is measured before any spending.
- **Desk items reported, not scored:**
  - Malaysia access and KYC per platform;
  - internet and uptime requirements;
  - hosting a GPU at home vs colocation.

**Script/output:** `scripts/batch_nf41_20261128.py` → `docs/jx_runs/batch_nf41_20261128.txt`, re-run identical.

## Result (2026-11-28 snapshot; `docs/jx_runs/batch_nf41_20261128.txt`, re-run identical)
**Mechanical fix before recording:** #737's first computation subtracted only the six scored GPU models from Akash's network
spend. Revenue from the other GPUs (B300, RTX PRO 6000, V100 and others) was therefore counted as CPU revenue (an apparent
125% ROI). The fix subtracts all GPU models; the rule's intent was "non-GPU" revenue.

| # | Mechanism | Best eligible model | ROI/yr (stressed power) | $15K → $/yr | Verdict |
|---|---|---|---|---|---|
| 734 | Vast.ai hosting | RTX 5090, $0.495/h, utilisation **assumed** 50% | +39% | $5,861 | KILL (< 50%) |
| 735 | **Akash GPU** | **A100 80GB**, $1.49/h, 71% allocated (120 units, **3 providers**) | **+94%** | **$8,429** (one GPU) | **SURVIVES snapshot** |
| 736 | io.net | — (0.50% of verified GPUs active) | ≈ 0% | ≈ $0 | KILL |
| 737 | Akash CPU | 128-vCPU server, non-GPU spend about $1.4K/day across 13.4K vCPUs (30% active) | +27% | $3,990 | KILL |

**Why #735's 94% is an upper bound:**
- **Hardware:** $9,000 assumes a PCIe A100 80GB card. Akash's A100s are SXM4, which only exists in 8-GPU HGX servers. A PCIe card
  also needs a host server and power and cooling. Realistic ROI is lower, about 60–70% if the host costs about $3K.
- **Utilisation:** 71% belongs to the 3 incumbent providers. A new provider competes for a small market (Akash's total spend is
  about $11K/day), so its utilisation will be lower.
- **Price decay:** GPU rental prices fell sharply in 2024–25. One snapshot cannot show the trend, which is why there is a forward log.
- **Desk items, not scored:**
  - Akash is permissionless: run a Kubernetes provider and get paid in AKT/USDC.
  - Malaysia access is not restricted (unverified).
  - It needs a stable connection, a public IP and 24/7 uptime.
  - Spending money needs Jx's approval.

**Not pre-registered (observation only, carried to the forward log as a diagnostic):** RTX PRO 6000 (96 GB): 89 units, 90%
allocated, $2.21/h. It was not in the fixed hardware list, so it is not scored.

## Addendum 1 (2026-11-28, before any forward data): Stage 2 forward log (radar N21), 8 weeks
- **Data:** radar N21 snapshots Akash `/v1/gpu-prices` and `/v1/gpu` daily, 2026-11-29..2027-01-24.
- **#735 Stage 2 PASS (still not a purchase decision):** all of
  - the A100 80GB **8-week mean** price × utilisation gives ROI ≥ 50%/yr under the registered formula, **and** ≥ 35%/yr with
    hardware at $12,000 (card + host share);
  - the last-2-week mean price ≥ 80% of the first-2-week mean (decay < 20% over 8 weeks);
  - ≥ 3 providers still list the model.
- RTX PRO 6000 is logged as a diagnostic only.
- **Output:** `scripts/batch_nf41s2_20261128.py` → `docs/jx_runs/batch_nf41s2_20261128.txt` after 2027-01-24.

## Addendum 2 (2026-11-29, before fetching): historical decay diagnostic (does not replace the 8-week forward rule)
- **Question:** is GPU rental revenue per GPU on Akash falling fast? That is the main risk to a hardware purchase.
- **Data (job `ubatchnf41h`):** Akash console API history endpoints (`/v1/graph-data/{name}` for daily spend in USD and active GPUs, plus
  any GPU-price history endpoint the API exposes). Raw replies are saved.
- **Measure:** network revenue per active GPU-day by quarter, 2024–2026. Total daily USD spend is an upper bound on GPU revenue.
- **Reading rule:**
  - If revenue per active GPU-day fell by more than 30% over the last 12 months, the forward rule's 20%-decay check is expected to fail,
    and the NF41 note says "decaying".
  - Otherwise "stable".
  - Information only. The verdict stays the 8-week forward rule.

### Addendum 2 result (2026-11-29; `docs/jx_runs/batch_nf41h_20261129.txt`, re-run identical): **STABLE, not decaying; the market is small**
- **Spend per active GPU-day** (an upper bound; total network spend includes CPU leases):
  - 2024 Q1–Q4: $31 / $21 / $25 / $24;
  - 2025 Q1–Q4: $21 / $24 / $25 / $26;
  - 2026 Q1–Q4: $35 / $46 / $57 / $42.
  - Last 90 days **$44.0 vs $24.3 a year earlier (+81%)**: the mix shifted to H100/B300/PRO 6000.
- **GPU utilisation:** 52–67% in 2026 Q2–Q4.
- **Network size:**
  - active GPUs peaked at 553 (2025 Q1) and are about 190 now;
  - total spend about $8K/day ≈ **$3M/yr** for the whole network.
- **Reading:** the price-decay risk that worried the snapshot is not visible in the history.
- **The binding limit is market size:** one or two GPUs fit (an A100 at $1.49/h × 71% ≈ $25/day), but the network cannot absorb much
  capacity.
- The 8-week forward rule stands.
