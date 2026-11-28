# Batch NF21 (#627–#630): price signals in thin Bittensor subnet pools — pre-registered 2026-11-28, before any NF20 subnet data is analysed

**Why:**
- Subnet "alpha" tokens trade in about 100+ thin constant-product pools that only on-chain retail and subnet teams use.
- No CEX lists most of them, so cross-sectional anomalies (momentum, reversal, flow-chasing, dilution) may survive. That is far less
  likely on large venues.
- Same data as NF20 (`batchnf20_subnets_1d.parquet`, weekly snapshots, addendum 1). The NF20 return model is unchanged:
  - staker yield accrues;
  - constant-product slippage for $1,500 in and out;
  - TAO hedged on HL with funding (NF20 addendum 2);
  - netuid re-use and deregistration count as −100%.

**Desk checks:** as NF20 (G5: buying TAO from Malaysia not verified; staking is a wallet extrinsic).

**Common:**
- **Universe** at each monthly rebalance: subnets with tao_in ≥ 1,000 TAO and ≥ 4 weekly snapshots of history.
- **Holds** run from the first snapshot on or after the 1st of the month to the first snapshot on or after the next 1st.
- Equal weight, 10 subnets per portfolio.
- **Lookback signals** use snapshots up to and including the rebalance snapshot. No future data.

| # | Idea | Rule |
|---|---|---|
| 627 | **Alpha momentum** | the 10 subnets with the highest 4-week alpha price change (in TAO) |
| 628 | **Alpha reversal** | the 10 with the lowest 4-week alpha price change |
| 629 | **TAO inflow chase** | the 10 with the largest 4-week growth in tao_in (net TAO staked into the pool) |
| 630 | **Low dilution** | the 10 with the lowest alpha supply growth (alpha_in + alpha_out) over 4 weeks |

**Split:**
- Stage 1 = holds starting 2025-04..2025-12 (kill only); the first month is lost to the lookback;
- Stage 2 = holds starting 2026-01..2026-10, unseen.

**Stage 1 KILL:** ≥ 6 holds and mean net ≤ 0.

**Stage 2 PASS:** all of
- ≥ 10 monthly holds;
- mean net ≥ 3% per month;
- t ≥ 2;
- positive without the best 3 months;
- positive with slippage × 1.5;
- NF20's yield-model sanity check passes.

**If NF20's Stage 0 data bar is not met, NF21 is not testable.**

**Multiple testing:** four tests on the same data as NF20's four. Only a pass with Stage 2 t ≥ 2.5 goes to the radar forward log.

**Script/output:** `scripts/batch_nf21_20261128.py` → `docs/jx_runs/batch_nf21_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf21_20261128.txt`, re-run identical): **0 of 4; #627 is a near-miss**

| # | Signal | Stage 1 monthly | Stage 2 monthly | Verdict |
|---|---|---|---|---|
| 627 | 4-week alpha momentum | +21.7% (t 1.82) | **+6.93% (t 1.77, win 70%)**; without the 3 best months +6.38%; slippage × 1.5 +6.82% | FAIL (t < 2 only) |
| 628 | 4-week reversal | +14.5% | −8.94% (t −3.03) | FAIL |
| 629 | TAO-inflow chase | +14.6% | +1.67% | FAIL |
| 630 | low dilution | +15.4% | −1.47% | FAIL |

## Addendum 1 (2026-11-28, after the result): forward-only tests for #627 and #626
- #627 meets every Stage 2 bar except t ≥ 2. It is positive without its 3 best months and robust to slippage × 1.5. #626 (NF20) is
  likewise t 1.77.
- Following the repo's practice for strong near-misses (#541/#542), both are **re-registered as forward-only tests**. The rules are
  NF20's and NF21's exactly, nothing is re-tuned, and the backtest verdict stays FAIL.
- **Data:** radar **N16** (`scripts/radar_nonprop.py: n16_dtao_snapshot`) logs a live snapshot of every subnet daily from
  2026-12-01 (current state, not the archive). The weekly grid is the Saturday snapshot.
- **Judged:**
  - first on 2027-03-31: at least 3 monthly holds, mean > 0 for both;
  - finally on 2027-06-30: ≥ 6 holds, mean ≥ 3%/month, sum positive without the best month.
- **Before any money:**
  - the yield-model sanity check against a published APY;
  - G5 (buying TAO from Malaysia; unverified);
  - the HL TAO hedge's funding cost on live data.
- **Size if it ever passes:** $1,500 × 10 subnets ≈ $15K deployed. At the backtest's +6.9%/month that would be about $1K/month. The
  backtest window is short (10 Stage 2 months), so this is an estimate, not a forecast.

## Addendum 2 (2026-11-28, before running them): #627 diagnostics — none can change the verdict or the forward rule
The question is whether #627's +6.93%/month (Stage 2) is real or an artifact. **The #627 rule is frozen.** These are checks only;
lookback variants are reported, never adopted.

1. **Placebo:** each month, 10 random eligible subnets, 200 draws (seed 1), with the same engine. Report #627's percentile against the
   placebo means. "Real" requires #627 above the placebo's 90th percentile in Stage 2.
2. **Decomposition:** for each hold, price-only return (yield set to 0) vs the yield part.
3. **Month by month and by subnet:** each Stage 2 month's return, and the share of summed return from the top subnet and top 3
   subnets.
4. **Lookback sensitivity:** 2, 3, 6 and 8-week momentum, top 10. The question is whether the sign is stable across lookbacks; a
   one-lookback spike would suggest noise.
5. **Execution:** constant-product impact for $1,500 against each pool's actual tao_in (already in the model), plus the result at
   size × 3 ($4,500/subnet). Also the median slippage per hold.
6. **Yield formula:** the model's SN1/SN64 yields compared with any published APY snapshot reachable via search (third-party).

**Output:** `scripts/batch_nf21_diag_20261128.py` → `docs/jx_runs/batch_nf21_diag_20261128.txt`, re-run identical.

## Diagnostics result (2026-11-28; `scripts/batch_nf21_diag_20261128.py` → `docs/jx_runs/batch_nf21_diag_20261128.txt`, re-run identical)

| Check | Result | Reading |
|---|---|---|
| 1. Placebo (10 random subnets, 200 draws) | draws' Stage 2 mean +0.55%, 90th percentile +4.99%; #627 +6.93% is at the **96th percentile** | **passes:** momentum beats random subnet ownership |
| 2. Decomposition | Stage 2 = model yield +3.74% + price/slippage/funding +3.19%. **With yield set to 0: Stage 2 +3.40% (t 0.95)**, Stage 1 +12.9% | about half the edge is the unverified yield formula; price alone is positive but weak |
| 3. Months and concentration | Stage 2 months +20.1, −2.5, −11.4, −8.8, +24.9, +4.2, +17.9, +14.5, +1.9, +8.5%; **top subnet (SN53) 41% of the summed return, top 3 87%** | **fragile:** a few subnets drive it (like #536) |
| 4. Lookbacks (top 10) | Stage 2: 2-week +7.65%, 3-week +4.60%, **6-week +11.43% (t 4.24)**, 8-week +8.65% (t 2.74); all positive in both stages | **sign stable** across lookbacks; not noise from one parameter. Not adopted (rule frozen) |
| 5. Execution | median entry slippage 0.08% (95th percentile 0.35%); at $4,500/subnet Stage 2 +6.49% | capacity fine at about $15–45K |
| 6. Yield formula | SN1 33%/yr, SN64 24.7%/yr (model); no published APY figure found (search returned only mechanics; SN64 takes about 14% of emissions, altFINS) | **unverified** |

**Overall:** there is evidence of a real momentum effect: it beats the placebo, keeps its sign across all lookbacks, and is cheap to
execute.
- **Two caveats remain:**
  - Half the return rests on an unverified yield model.
  - The profit is concentrated in 3 subnets.
- It stays **forward-only (N16)**. Before money, the yield must be verified against live on-chain staking (stake a small amount, or
  read a validator's actual dividends), and the forward months must not depend on 1–3 subnets.

## Addendum 3 (2026-11-28, before any forward data exists): forward-only momentum variants on Bittensor (radar N16 snapshots)
- **Purpose:** find whether a better Bittensor momentum "slot" exists **without data-mining 2026**.
- All variants are scored only on forward data from 2026-12-01, with the NF20/NF21 engine (yield model, slippage, TAO hedge,
  deregistration = −100%).
- #627 stays the primary forward test.

| Variant | Rule |
|---|---|
| F1 | #627 with a **6-week** lookback (the strongest in the diagnostics; chosen there, so it must earn its place forward) |
| F2 | #627 rebalanced **every 2 weeks** (Saturday snapshots) |
| F3 | **top 5** instead of top 10 (capacity check: $1,500 × 5) |
| F4 | **momentum timing:** hold #627's top 10 only when the equal-weight 4-week return of all eligible subnets is > 0, otherwise stay in TAO root stake (yield only, no alpha price risk) |
| F5 | **long-only market-neutral-by-construction:** #627's top 10 minus an equal-weight basket of all eligible subnets (reported as the pure relative edge; not tradeable alone, since alphas cannot be shorted) |

**Multiple testing:**
- With #627 itself that makes 6 forward lines.
- At the final review (2027-06-30), a variant replaces #627 only if its forward mean beats #627's by ≥ 1%/month **and** its forward t
  ≥ 2.5.
- Otherwise #627 stands.
- F5 is diagnostic only.

## Addendum 4 (2026-11-28, before fetching): yield-model verification against on-chain dividends (NF20's registered sanity gate)
- **Data (job `ubatchnf21y`):** for 12 subnets (SN1, SN64, and #627's 10 most-held Stage 2 subnets), read the following.
  - **Current block** (finney, no archive limit): the top 8 validators per subnet by stake.
  - **At the current block and at 4 historical blocks (2026-03-01, 2026-06-01, 2026-09-01, 2026-11-01; archive):**
    `SubtensorModule.AlphaDividendsPerSubnet(netuid, hotkey)` (dividends in the last tempo),
    `TotalHotkeyAlpha(hotkey, netuid)`, `Tempo(netuid)` and each validator's take.
- **Measured staker yield per day** = Σ dividends over the top validators × (7,200 / tempo) × (1 − take) / Σ stake.
- **Gate:** the model's daily yield from `batchnf20_subnets_1d.parquet` at the nearest snapshot must be within a **factor of 2** of the
  measured yield for most subnet-dates (median ratio in 0.5..2).
  - If not, the model is unreliable, #627's yield half is not trusted, and its price-only result (+3.4%/month, t 0.95) is the honest
    figure.
- **Concentration investigation (same file):** for Stage 2 holds of the top-3 profit subnets, report each subnet's tao_in, age since
  registration and model yield at entry, and their month-by-month returns.
- **Output:** `scripts/batch_nf21_yield_20261128.py` → `docs/jx_runs/batch_nf21_yield_20261128.txt`, re-run identical.

## Addendum 4 result (2026-11-28; `docs/jx_runs/batch_nf21_yield_20261128.txt`, re-run identical)
**A. Yield model vs on-chain dividends: GATE PASSED.**
- 60 subnet-dates (12 subnets × now + 4 dates in 2026).
- The top 8 validators' `AlphaDividendsPerSubnet` × (7,200 / tempo) × (1 − take) / `TotalHotkeyAlpha` was compared with NF20's model
  yield at the nearest weekly snapshot.
- **Median model/measured ratio 0.87; 95% within 0.5..2.** The model slightly **understates** the real staker yield for established
  subnets (SN1 0.78–1.13, SN64 0.86–0.97, SN110 0.79–1.03).
- **Exception:** very young subnets early in life (SN107 on 2026-03-01: 11.4×; SN80: 2.0×; SN118: 1.7×). The model overstates yield
  just after launch.
- **Implication for #627:** its yield component (+3.74%/month in Stage 2) is supported, and probably conservative for established
  subnets.
- The remaining weakness is concentration (part B): SN53 +294% in one hold; the other 89 holds +1.0%/month.
- #627 stays forward-only (N16). Of its pre-money gates, the yield check is now cleared. Still open: G5 (TAO access from Malaysia)
  and live hedge cost.

**B. Concentration:** as recorded earlier (SN53, SN110 and SN80 drive the Stage 2 profit).
