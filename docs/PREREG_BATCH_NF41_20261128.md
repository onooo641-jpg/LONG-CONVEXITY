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
