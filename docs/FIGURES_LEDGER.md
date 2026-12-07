# FIGURES_LEDGER

**Standing rule: a figure that isn't in this ledger isn't a standing figure,
however it appears in prose.** README, GO_LIVE, reports and commit messages
may quote figures. Only figures here, with a command that reproduces them,
can be relied on. Add the row before quoting the number anywhere else.

Status:
- **current** — reproduces from the command on the stated window, and is the
  parameterisation the plan uses.
- **superseded** — reproduces, but another row replaces it (named).
- **unsourced** — quoted in prose, no command in this ledger reproduces it yet.

Windows:
- **W0908** — data to 2026-09-08 05:27 UTC (the last shard before the
  September pull). Most figures in the docs were computed on this.
- **W1028** — all data in the repo as of 2026-11-06 (to 2026-10-28 23:59 UTC).

Command shorthand:
- `CHK0908` = `uv run python scripts/jx_checks.py --end 2026-09-08T05:27Z`
- `CHK1028` = `uv run python scripts/jx_checks.py`
- `ASOF` = `uv run python scripts/asof.py 2026-09-08T05:27Z`
- `ORD0908` / `ORDALL` = `data/processed/jx_orders_20260908T0527.parquet` /
  `jx_orders_all.parquet`, written by the first `jx_checks.py` run on that window

Rulebooks: **RB0914** = Topstep rules as read 2026-09-14
(`jx_checks.py --rules 20260914`). **RB1106** = plus the two payout rules read
2026-11-06 (payout resets the MLL to $0; profit since last payout). RB1106 is
`XFARules()`'s default and the current rulebook.

Recycling figures are $900/trade, one unbroken chain from 2016-01-01. Rows
R1–R13 and A1–A4 are **RB0914** unless they say otherwise. Rows tagged N
(below) are RB1106 and supersede them.

## Current headline — rulebook 20261107, the figures README.md quotes

All $900 a trade, NQ (MNQ), `Policy.LOCK_FIRST`, payout cap $2,000, one
unbroken chain from 2016-01-01, data to 2026-10-28. Commands use the default
rulebook (`20261107`).

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| C1 | chain: evaluations / funded / payouts | 152 / 52 / 44 | `uv run python scripts/jx_checks.py --skip-strategy` (§1, "cap 2,000, LOCK_FIRST") | W1028 | 2026-11-07 | **current** |
| C2 | chain: withdrawn / spent / **net** | $61,440 / $17,081 / **$44,359** | same | W1028 | 2026-11-07 | **current** |
| C3 | evaluation pass rate | 34.4% (52 of 151 that ended) | `uv run python scripts/jx_capital.py` | W1028 | 2026-11-07 | current |
| C4 | deepest cash dip over 118 monthly start dates: median / worst | −$863 / −$3,520 | same | W1028 | 2026-11-07 | current |
| C5 | days to first payout: median / p90 | 144 / 826 | same | W1028 | 2026-11-07 | current |
| C6 | coin-flip baseline (same sizes, random sign, fees kept), median of 200 | $18,046; pass 26.7% | `uv run python scripts/jx_zero_edge.py` | W1028 | 2026-11-07 | current |
| C7 | raw strategy, no recycling, $900 | −$2,553 net (S6) | `uv run python scripts/jx_checks.py` §1 last line | W1028 | 2026-11-06 | current |
| C8 | unseen holdout 2010-07..2015-12, recycling net | −$2,505 (PF 0.784) | `uv run python scripts/holdout_test.py` | 2010–2015 | 2026-11-07 | current |
| C9 | withdrawals by year, LOCK_FIRST cap $2,000 | 2016–18 $0 each; 2019 $4,474; 2020 $9,734; 2021 $1,164; 2022 $3,342; 2023 $11,586; 2024 $6,596; 2025 $10,221; 2026 $14,322 | `uv run python scripts/jx_checks.py --skip-strategy` §2, "policy LOCK_FIRST" | W1028 | 2026-11-07 | current |
| C10 | rule stress, net: baseline / reset $99 / activation per attempt / MLL never locks / 10 winning days / all five | $44,359 / $43,259 / $29,459 / −$17,130 / $46,775 / −$33,329 | same, §3 "policy LOCK_FIRST" | W1028 | 2026-11-07 | current |
| C11 | per evaluation bought: spent / withdrawn (C2 ÷ C1) | $112 / $404 | arithmetic on C1, C2 | W1028 | 2026-11-19 | current |
| C12 | commission $0.74 instead of $1.24, 2016–26 / holdout | net $50,961 / −$2,475 | `uv run python scripts/commission_sensitivity.py` | W1028 | 2026-11-08 | current |

## Strategy alone

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| S1 | full-history net, $500, one/day | −$3,044 (2,161 trades) | `ASOF scripts/simulator_inputs.py` (or `CHK0908` §0) | W0908 | 2026-11-06 | current for W0908 |
| S1b | same | −$3,357 (2,185 trades) | `CHK1028` §0 | W1028 | 2026-11-06 | current |
| S2 | win rate | 53.2% (W1028: 53.1%) | same as S1 / S1b | | 2026-11-06 | current |
| S3 | break-even win rate | 53.3% (both) | same as S1 / S1b | | 2026-11-06 | current |
| S4 | **payoff ratio** (avg win R / avg loss R) | 0.876 (both) | same as S1 / S1b | | 2026-11-06 | current. **README calls this "PF". It isn't.** |
| S5 | **profit factor** | **0.994** (both) | `CHK0908` / `CHK1028` §0 | | 2026-11-06 | current |
| S6 | strategy alone, $900, report slice | −$2,135 (W1028: −$2,553) | `CHK0908` / `CHK1028` §1 last line | | 2026-11-06 | current. GO_LIVE 158 doesn't say it's $900, not $500. |
| S7 | "11 years −$4,394" (GO_LIVE 32) | −$4,394 | none | | | unsourced (per 859ad92: full session, confirming-bar fills excluded) |
| S8 | "PF 0.856 dev / 0.876 full" (README 158–160) | | | | | unsourced as PF. These are the payoff ratios. See S4/S5. |

## Recycling, 11 years

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| R1 | chain, **IMMEDIATE**: withdrawn / spent / net | $61,984 / $17,116 / **$44,868** | `CHK0908` §1 | W0908 | 2026-11-06 | current for W0908 |
| NF39 | HL thin alts Stage 2 mean net (t): #714 lead-lag (delayed); #715 residual reversal; #716 hour-of-day; #717 weekend | +0.05% (2.73), delayed −0.06% (−3.83); +0.16% (0.52); −0.10% (−2.40); −0.14% (−0.15) | `uv run python -m scripts.batch_nf39_20261128` | docs/jx_runs/batch_nf39_20261128.txt (re-run identical) |
| NF29-S1 | HyperEVM pools vs HL, GT-trades pilot: #656 all / #657 WHYPE / #658 non-HYPE reachable value per yr; #659 top-3 closer share; raw window value | $24,565 / $14,268 / $10,297; 20%; ≈ $33 over 0.23–1.0 days per pool | `uv run python -m scripts.batch_nf29gt_20261128` | docs/jx_runs/batch_nf29gt_20261128.txt (re-run identical) |
| R2 | #722 #529 Binance 2020–23 registered vs wick-volume-capped $/yr; one-hour wicks; median wick volume. #723 #536 base → stressed mean, $/yr: Binance; HL | $31,483 vs $31,483; 34%; $20.4M. +2.62% $6,234 → +1.15% $2,247; +2.86% $3,718 → +1.65% $873 | `uv run python -m scripts.batch_r2_20261128` | docs/jx_runs/batch_r2_20261128.txt (re-run identical) |
| D9 | Fear & Greed Stage 1 → Stage 2 mean per trade (n): #728 fear alt long; #729 greed alt short; #730 fear shock; #731 fear BTC long | +6.68% (12) → −4.97% (11); −15.65% (4) → −1.21% (3); +3.63% (13) → −7.67% (8); +10.31% (14) → −1.66% (11) | `uv run python -m scripts.batch_d9_20261128` | docs/jx_runs/batch_d9_20261128.txt (re-run identical) |
| R3 | Binance new listings 2023-06..2026-10: #682 rule fills / mean / t / $/yr; #683 rule fills / mean / t / $/yr | 1,359 / +0.68% / 1.66 / $4,062; 2,054 / +0.46% / 3.38 / $4,154 | `uv run python -m scripts.batch_r3_20261128` | docs/jx_runs/batch_r3_20261128.txt (re-run identical) |
| NF41 | 2026-11-28 snapshot ROI/yr (stressed power): Vast RTX 5090; Akash A100 80GB (price, alloc); io.net utilisation; Akash 128-vCPU server | +39%; +94% ($1.49/h, 71%); 0.50%; +27% | `uv run python -m scripts.batch_nf41_20261128` | docs/jx_runs/batch_nf41_20261128.txt (re-run identical) |
| NF40-S1 | 60 s maker markout (bps): Lighter all / BTC-ETH / other; Pacifica (invalid); HL benchmark | +0.41 / +0.46 / −0.03; ≈ 0.00; +0.54 | `uv run python -m scripts.batch_nf40_20261128` | docs/jx_runs/batch_nf40_20261128.txt (re-run identical) |
| D10 | Stage 1 → Stage 2 mean net per period (t): #738 high-volume weekly; #739 low-vol monthly; #740 52-week-high monthly ($/yr) | −0.76% → +0.05% (0.26); −0.28% → +0.29% (0.22); +0.36% → +1.27% (1.08), $2,287/yr | `uv run python -m scripts.batch_d10_20261128` | docs/jx_runs/batch_d10_20261128.txt (re-run identical) |
| R4 | #555 on Binance perps 2020-06..2023-05: trades / mean (t) / median / $/yr at $3K | 84 / −5.37% (−1.23) / +2.81% / −$4,529 | `uv run python -m scripts.batch_r4_20261128` | docs/jx_runs/batch_r4_20261128.txt (re-run identical) |
| D11 | Stage 1 → Stage 2 mean net (t): #746 weekend (corrected); #747 volume-collapse short; #748 breadth thrust | +0.44% → −0.30% (−1.54); −7.27% → +0.58% (0.80); +20.12% → +1.02% (0.17) | `uv run python -m scripts.batch_d11_20261128` | docs/jx_runs/batch_d11_20261128.txt (re-run identical) |
| NF43 | Hedged public sales, per $1,000 allocated, locked tokens at zero: #752 cost-lock median / worst / median collateral; #750 full hedge median; #751 sell-at-launch median / worst; XPL #752 | +$1,078 / +$180 / $1,976; +$1,611; +$554 / −$67; +$22,862 | `uv run python -m scripts.batch_nf43_20261128` | docs/jx_runs/batch_nf43_20261128.txt (re-run identical) |
| R5 | #636 on Paradex 2024-02..2026-02: fills / mean (t) / $/yr / without best day / 2025-H2 mean | 153 / +5.74% (5.61) / $5,340 / $3,048 / −1.48% | `uv run python -m scripts.batch_r5_20261128` | docs/jx_runs/batch_r5_20261128.txt (re-run identical) |
| D8 | Wikipedia attention, first run (42 tickers) / Wikidata run (39): #718 Stage 1 → Stage 2 mean (t, n), $/yr | −3.60% → +12.52% (3.61, 14), $544 / −5.94% → +8.38% (2.14, 17), $442 | `uv run python -m scripts.batch_d8_20261128` / `... --wikidata` | docs/jx_runs/batch_d8_20261128.txt, batch_d8w_20261128.txt (re-run identical) |
| S2d | HL margin for resting orders: accounts with large resting orders; excess margin ratio median; largest resting/equity example | 95; 0.000 (100% < 1%); $41.8M resting on $11,874 equity | `uv run python -m scripts.s2d_margin_20261128` | docs/jx_runs/s2d_margin_20261128.txt (re-run identical) |
| R6 | #529 Binance 2023-06..2026-10: mean (t) / worst month / max DD / 2025-09..2026-07 mean / $/yr headline / $/yr without > +50% fills; #389 alone max DD | +3.83% (27.2) / −$1,239 / −$1,310 / +1.74% / $67,852 / $29,883; −$18,705 | `uv run python -m scripts.batch_r6_20261128` | docs/jx_runs/batch_r6_20261128.txt (re-run identical) |
| R7 | #529 HL 2023–26 S5 harsh $/yr at pot $15K/$30K/$60K (cap ×1/×2/×4); worst month; HL 2026 wick-hour volume median; $60K-pot P&L kept under 10% wick-volume cap | $16,415 / $31,648 / $61,364; −$1,827 / −$3,656 / −$7,289; $585,854; 95% | `uv run python -m scripts.batch_r7_20261129`; `... batch_r7_diag_20261129` | docs/jx_runs/batch_r7_20261129.txt, batch_r7_diag_20261129.txt (re-run identical) |
| NF45 | Bittensor mining: subnets with newcomer net ≥ $100/month at $150 / $600 server; median share of miners paid; median Gini; SN5 p25 $/day | 2 / 0; 1%; 0.98; $18.52 | `uv run python -m scripts.batch_nf45_20261129` | docs/jx_runs/batch_nf45_20261129.txt (re-run identical) |
| R8 | #529 Binance 2023–26, 3,000 sampled fills: share with ≥ 10× size at/below bid; median volume at/below bid; median minutes through; one-minute wicks; mean (t) | 100%; $4,061,120; 37; 14%; +3.64% (13.26) | `uv run python -m scripts.batch_r8_20261129` | docs/jx_runs/batch_r8_20261129.txt (re-run identical) |
| NF46 | Points-campaign airdrop yield (annualised): Ethena S1 / ether.fi / EigenLayer / Renzo / Puffer / Swell / Solv / Lombard / Babylon / Spark | 611% / 95% / 35% / 35% / 5% / 7% / 11% / 3% / 2% / 0.6% | `uv run python -m scripts.batch_nf46_20261129` | docs/jx_runs/batch_nf46_20261129.txt (re-run identical) |
| NF41-hist | Akash spend per active GPU-day: last 90 days vs a year earlier; 2026 Q4 active GPUs; network spend/day; GPU utilisation 2026 Q4 | $44.0 vs $24.3 (+81%); 193; ~$8,001; 66.5% | `uv run python -m scripts.batch_nf41h_20261129` | docs/jx_runs/batch_nf41h_20261129.txt (re-run identical) |
| R9 | Harsh-fill $/yr (share of base): #636 Paradex; #683 new listings; #529 dYdX; #529 Aster; combined book S5 $/yr, worst month; HL–dYdX monthly corr. | $3,429 (74%); −$3,686; $27,698 (83%); $13,732 (41%); $55,813, −$4,844; −0.04 | `uv run python -m scripts.batch_r9_20261129` | docs/jx_runs/batch_r9_20261129.txt (re-run identical) |
| R11 | Prop by era (2016–19 / 2020–22 / 2023–26 net) and zero-edge net: Topstep Consistency; LucidDaily $85.40 | −$3 / $4,488 / $35,416, zero-edge $13,763; $2,562 / $2,499 / $25,322, zero-edge $3,351 | `uv run python -m scripts.r11_prop_decay_20261129` | docs/jx_runs/r11_prop_decay_20261129.txt (re-run identical) |
| R10 | #529 dYdX minute check: real-fill share; median volume at/below bid; median minutes through; real-fill mean (t); scaled harsh $/yr | 83%; $2,769; 177; +8.03% (3.21); $19,626 | `uv run python -m scripts.batch_r10_20261129` | docs/jx_runs/batch_r10_20261129.txt (re-run identical) |
| R12 | #529 venue order limits: HL orders/day median/max, HL S5 capped; dYdX orders/day median/max, dYdX S5 uncapped vs cap 100 (share), real-fill scaled | 303/377, $15,499; 358/487, $27,672 vs $14,504 (52%), $10,298 | `uv run python -m scripts.batch_r12_20261129` | docs/jx_runs/batch_r12_20261129.txt (re-run identical) |
| FWD-2026-11 | Prop forward log (LTF Sweep, $500/trade): November trades, P&L, R, win; log total P&L and z | 14, +$3,411, +7.99R, 79%; +$3,832 (44 trades), z +0.69 | `uv run python scripts/ingest.py && uv run python scripts/forward_log.py --restate-risk 900` | docs/jx_runs/forward_log_20261129.txt (dry-run re-run: no new trades, same total) |
| B850 | Topstep 50K start budget coverage (118 monthly starts 2016–25, real-time model): share of starts within $850 / $2,800 / $3,900; 2023–25 starts within $850, median and worst deepest loss | 46% / 90% / 100%; 79%, −$438, −$1,088; payout before $850 spent 52%; days until −$850 median 189, quartile 132, fastest 81 | `uv run python -m scripts.budget850_20261129` | docs/jx_runs/budget850_20261129.txt (re-run identical) |
| CALLUP | Topstep 50K Consistency, XFA ends after N payouts (Live income $0): net / coin-flip median for N = none, 5, 3, 2, 1 | $39,949/$7,699; $32,065/$7,464; $27,358/$5,989; $23,176/$2,187; $7,808/−$4,366 | `uv run python -m scripts.topstep_callup_20261129` | docs/jx_runs/topstep_callup_20261129.txt (re-run identical) |
| CALLUP2 | Topstep call-up, trader-level: 3 payouts net/coin flip; cash payouts $40K / $20K / $10K net/coin flip | $19,303/$1,896; $39,851/$7,699; $24,822/$6,692; $27,016/$5,238 | `uv run python -m scripts.topstep_callup_20261129` | docs/jx_runs/topstep_callup_20261129.txt (re-run identical) |
| S529 | #529 start risk, $15K pot, harsh: HL deepest loss median/1-in-10/worst, 12-mo median; Binance 2020–26 same, 12-mo losing share | −$77/−$1,707/−$2,124, +$13,667; −$710/−$3,150/−$7,423, +$17,388, 4% | `uv run python -m scripts.start_risk_529_20261129` | docs/jx_runs/start_risk_529_20261129.txt (re-run identical) |
| R13 | #529 HL harsh frictions: engine; +funding; all (a+b+c1); with c2; pots $5K/$10K/$15K per year | $15,118; $16,030; $17,801; $15,818; $5,222/$10,243/$15,118 | `uv run python -m scripts.batch_r13_20261129` | docs/jx_runs/batch_r13_20261129.txt (re-run identical) |
| D12 | #397 durable: spot 2018–19 events/mean/t/positive; perps 2020–26 events/mean/t; 2022 mean | 29/−0.36%/−0.23/52%; 72/+3.73%/2.69; −4.28% | `uv run python -m scripts.batch_d12_20261129` | docs/jx_runs/batch_d12_20261129.txt (re-run identical) |
| D13 | #555 durable: 2020-05..2023-05 trades/mean/median/t; 2021 mean; pipeline check 2023–26 trades/mean/t | 84/−5.36%/+2.82%/−1.22; −7.20%; 230/+7.31%/5.23 | `uv run python -m scripts.batch_d13_20261129` | docs/jx_runs/batch_d13_20261129.txt (re-run identical) |
| NF47 | #529 on DEX-only tokens, 2026 harsh: fills/mean/t; pools with ≥ 60 bars | 732/−1.83%/−2.32; 157 | `uv run python -m scripts.batch_nf47_20261129` | docs/jx_runs/batch_nf47_20261129.txt (re-run identical) |
| NF48 | #529 on Bursa: Stage 1 harsh fills/mean/t; Stage 2 harsh fills/mean/t/$yr; 2025 mean | 3,433/+2.04%/8.17; 1,593/+3.33%/7.58/$5,694; −2.52% | `uv run python -m scripts.batch_nf48_20261129` | docs/jx_runs/batch_nf48_20261129.txt (re-run identical) |
| R14 | #529 HL Nov 2026 (1–24) harsh fills/mean/P&L/percentile; history median/10th/worst month | 101/+0.81%/−$750/12%; +$682/−$807/−$1,827 | `uv run python -m scripts.batch_r14_20261129` | docs/jx_runs/batch_r14_20261129.txt (re-run identical) |
| R15 | #529 harsh on Extended/Backpack/Pacifica: harsh $/yr; HL-confirmed harsh mean | $7,686/−$704/−$451; −0.61%/−0.67%/−0.63% | `uv run python -m scripts.batch_r15_20261130` | docs/jx_runs/batch_r15_20261130.txt (re-run identical) |
| CASH | Combined Topstep + LucidFlex + #529 $5K (2020–25 starts): deepest loss median/1-in-10/worst; 12-month median/losing share; naive 1-in-10 | −$588/−$2,010/−$3,355; $16,313/6%; −$3,164 | `uv run python -m scripts.cashplan_20261130` | docs/jx_runs/cashplan_20261130.txt (re-run identical) |
| NF50 | #529 Stage 2 harsh: Bitfinex mean/t/$yr; WOO mean/t/$yr; Kraken mean/$yr; HL-confirmed means Bitfinex/WOO/Kraken | +7.05%/10.72/$5,873; +4.90%/17.94/$63,026; +3.15%/$6,956; +3.74%/+2.81%/+1.62% | `uv run python -m scripts.batch_nf50_20261130` | docs/jx_runs/batch_nf50_20261130.txt (re-run identical) |
| R16 | Minute reality: WOO real share / venue-only real / scaled $/yr; Bitfinex same | 64% / 12% / $1,811; 65% / 31% / $1,822 | `uv run python -m scripts.batch_r16_20261130` | docs/jx_runs/batch_r16_20261130.txt (re-run identical) |
| NF56 | Post-cascade short straddle: events/mean/t/worst; baseline mean | 12/+0.93%/0.53/−12.43%; +0.24% | `uv run python -m scripts.batch_nf56_20261130` | docs/jx_runs/batch_nf56_20261130.txt (re-run identical) |
| PAYC | Topstep international payout costs 2016–26: payouts, wire fees, FX 1.5% (assumed), net after costs | 41; $1,230; $892; $37,827 (95%) | `uv run python -m scripts.payout_costs_20261130` | docs/jx_runs/payout_costs_20261130.txt (re-run identical) |
| NF51-53 | Polymarket Stage 1 harsh means: #784/#785/#786; #787/#788/#789; #790/#791 | −1.15%/−0.77%/−0.15%; −0.66%/−0.14%/−0.76%; −10.96%/−10.27% | `uv run python -m scripts.batch_nf51_20261130`; `... batch_nf52_55_20261130` | docs/jx_runs/batch_nf51_20261130.txt, batch_nf52_55_20261130_stage1.txt (re-run identical) |
| R1b | same | $65,467 / $17,277 / **$48,190** | `CHK1028` §1 | W1028 | 2026-11-06 | **current** |
| R2 | chain, LOCK_FIRST (GO_LIVE 158, recycling_report headline) | $59,728 / $17,314 / $42,414 | `CHK0908` §1; `ASOF scripts/recycling_report.py --orders ORD0908 --out /tmp/r.html` | W0908 | 2026-11-06 | superseded by R1 |
| R3 | **drift resolution** | GO_LIVE 158 = LOCK_FIRST, 189 = IMMEDIATE. Gap $2,454 net / $2,256 withdrawn. The quoted "$19,570" compares withdrawn with net. payout_cap is not the cause. | `CHK0908` §1 | W0908 | 2026-11-06 | current |
| R4 | longest stretch with no payout, IMMEDIATE | 479 days | `CHK0908` / `CHK1028` §1 | both | 2026-11-06 | current |
| R5 | longest no-payout, LOCK_FIRST (GO_LIVE 166) | 1,184 days | same | both | 2026-11-06 | superseded by R4 |
| R6 | longest bust streak, IMMEDIATE / LOCK_FIRST | 17 / 39 | same | both | 2026-11-06 | 17 current; 39 (GO_LIVE 165) superseded |
| R7 | withdrawals by calendar year, IMMEDIATE | table in NOTES_JX §2 | `CHK0908` §2 | W0908 | 2026-11-06 | current |
| R8 | share of withdrawals in 2024–2026 | 44.5% (W1028: 47.5%) | `CHK0908` / `CHK1028` §2 | | 2026-11-06 | current |
| R9 | net 2016–2023 while strategy lost $45,617 | +$22,336 | same | both | 2026-11-06 | current |
| R10 | net in the 5 years the strategy lost | −$1,351 | same | both | 2026-11-06 | current |
| R11 | stress test, one change at a time | NOTES_JX §3 | `CHK0908` / `CHK1028` §3 | both | 2026-11-06 | current |
| R12 | all five changes together | −$12,352 (W1028: −$11,910) | same | | 2026-11-06 | current |
| R13 | "7/11 profitable years, first three lose" (GO_LIVE 167) | 7/11 | `ASOF scripts/recycling_report.py ...` "by calendar year" | W0908 | 2026-11-06 | superseded: LOCK_FIRST. IMMEDIATE version not computed. |

## Recycling under current rules (RB1106) — supersedes R1–R13 where they overlap

`CHKN` = `uv run python scripts/jx_checks.py --skip-strategy`;
`CHKN0908` = the same with `--end 2026-09-08T05:27Z`.

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| N1 | **current policy** | **LOCK_FIRST** (beats IMMEDIATE at $500/$900/$1,000) | `CHKN` §1, plus the per-size comparison in NOTES_JX | W1028 | 2026-11-06 | **current**. Supersedes R3's "IMMEDIATE is current". |
| N2 | chain, LOCK_FIRST: withdrawn / spent / net | $62,065 / $17,475 / **$44,590** | `CHKN` §1 | W1028 | 2026-11-06 | **current** |
| N2b | same | $58,450 / $17,314 / $41,136 | `CHKN0908` §1 | W0908 | 2026-11-06 | current for W0908 |
| N3 | chain, IMMEDIATE | $61,264 / $18,310 / $42,954 | `CHKN` §1 | W1028 | 2026-11-06 | current (not the policy) |
| N4 | longest no-payout / bust streak, LOCK_FIRST | 1,184 days / 39 | `CHKN` §1 | both | 2026-11-06 | current. R5/R6's 1,184 and 39 are current again. |
| N5 | 2024–2026 share of withdrawals | 50.0% | `CHKN` §2 | W1028 | 2026-11-06 | current |
| N6 | 2016–2023 net / 5 losing years net | +$18,602 / −$2,473 | `CHKN` §2 | W1028 | 2026-11-06 | current |
| N7 | stress, LOCK_FIRST: no lock / all five | −$17,079 / −$33,825 (no payouts at all) | `CHKN` §3 | W1028 | 2026-11-06 | current. Policy artefact, see NOTES_JX. |
| N8 | stress, IMMEDIATE: no lock / all five / worst pair | $21,166 / −$11,875 / $4,925 | `CHKN` §3 | W1028 | 2026-11-06 | current |
| N9 | 5-account table, $900, n=1/3/5/8/10 net | $44,590 / $137,539 / **$230,488** / $183,718 / $152,538 | `uv run python scripts/account_lifetime.py --orders ORDALL` | W1028 | 2026-11-06 | **current**. Supersedes A1/A1b. |
| N10 | funded mortality, $900 | 100% of 53 XFA; median life 11 trades / 20 days | same | W1028 | 2026-11-06 | current. Supersedes A2/A3. |
| N11 | staggered 5 chains, bust days shared | 151/161 (93.8%) | same | W1028 | 2026-11-06 | current. Supersedes A4. |

## Accounts (scripts/account_lifetime.py, IMMEDIATE, RB0914) — superseded by N9–N11

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| A1 | 5-account table, $900: n=1/3/5/8/10 net | $44,868 / $138,345 / **$231,823** / $186,088 / $155,598 | `ASOF scripts/account_lifetime.py --orders ORD0908` | W0908 | 2026-11-06 | current for W0908 |
| A1b | same | $48,190 / $148,340 / **$248,489** / $202,313 / $171,529 | `uv run python scripts/account_lifetime.py --orders ORDALL` | W1028 | 2026-11-06 | current |
| A2 | funded mortality, $900 | **98%** of 52 XFA | `ASOF scripts/account_lifetime.py --orders ORD0908` | W0908 | 2026-11-06 | current for W0908 |
| A2b | same | 100% of 52 | `... --orders ORDALL` | W1028 | 2026-11-06 | current |
| A3 | funded median life, $900 | 12 trades / 20 days | same | both | 2026-11-06 | current |
| A4 | staggered 5 chains, bust days shared | 147/156 (94.2%) (W1028: 150/159, 94.3%) | same | | 2026-11-06 | current |

## Single-pass replay (scripts/quarterly_report.py, $900, from 2025-10-01)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| Q1 | time to first pass | **106 days**, 9 accounts | `ASOF scripts/quarterly_report.py --out /tmp/q.html` | W0908 | 2026-11-06 | current |
| Q1b | same | 106 days, 9 accounts | `uv run python scripts/quarterly_report.py --out /tmp/q.html` | W1028 | 2026-11-06 | current |
| Q2 | Standard vs No-Activation, first pass | $648 vs $823 | same | both | 2026-11-06 | current |

## ES unseen-market test (docs/ES_PREREG.md, pre-registered e24926e)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| E1 | ES recycling net, $900, 2016→2026-10-28 | **$20,338** (1,754 trades, PF 0.977, pass 32.3%) | `uv run python scripts/es_test.py` | ES 2016-01-01..2026-10-28 | 2026-11-09 | current |
| E2 | ES coin-flip median / 95th pct | $11,002 / $24,180 (real beats 86%) | same | same | 2026-11-09 | current |
| E3 | **ES verdict** | **does not confirm** (E1 < E2 95th pct) | same | same | 2026-11-09 | current |
| E4 | ES 2010-07..2015 (context) | net $2,478, PF 0.873, beats 95% of flips | same | ES 2010-07-01..2015-12-31 | 2026-11-09 | current |
| E5 | NQ reproduction via es_test.py | $44,359 / flip 95th pct $36,711 → confirms | `uv run python scripts/es_test.py --market NQ` | W1028 | 2026-11-09 | current; matches N rows |

## Risk size, ES sensitivities, two accounts (docs/PREREG_20261109.md, pre-registered ab112d1)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| K1 | risk-size verdict | **$900 stays** ($1,200/$1,500 higher in 3/4 datasets, not ES 2010–15) | `uv run python scripts/jx_ideas_20261109.py` | NQ/ES, both windows | 2026-11-09 | current |
| K2 | NQ 2016–26 net at $500/700/900/1200/1500 | $15,800 / $31,137 / $44,359 / $73,960 / $69,240 | same | W1028 | 2026-11-09 | current |
| K3 | ES 2016–26, $0.74 commission (post-hoc) | $27,587, beats 90% of flips | same | ES SEEN | 2026-11-09 | current, exploratory |
| K4 | ES 2016–26, settings × 0.31 (post-hoc) | $31,672, beats **100%** of flips (95th pct $23,998) | same | ES SEEN | 2026-11-09 | current, exploratory; tested on YM/RTY next |
| K5 | NQ + ES side by side | net $64,697; deepest −$4,444; payout months 32% (NQ alone 20%); flow corr 0.14 | same | SEEN | 2026-11-09 | current, descriptive |

## YM / RTY unseen-market tests (docs/PREREG_YM_RTY.md, pre-registered 23b0c8a)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| Y1 | YM unchanged: net / flip 95th pct | $11,744 / $10,714 → confirms (narrowly; beats 96%) | `uv run python scripts/ym_rty_test.py` | YM 2016-01..2026-10 | 2026-11-09 | current |
| Y2 | YM scaled ×2.55 | $11,593 / $14,671 → does not confirm | same | same | 2026-11-09 | current |
| Y3 | RTY unchanged | −$2,293 / $17,352 → does not confirm (beats 12%) | same | RTY 2017-08..2026-10 | 2026-11-09 | current |
| Y4 | RTY scaled ×0.14 | $8,928 / $11,849 → does not confirm | same | same | 2026-11-09 | current |
| Y5 | **scaled hypothesis** | **not supported** (0 of 2) | same | | 2026-11-09 | current; K4 treated as chance |
| Y6 | unchanged, beats coin flips | NQ 98%, YM 96%, ES 86%, RTY 12% | es_test.py, ym_rty_test.py | 2016→ | 2026-11-09 | current |

## Idea batch (docs/PREREG_BATCH_20261109.md, pre-registered fb76f72)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| B1 | batch verdict | 1 pass of 12: **#28 120-min time stop** | `uv run python scripts/idea_batch_20261109.py` | 5 datasets | 2026-11-09 | current |
| B2 | #28 recycling net vs baseline | NQ $45,554 vs $44,359; ES $24,638 vs $20,338; YM $2,020 vs $11,744; RTY −$1,745 vs −$2,293 | same | | 2026-11-09 | current |
| B3 | #28 margin over coin flip vs baseline | NQ-S 29,172 vs 25,548; NQ-O 1,866 vs 1,679 | same | | 2026-11-09 | current |

## Account size and payout path (scripts/account_size_test.py, NQ, risk = 0.45 × MLL)

Not pre-registered; describes account choice, not the strategy. The 100K/150K
funded scaling ladders are assumed (50K × 2 / × 3), and so is a $150 winning
day at every size.

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| Z1 | net per account, 2016–26: 50K / 100K / 150K, Standard | $44,359 / $62,660 / $95,324 | `uv run python scripts/account_size_test.py` | W1028 | 2026-11-09 | current |
| Z2 | deepest cash, same | −$3,520 / −$7,152 / −$9,952 | same | same | 2026-11-09 | current |
| Z3 | net per account, 2010–15, Standard | −$2,505 / −$5,144 / −$9,484 | same | 2010-07..2015 | 2026-11-09 | current |
| Z4 | Consistency path vs Standard, 2016–26 | 50K +$2,133; 100K +$3,444; 150K +$6,504. 2010–15: worse or equal | same | | 2026-11-09 | current |

## Timing patterns and Topstep cost structure (docs/PREREG_20261120.md, pre-registered 005220e)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| T1 | timing patterns (overnight, turn of month, pre-FOMC, gap fade, day of week) | **all fail**; NQ overnight SEEN +4.3 pts/night, t 1.66 | `uv run python scripts/patterns_20261120.py` | OLD / SEEN, 4 markets | 2026-11-20 | current |
| T2 | Back2Funded always / once vs never, NQ 2016–26 net | $55,663 / $53,764 vs $44,359 | `uv run python scripts/topstep_costs_20261120.py` | W1028 | 2026-11-20 | current |
| T3 | same, 2010–15 net | −$6,549 / −$4,737 vs −$2,505 → **fail** | same | 2010–15 | 2026-11-20 | current |
| T4 | doubled payout caps, change in 2016–26 net: 50K / 100K / 150K | +$329 / −$6,580 / −$9,287 | same | W1028 | 2026-11-20 | current |

## Lucid comparison (docs/PREREG_LUCID_20261120.md, pre-registered ddce1b3)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| L1 | LucidFlex 50K net / withdrawn / spent, $900 | $37,523 / $55,723 / $18,200 | `uv run python scripts/lucid_test_20261120.py` | W1028 | 2026-11-20 | current; prices and lock rule third-party |
| L2 | LucidFlex worst cash dip over 118 starts / beats coin flips | −$4,720 / 98% | same | W1028 | 2026-11-20 | current |
| L3 | LucidFlex 2010–15 net | −$701 | same | 2010–15 | 2026-11-20 | current |

## Crypto and prediction-market top-10 (PREREG_TOP10_20261120, bb5f06e; PREREG_POSTLISTING_20261120, 616bb9c)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| X1 | top-10 verdicts N1–N7 | N1–N3, N5, N6 fail; N4 no data; N7 not testable | `uv run python scripts/top10_20261120.py` | per test | 2026-11-20 | current |
| X2 | N5 stETH discount capture | ~$40–50 a year per $10K | same | 2023-04..2026-11 | 2026-11-20 | current |
| X3 | post-listing short, 2023 holdout (daily) | mean −$110.86 per $1,000 per 14d; 27% squeezed ≥ 50%; worst −$2,936 → **fail** | `uv run python scripts/postlisting_20261120.py --daily` | 79 listings 2023 | 2026-11-20 | current |

## Structure scan (docs/PREREG_STRUCTURE_SCAN_20261120.md, 3a29e05)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| G1 | coin-flip median net: Topstep 150K Cons / 150K Std / 50K Std / LucidFlex 50K / Tradeify Flex 50K | $34,116 / $30,319 / $18,046 / $18,519 / $11,110 | `uv run python scripts/structure_scan_20261120.py` | 2016–26 | 2026-11-20 | current; Lucid/Tradeify rules partly third-party |
| G2 | share of coin flips that profit, Topstep 50K Standard | 98% | same | 2016–26 | 2026-11-20 | current |

## Non-prop loophole hunt (docs/PREREG_LOOPHOLES_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| H1 | IPO value per RM applied r/(1+X), mean (halves) | 0.40% (1.69% / −0.76%) → FAIL | `uv run python scripts/ipo_test_20261120.py` | 19 IPOs 2024-05..2026-11 | 2026-11-20 | current; hand-collected sample |
| H2 | IPO avg profit per application, mean / median; RM/yr at 55 IPOs | RM311 / RM201; RM17.1K (mean), 90% range RM5.2K–31.1K | same | same | 2026-11-20 | post-hoc metric |
| H3 | FTMO 100K coin-flip median net at 1% / 2% / 3% risk | −$2,570 / $32,683 / $93,174 | `uv run python scripts/static_dd_20261120.py` | 2016–26 | 2026-11-20 | rules third-party; 2–3% risk may breach FTMO practices |
| H5 | Luno premium over Kraken × USD/MYR (BTC/ETH/SOL/XRP), 6 snapshots | +0.38% to +0.55% | `uv run python scripts/myx_gap_20261120.py` | 2026-11-20 02:31–03:23 UTC | 2026-11-20 | FX ref rate is daily |
| H4 | FTMO 100K real strategy net at 1% / 2% risk | $38,694 / $142,746 | same | 2016–26 | 2026-11-20 | same caveats |

## FTMO Futures vs Topstep (docs/PREREG_FTMO_FUTURES_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| F1 | real net: Topstep 50K / FTMO Fut Growth 50K / Pro 50K (100%) / Pro (50%) | $44,359 / $34,236 / $28,452 / $27,671 | `uv run python scripts/ftmo_futures_20261120.py` | 2016–26 | 2026-11-20 | FTMO rules third-party; reset price & ladder assumed |
| F2 | coin-flip median: same order | $18,046 / $1,906 / $1,523 / −$4,836 | same | 2016–26 | 2026-11-20 | same |
| F3 | worst dip: same order | −$3,520 / −$9,675 / −$9,310 / −$10,825 | same | 2016–26 | 2026-11-20 | same |
| F4 | FTMO Fut Growth / Pro net if renewal includes a free reset | $48,297 / $41,352 | sensitivity lines in the same output file | 2016–26 | 2026-11-20 | renewal-reset rule unverified |

## TradeDay / Bulenox vs Topstep (docs/PREREG_FIRMS2_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| F5 | real net: TradeDay FP 50K $85/mo / $189/mo / Bulenox Momentum 50K | $35,678 / $22,158 / −$4,139 | `uv run python scripts/firms2_20261120.py` | 2016–26 | 2026-11-20 | rules third-party; some assumed |
| F6 | coin-flip median: same order | $14,035 / −$4,213 / −$14,622 | same | 2016–26 | 2026-11-20 | same |
| F7 | worst dip: same order | −$4,835 / −$10,035 / −$10,840 | same | 2016–26 | 2026-11-20 | same |

## Global round 1 (docs/PREREG_GLOBAL_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| G3 | Breakout Classic 50K, 10x cap: real net (risk ≤$950 refund/no; ≤$1,250 refund/no) | $44,663 / $38,263; $57,215 / $49,215 | `uv run python scripts/global_round1_20261120.py` | 2016–26 | 2026-11-20 | rules third-party; bot policy unpublished |
| G4 | same, coin-flip median | $15,203 / $10,679; $24,507 / $17,863 | same | 2016–26 | 2026-11-20 | same |
| G5 | NQ trade leverage on 50K at $950 risk: median / p10 / p90 | 13.3x / 5.5x / 29.4x | inline check in session (micros × entry × $2 / 50K) | 2016–26 | 2026-11-20 | current |
| G6 | Tradeify Lightning 50K real net, cap $2,000 / $1,500 | $40,998 / $20,196 | same as G3 | 2016–26 | 2026-11-20 | cap unverified |

## Round 3 futures firms (docs/PREREG_ROUND3_20261120.md, pre-registered 486c51f)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| R1 | real net: Topstep 50K / MFFU Rapid EOD 50K / TFD Static Core / TFD Static Pro | $44,359 / $34,481 / $10,680 / $20,248 | `uv run python scripts/round3_20261120.py` | 2016–26 | 2026-11-20 | MFFU funded rules official; prices third-party; TFD from its own plans page |
| R2 | coin-flip median, same order (share profitable) | $18,046 (98%) / $7,358 (74%) / −$1,163 (38%) / $3,274 (71%) | same | 2016–26 | 2026-11-20 | same |
| R3 | worst dip, same order | −$3,520 / −$5,590 / −$3,226 / −$3,667 | same | 2016–26 | 2026-11-20 | same |
| R4 | TFD Core if payouts may go down to the floor (unconfirmed reading) | $18,253 real / $3,068 coin flip | same | 2016–26 | 2026-11-20 | upper bound only |

## Non-prop round 2 (docs/PREREG_NONPROP2_20261120.md, pre-registered f1eef1e)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| P1 | funding carry return on capital: rotating top-3 / BTC+ETH held | 2.9%/yr / 6.4%/yr | `uv run python scripts/nonprop2_20261120.py` | HL 2024-01..2026-11 | 2026-11-20 | basis and venue risk not modelled |
| P2 | capital to make $4,098/yr: rotating / held | $139,858 / $64,293 | same | same | 2026-11-20 | same |
| P3 | friend's NQ trades on own money, $900 risk: net / max DD | −$2,553 / −$73,445 | same | 2016–26 | 2026-11-20 | current |
| P4 | same, 2016–20 / 2021–26 | −$60,133 / +$57,580 | same | same | 2026-11-20 | current |

## Multi-firm portfolio (docs/PREREG_PORTFOLIO_20261120.md, pre-registered 0922084; addendum before part 2)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| M1 | net 2016–26: A Topstep×1 / B 4 firms ×1 / B− no Breakout / C max slots / C− | $44,359 / $154,625 / $116,362 / $551,113 / $512,850 | `uv run python scripts/portfolio_20261120.py` | 2016–26 | 2026-11-20 | firm caveats as per component prereg |
| M2 | worst dip (= cash on hand), same order | $3,520 / $22,853 / $13,829 / $66,990 / $57,966 | same | same | 2026-11-20 | same |
| M3 | monthly P&L correlation between firms | 0.80–0.88 | same | same | 2026-11-20 | same |
| M4 | coin flip, B: median net / profitable / 5th-pct worst dip | $51,287 / 94% / −$36,350 | same | same | 2026-11-20 | same |
| M5 | year-one net median, A / B− (share of starts losing) | $1,704 (32%) / $5,127 (35%) | `uv run python scripts/portfolio_starts_20261120.py` | starts 2016-01..2025-10 | 2026-11-20 | same |
| M6 | worst year-one out of pocket, A / B− | −$1,906 / −$6,722 | same | same | 2026-11-20 | same |

## Live-account predictions (docs/PREREG_LIVE_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| L1 | trades/month; fill rate; win rate; mean net R (full / recent) | 16.8 / 16.9; 80% / 79%; 53.1% / 55.6%; −0.001 / +0.083 | `uv run python scripts/live_predictions_20261120.py` | 2016-01..2026-10 / 2024-01..2026-10 | 2026-11-20 | prediction |
| L2 | cumulative net R after 40 trades, 5/50/95% (full / recent) | −10.8/+0.2/+11.9 / −8.7/+3.4/+14.6 | same | same | 2026-11-20 | prediction |
| L3 | Topstep 50K days to first pass, median (full / recent) | 36 / 26 | same | monthly starts | 2026-11-20 | prediction |
| L4 | Topstep 50K net after 3 / 6 / 12 months, median (full) | −$338 / $96 / $1,704 | same | monthly starts | 2026-11-20 | prediction |
| L5 | same, recent | −$244 / $713 / $8,354 | same | monthly starts 2024-01..2025-10 | 2026-11-20 | prediction |

## Portfolio 2: staggered starts, corrected costs (docs/PREREG_PORTFOLIO2_20261120.md, 5fe8339)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| Q1 | net 2016–26: B−c / C−sync / C−stag | $113,827 / $532,382 / $531,867 | `uv run python scripts/portfolio2_20261120.py` | 2016–26 | 2026-11-20 | current; supersedes M1 B−/C− for planning |
| Q2 | cash on hand: B−c / C−sync / C−stag | $14,590 / $49,792 / $50,502 | same | same | 2026-11-20 | same |
| Q3 | stagger vs sync: net / cash | −0.1% / +1.4% (not worth it) | same | same | 2026-11-20 | current |

## Market mix across accounts (docs/PREREG_MARKETMIX_20261120.md, 871e435; addendum before part 2)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| X1 | monthly correlation NQ–ES / NQ–YM / ES–YM (compliant) | 0.25 / −0.05 / −0.10 | `uv run python scripts/marketmix_20261120.py --compliant` | 2016–26 | 2026-11-20 | current |
| X2 | 5 Topstep all NQ vs 3NQ/1ES/1YM: net / cash on hand | $229,334 / $15,336 vs $176,902 / $4,741 | same | same | 2026-11-20 | current |
| X3 | 5T/5L/3M all NQ vs mixed: net / cash on hand | $529,425 / $52,994 vs $415,303 / $21,097 | same | same | 2026-11-20 | current; planning figure |
| X4 | trades skipped by anti-hedge filter: NQ / ES / YM | 69 / 54 / 85 | same | same | 2026-11-20 | current |

## Account size inside the market mix (docs/PREREG_SIZEMIX_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| S1 | 5 Topstep mixed, net: 50K / 100K / 150K | $176,902 / $254,379 / $383,019 | `uv run python scripts/sizemix_20261120.py` | 2016–26 | 2026-11-20 | 100K/150K ladders assumed |
| S2 | same, cash on hand | $4,741 / $22,578 / $33,749 | same | same | 2026-11-20 | same |

## FundedNext Futures addition (docs/PREREG_FUNDEDNEXT_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| F8 | FundedNext Rapid Pro 50K single NQ account, real net cap $1,000 / $1,250 | $14,482 / $21,416 | `uv run python scripts/fundednext_20261120.py` | 2016–26 | 2026-11-20 | payout share, cap, lock third-party |
| F9 | C-mix vs C-mix + 5 FundedNext: net / cash on hand | $415,303 / $21,097 vs $461,630 / $39,424 | same | same | 2026-11-20 | same |

## Manual entry delay (docs/PREREG_DELAY_20261121.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| D1 | Topstep 50K net at 0/1/2/3/5-min entry delay, 2016–26 | $44,359 / $43,516 / $43,986 / $37,348 / $27,080 | `uv run python scripts/delay_20261121.py` | 2016–26 | 2026-11-21 | current |
| D2 | same, 2024–26 | $25,172 / $20,401 / $22,720 / $21,028 / $15,077 | same | 2024–26 | 2026-11-21 | current |

Raw output for every command above is in `docs/jx_runs/`.

## Liquidation bonuses (docs/PREREG_LIQUIDATIONS_20261120.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| LQ1 | Registered test: venues passing / overall | 7 pass; OVERALL PASS = True | `uv run python -I scripts/liquidations_20261120.py` | 2024-11..2026-10, 8 chains | 2026-11-21 | measured (net = bonus − gas only; BNB, Solana, Compound forks unmeasured) |
| LQ2 | Combined outside-top-3 net bonus, passing venues, H1 / H2 | $1.70M / $1.09M per month | same | halves | 2026-11-21 | measured; sum over all other winners, not one bot |
| LQ3 | Top-3 share (tx from) H1 / H2: Arbitrum v3, Base v3, Avalanche v3, Polygon v3, Optimism v3 | 0.30/0.09, 0.36/0.11, 0.41/0.26, 0.17/0.09, 0.19/0.38 | same | halves | 2026-11-21 | measured |
| LQ4 | Same with winner = liquidator field: venues passing | 5 (Arbitrum v3 fails, H2 top-3 0.62) | same | halves | 2026-11-21 | measured sensitivity |
| LQ5 | Median active (>= 12 wins) bot outside top 3, net $/month H2: Arbitrum / Base / Avalanche / Optimism / Polygon (Aave v3) | $226 / $31 / $729 / $0 / $83 | same | H2 | 2026-11-21 | measured, gas-only, survivor-biased |
| LQ6 | Same, 75th percentile H2 | $839 / $473 / $1,892 / $56 / $516 | same | H2 | 2026-11-21 | measured, same caveats |
| LQ7 | Debt repaid in passing Aave v3 pools, H1 → H2 | roughly halved ($70M → $41M Arbitrum; $42M → $32M Base) | same | halves | 2026-11-21 | measured; income depends on volatility |
| LQ8 | Chains complete / unmeasured | 8 complete; BNB unmeasured | `data/public/liq_*_state.json`; `docs/jx_runs/fetch_liq_*` | | 2026-11-21 | measured |

## Liquidation monthly lumpiness (docs/PREREG_LIQ_MONTHLY_20261121.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| M1 | 24-month gross bonus, five main pools; share from top 3 / top 5 months | $44.95M; 54.2% / 70.3% | `uv run python -I scripts/liq_monthly_20261121.py` (output `docs/jx_runs/liq_monthly_20261121.txt`, re-run identical) | 2024-11..2026-10 | 2026-11-21 | measured |
| M2 | Months with gross bonus under $200K | 10 of 24 | same | same | 2026-11-21 | measured (Jx quoted 11) |
| M3 | Biggest months, gross bonus | 2025-02 $12.0M, 2025-10 $6.9M, 2026-02 $5.4M, 2025-11 $4.2M, 2025-04 $3.1M | same | same | 2026-11-21 | measured (Jx quoted $11.2M / $6.6M / $5.1M / $4.0M) |
| M4 | Months above $3M / above $1M gross | 6 of 24 / 9 of 24 (counted from the month table) | same | same | 2026-11-21 | measured |
| M5 | Median active non-top-3 bot (zeros included): months under $200 / $200–1,000 / over $1,000 | 23 / 1 / 0 of 24 | same | same | 2026-11-21 | measured, gas only |
| M6 | Median bot that won at least once: months under $200 / $200–1,000 / over $1,000 | 17 / 6 / 1 of 24 | same | same | 2026-11-21 | measured, gas only |
| M7 | Outside-top-3 net, 24 months pooled; share from top 3 / top 5 months | $10.0M; 52.4% / 73.7% | same | same | 2026-11-21 | measured, gas only |
| M8 | Months since the March 2026 SVR switch with gross bonus above $1M | 1 of 8 (June 2026, $1.94M); the other 7 were $18K–$130K | same | 2026-03..2026-10 | 2026-11-21 | measured |

## Radar, workstream C (docs/PREREG_RADAR_20261121.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| RD1 | Radar baseline sweep counts (run 44885195094) | 9,086 protocols; 14,884 pools, 1,295 paying rewards; 714 live Merkl campaigns; 67 incentive-related Snapshot proposals (of 373 in 45 days); 1,287 of 1,317 pages fetched | Actions `radar.yml` → `scripts/radar.py`; log `docs/jx_runs/radar_44885195094.txt` | snapshot 2026-11-21 | 2026-11-21 | measured (live sources; not reproducible later by design) |
| RD2 | Candidates surviving screening / all five filter parts verified / near-miss rows | 93 / 12 / 1,963 | same | same | 2026-11-21 | measured |
| RP1 | Alpha Futures Standard 50K, manual entry 3 min late: real net / coin-flip median (profitable) / worst dip | $40,155 / $8,998 (81%) / −$4,773 (flag needs ≥ −$4,641: not flagged) | `uv run python scripts/radar_price.py` → `docs/jx_runs/radar_price_20261121.txt` | 2016-01..2026-10 | 2026-11-21 | current, re-run identical |
| RP2 | Topstep 50K reference at 3-min delay: real / coin flip / dip | $37,348 / $14,701 / −$3,094 | same | same | 2026-11-21 | current |
| RP3 | Blue Guardian Elite 50K, 3-min delay, purchase price bracket $141 / $350 (sensitivity only; price not readable) | real $43,877 / $37,398; coin flip $6,442 / −$1,457 | same | same | 2026-11-21 | sensitivity, not ranked |
| RP4 | Existing models re-priced by the radar (no delay) match the ledger: Topstep, Lucid, MFFU, TradeDay, Bulenox, FTMO Growth, TFD | identical to G1/F1/R1/F5/F6/F8/R2 values; except FTMO Pro: $27,428 / $1,810 vs ledger F1 $28,452, because this script scales the $900 trades to $800 instead of re-simulating at $800 (contract rounding) | same | same | 2026-11-21 | current |
| RT1 | #201 Lista stables: Stage 1 net (last 60 d) | 4.61%/yr (kill < 8%) | `uv run python scripts/incentives_w1_20261121.py` → `docs/jx_runs/incentives_w1_20261121.txt` | 2026-09-22..2026-11-21 | 2026-11-21 | current, re-run identical (data `data/radar/charts.parquet`, radar run 5) |
| RT2 | #202 Dolomite stables: Stage 1 net | 6.38%/yr (kill) | same | same | 2026-11-21 | current |
| RT3 | #203 Bluefin USDSUI-USDC: Stage 1 / half 1 / half 2 net; worst 7-day TVL ratio; $ on $10K | 13.75% / 22.92% / 16.26%; 0.32 (loss proxy hit); $1,962/yr | same | 2026-03-04..2026-11-21 | 2026-11-21 | current; assumptions: T-bill 4%, 10% reward haircut, $5/tx Ethereum |

## Liquidation replay: price-update gap, gas bidding, competition by size (docs/PREREG_LIQ_REPLAY_20261121.md, addenda 1–5)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| RP1 | Registered screen (ideal arm, 4 feed-ok chains: Arbitrum, Base, Avalanche, Polygon): pooled reachable share by count / by value; verdict | 13.1% / 10.1%; PLAUSIBLE (4 of 4 venues >= 10% by count) | `uv run python -I scripts/liq_replay_20261121.py 2` (output `docs/jx_runs/liq_replay_20261121.txt`, re-run identical; data `data/public/liq_replay_gaps_s2_*`, fetch logs `docs/jx_runs/liq_replay_s2_*`) | liquidations > $50 bonus, 2026-04-01..2026-10-31, 1,204 resolved events | 2026-11-21 | measured; UPPER BOUND (assumes instant detection); Base uses latest oracle source and a 1,000-block window (addendum 4) |
| RP2 | Share of liquidations landing in the SAME block as a price update of their feed: Arbitrum / Base / Avalanche / Polygon | 63.8% / 77.9% / 65.7% / 76.1% (random blocks: ~0) | same | same | 2026-11-21 | measured |
| RP3 | Reachable share by count / by value per venue (ideal arm, delay 2–3 blocks): Arbitrum, Base, Avalanche, Polygon | 15.0%/10.0%, 10.4%/12.5%, 10.4%/10.3%, 15.8%/8.2% | same | same | 2026-11-21 | measured |
| RP4 | Post-hoc: reachable share by count / by value if our delay is 5 blocks: Arbitrum, Base, Avalanche, Polygon | 12.3%/9.3%, 8.6%/10.1%, 6.7%/9.5%, 7.9%/4.0% | same | same | 2026-11-21 | measured, post-hoc descriptive |
| RP5 | Post-hoc month split, pooled ideal arm: June 2026 vs other window months, by count / by value | 13.7%/10.9% (953 events) vs 10.8%/6.5% (251 events) | same | same | 2026-11-21 | measured, post-hoc descriptive |
| RP6 | Optimism excluded by the feed check | 93% of resolved events show no update of the resolved feed in the window; its 96% reachable share is not credible | same | same | 2026-11-21 | measured data-quality failure (feed not resolved) |
| RP7 | Winner gas / bonus, median, by bonus size ($50–200 / $200–1K / $1K–5K / > $5K): Arbitrum, Base | 0.11%/0.04%/0.01%/0.00%; 0.97%/0.34%/0.05%/0.01% | same | last 12 months, 5 pools | 2026-11-21 | measured, gas only |
| RP8 | Winner gas / bonus, 90th percentile, $50–200: Base / Avalanche / Optimism | 8.1% / 9.3% / 37.9% | same | same | 2026-11-21 | measured |
| RP9 | Share of bonus won by addresses with >= 50 wins, events above $200 (range over size buckets): Arbitrum / Avalanche / Polygon / Base / Optimism | 72–90% / 92–97% / 89–91% / 41–61% / 36–50% | same | same | 2026-11-21 | measured |
| RP5 | FuturesElite Elite 50K (manual entry, 3-min delay; rules own FAQ, price $128 third-party): real / coin flip (profitable) / dip | $31,071 / $5,903 (79%) / −$2,560 → meets the pre-registered "extra slot" flag | `uv run python scripts/radar_price.py` | 2016-01..2026-10 | 2026-11-21 | current, re-run identical; corrected per addendum 6 (first run with assumed lock: $44,000, superseded) |
| RP6 | same at price $160 / $200 (sensitivity) | real $27,999, coin flip $2,383 (63%), dip −$3,200; real $24,159, coin flip −$2,160 (38%), dip −$4,525 → flag fails above ~$128–150 | command in `docs/jx_runs/radar_fe_corrected_20261121.txt` header | same | 2026-11-21 | sensitivity |
| RP7 | Goat Flex 50K / Blueberry Ascent 50K (bots): real / coin flip / dip | $23,784 / −$3,419 / −$6,322; $23,397 / −$4,016 / −$10,982 | `uv run python scripts/radar_price.py` | same | 2026-11-21 | current; prices third-party |
| FB1 | #204 stable yield rotation: Stage 1 / half 1 / half 2 net; loss-stress events | 13.23% / −6.53% / 4.79%; 7 | `uv run python scripts/fallback_20261121.py` → `docs/jx_runs/fallback_20261121.txt` | 2024-11..2026-10 | 2026-11-21 | current, re-run identical; data `data/public/fallback_*` (fallback fetch run 44898113814) |
| FB2 | #205 HLP vault: Stage 1 / half 1 / half 2 annualised; worst drawdown | 4.89% / 27.65% / 7.88%; −0.80% (sparse points) | same | same | 2026-11-21 | current |
| NR1 | #207 new stable rewards: events / taken / stress share; Stage 1; post-hoc no-stress halves | 242 / 100 / 26%; −61.7%/yr; 4.32% / −0.46% | `uv run python scripts/newrewards_20261121.py` | 2024-11..2026-10 | 2026-11-21 | current |
| PG1 | #210 programme halves: sUSDe / bUSD0 / sUSDf / Sky | 9.09%/4.30%; 13.02%/2.99%; 7.10%/4.87%; 5.48%/3.18% | `uv run python scripts/programmes_20261121.py` | 2024-11..2026-10 | 2026-11-21 | current |
| PM1 | Prop products, avg $/month 2016–26 (real): Topstep 50K / Alpha Std (3-min) / Lucid / TradeDay $85 / MFFU / FuturesElite (3-min) | $341 / $309 / $289 / $274 / $265 / $239; last-24-month avg $1,006 / $979 / $644 / $588 / $819 / $1,022 | `uv run python scripts/radar_monthly_20261121.py` | 2016-01..2026-10 | 2026-11-21 | current |
| CE1 | Stage 0.5 ceilings: #217 best-venue carry (HL leg, hindsight top 3 of 12 coins, 90 d) / #214 yCRV + CRV short funding / ETH, SOL, BTC hedged | 7.8% (kill) / 25.0% / 9.6%, 9.3%, 9.6% | `uv run python scripts/ceiling_20261121.py` → `docs/jx_runs/ceiling_20261121.txt` | HL funding to 2026-11-19; pools snapshot 2026-11-20 | 2026-11-21 | current, re-run identical |
| FG1 | #208 funding gaps pooled (SUPERSEDED: fees double-counted) | 7.58% / 13.79% / 4.43%; 111 / 124 | `uv run python scripts/fundgap_20261121.py` | 2024-11..2026-10 | 2026-11-21 | current, re-run identical |
| HG1 | #212 / #213 hedged staking / farming Stage 1 | −2.23% / −3.63% (KILL) | `uv run python scripts/hedged_20261121.py` | 2026-08..10 | 2026-11-21 | current, re-run identical |
| HG2 | #214 rule halves; with wrapper discount Stage 1; yCRV/CRV and cvxCRV/CRV ratio start→end | 8.32% / 15.52%; −162.5%; 0.977→0.555, 0.949→0.419 | `scripts/hedged_20261121.py`, `scripts/hedged_wrappers_20261121.py` | 2024-11..2026-10 | 2026-11-21 | current |
| HG3 | #216 gold carry halves | 7.07% / 5.12% | `uv run python scripts/goldcarry_20261121.py` | 2025-04..2026-10 | 2026-11-21 | current |
| B4a | #221 GM hedged: fee-APY halves; real GM prices halves | 21.82% / 10.10%; 3.62% / 3.18% | `scripts/batch4_20261121.py`, `scripts/gm_robust_20261121.py` | 2024-11..2026-10 | 2026-11-21 | current |
| B4b | #224 / #227 Stage 1; #225 primary / equal-weight halves; #222 days | −12.03% / 5.79%→halves 3.65% / −16.81%; 9.69%/4.39% vs 10.74%/13.22%; 67 days | `uv run python scripts/batch4_20261121.py` | same | 2026-11-21 | current |
| B5 | #228 SKY hedged halves (112 days); #229 ceilings ATOM / INJ | 12.85% / 16.86%; 4.93% / 12.06% | `scripts/sky_stage2_20261121.py`, `scripts/batch5_20261121.py` | 2026-07..10 | 2026-11-21 | current |
| BC | #209 ceiling; #219 corrected ceiling | 11.44%; 6.79% | `uv run python scripts/borrow_ceiling_20261121.py` | snapshot 2026-11-21 | 2026-11-21 | current |
| PD | #211 Pendle Stage 1 mean annualised | −7.04% (1 depeg in 9) | `uv run python scripts/pendle_20261121.py` | cohorts 2026-05..07 | 2026-11-21 | current |
| SP1 | #230 Liquity v2 SP deposits / total interest per year / max SP APY | $3,648 / ~$1,040 / 48.2% | Actions `fetch_fallback.py sp_data` → `data/public/sp_liquity_api.json` | snapshot 2026-11-22 | 2026-11-22 | measured (live API, not reproducible later) |
| RP8 | MFFU Builder 50K: $153 list / $107 code — real, coin flip (profitable), dip | $25,323, $2,022 (62%), −$6,732 / $32,453, $9,759 (85%), −$4,708 | `uv run python scripts/radar_price.py` | 2016-01..2026-10 | 2026-11-22 | current |
| RP9 | MFFU Studio #001 / #002 / #003: real; coin flip (profitable) | $7,551, −$2,528 (16%) / $15,602, −$3,770 (21%) / $3,249, −$1,775 (14%) | `uv run python scripts/radar_price_one.py mffu_studio` | 2016-01..2026-10 | 2026-11-22 | current, re-run identical |
| RP10 | TTP Futures Prime 50K ($99, third-party price): real / coin flip (profitable) / dip | $46,597 / $14,016 (95%) / −$4,884 | `uv run python scripts/radar_price_one.py ttp_prime50` | 2016-01..2026-10 | 2026-11-22 | current, re-run identical |
| RP11 | TTP sensitivity: $59.40 / $149 / $199 / 3-min delay — real, coin flip | $53,527, $21,704 / $37,847, $4,249 / $29,097, −$5,709 / $33,434, $10,732 | `uv run python scripts/ttp_sens_20261122.py` | same | 2026-11-22 | sensitivity |
| RP12 | Traders Launch 100K / 200K: real, coin flip | $722, −$13,645 / $4,371, −$24,351 | `uv run python scripts/radar_price_one.py traders_launch` | same | 2026-11-22 | current |
| RP13 | TTP Futures Prime 150K ($289): real / coin flip / dip | $43,662 / −$6,562 (38%) / −$19,074 | `uv run python scripts/radar_price_one.py ttp_prime150` | 2016-01..2026-10 | 2026-11-22 | current, re-run identical |
| RP14 | DayTraders EOD 50K at $99 / $199 (sensitivity; price unread): real, coin flip, dip | $48,602, $13,511 (89%), −$3,079 / $36,802, −$4,406 (29%), −$6,989 | `uv run python scripts/radar_price_one.py dt_eod50` | 2016-01..2026-10 | 2026-11-22 | sensitivity, re-run identical |
| RP15 | FuturesElite Elite 50K, 3-min delay, reset $89 (own page): real / coin flip / dip | $33,645 / $9,121 (91%) / −$2,014 | `uv run python scripts/radar_price_one.py fe_elite50 --delay` | same | 2026-11-22 | current (supersedes RP5) |

## Liquidation: Morpho Blue on Base (docs/PREREG_LIQ_MORPHO_20261121.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| MO1 | Stage-1 pilot gross bonus / events / winners / top-3 share | $2.39M / 6,600 / 848 / 0.28 | `uv run python -I scripts/liq_morpho_20261121.py pilot` (`docs/jx_runs/liq_morpho_20261121_pilot.txt`) | 2026-08-01..10-31 | 2026-11-21 | measured; not killed (line $3,750) |
| MO2 | Registered venue test (top-3 < 60%, events every month, outside-top-3 net >= $500/month), both halves | PASS: top-3 14.9% / 3.7%; 12/12 months both halves; outside-top-3 net $459K / $3.79M per month pooled | `uv run python -I scripts/liq_morpho_20261121.py full` (`docs/jx_runs/liq_morpho_20261121.txt`, re-run identical; data `data/public/liq_morphobase*`) | 2024-11..2026-10 | 2026-11-22 | measured, gas only, upper bound |
| MO3 | 24-month gross bonus; share of top 5 months; months under $200K | $54.1M; 89.1%; 12 of 24 | same | same | 2026-11-22 | measured |
| MO4 | Gross bonus since March 2026: Morpho Base vs five Aave pools | $12.1M vs $2.3M | same + `liq_monthly_20261121.txt` | 2026-03..2026-10 | 2026-11-22 | measured |
| MO5 | Share of value won by addresses with >= 50 wins (liquidator field), by size bucket | 81–86%; top 10 hold 48–52% | same | last 12 months | 2026-11-22 | measured |
| MO6 | Median active non-top-3 bot: months under $200 / over $1,000 (zeros included); winners only under 200 / 200–1,000 / over 1,000 | 23 / 1 of 24; 16 / 4 / 4 of 24 | same | same | 2026-11-22 | measured, gas only |
| B14 | Addendum 14 batch (#237–#258): flagged on verified/registered prices — TTP Prime 50K reset $79 $49,057 / $16,960 / −$3,884; FE Nitro 50K (3-min) $48,463 / $15,373 / −$4,331. Would flag at a bracket price only: TTP Instant $299, LucidDaily $99, MFFU Pro $127, DayTraders S2F $199, FE Prime $129/$229, FE Instant $199/$349, BG Reserve $150 | see `docs/jx_runs/radar_batch14_20261122.txt` | `uv run python scripts/radar_batch14_20261122.py` | 2016-01..2026-10 | 2026-11-22 | current, re-run identical |
| B6 | Batch 6 (#259–#278): #276 HYPE hedged staking halves 24.90% / 9.16% (Stage 1 9.93%), robustness year 2: 7.29% no staking, 8.15% at 2×, 6.48% both; #260 / #261 Stage 1 −0.25% / −5.67%; #263 / #278 Stage 1 −26.25% / −41.33%; #264 halves −37.93% / 6.47%; #267 Stage 1 −83.45%; ceilings #269 3.89%, #271 2.64%, #277 6.32%, #259 33.18%, #262 19.99% | see the PREREG final-results table | `scripts/batch6a/b/c/s_20261122.py`, `votium_20261122.py`, `hype_robust_20261122.py` | 2024-11..2026-11 | 2026-11-22 | current, re-runs identical |
| FG2 | #208 corrected (fee bug fixed): Stage 1 / halves; fees ×1.5 / ×2 halves | 13.30% / 20.30% / 11.87%; 17.05% / 8.15%; 13.79% / 4.43% | `uv run python scripts/fundgap_20261121.py`; `scripts/fundgap_sens_20261122.py` | 2024-11..2026-10 | 2026-11-22 | current, re-run identical |
| RF | Refinement R1–R7 chosen variants: year 1 / year 2 / year 2 costs ×1.5 | R1 24.86/17.08/15.96; R2 18.43/−10.20/−10.20; R3 −1.31/−31.76/−33.81; R4 0.65/−27.17/−29.14; R5 23.39/9.26/9.26; R6 11.62/9.79/9.79; R7 17.36/6.36/5.63 | `uv run python scripts/refine_20261122.py` | 2024-11..2026-10 | 2026-11-22 | current |
| WF1 | Walk-forward OOS halves / all-months costs ×1.5: G1 funding gaps; G5 HYPE; G6 Gains; G1 taker-only (post-hoc) | 12.80 / 18.22 / 14.45; 14.97 / 8.72 / 11.86; 9.61 / 14.06 / 11.46; 8.62 / 12.70 / 5.94 | `uv run python scripts/walkforward_20261122.py` | OOS 2025-05..2026-10 | 2026-11-22 | current, re-run identical |

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| MR1 | Morpho Base: share of liquidations in the same block as an oracle price update / within 1 block | 93.8% / 97.9% (random blocks 0.3%) | `uv run python -I scripts/liq_morpho_replay_20261121.py 2` (`docs/jx_runs/liq_morpho_replay_20261121.txt`, identical on re-run; data `data/public/liq_replay_gaps_s2_morphobase.parquet`) | 397 sampled events, 2026-04..10 | 2026-11-22 | measured |
| MR2 | Reachable share for a watcher 2 blocks after the update: events / bonus value; registered verdict | 2.1% / 0.8%; DROP (< 5% and < 5%) | same | same | 2026-11-22 | measured upper bound at block-level latency |
| MR3 | Reachable share in stress months June 2026 / October 2026 / other months | 0.0% / 0.0% / 12.5% (value 10.5%) | same | same | 2026-11-22 | measured, descriptive |
| B7a | #225 gUSDC price-based vs APY-based return (549 days); OOS halves; costs ×1.5; verdict | 6.94% vs 10.67%/yr; 16.11% / −19.94%; 3.96%; FAIL | `uv run python -m scripts.batch7_20261122` (`docs/jx_runs/batch7_20261122.txt`, identical on re-run) | `data/public/batch7_gains_prices.parquet` (DefiLlama coins) | 2026-11-22 | measured (price feed noisy) |
| B7b | G9 Pendle walk-forward, 344 stable markets incl. expired: OOS halves; costs ×1.5; verdict | 0.82% / 7.85%; 2.86%; FAIL | same | `data/public/batch7_pendle_*.parquet` (Pendle API) | 2026-11-22 | measured |
| B7c | $10K market-order cost per side, median (Aevo / dYdX / HL); top-of-book median | 55.0 / 23.2 / 1.85 bps; $2,888 / $8,334 / $400 | same | `data/public/batch7_orderbooks.json` (647 books, 3 h, 2026-11-22) | 2026-11-22 | measured, one window |
| B7d | #276 with liquidations: count (1.5× / 2× / 3×); walk-forward halves; costs ×1.5; verdict | 2 / 3 / 12; 13.62% / −8.85%; 2.67%; FAIL | `uv run python -m scripts.batch8_20261122` part D (`docs/jx_runs/batch8_20261122.txt`, identical on re-run) | `data/public/batch7_hype4h.parquet` (HL candles) | 2026-11-22 | measured; 5% maintenance margin assumed |
| B8a | Batch 8 Stage 1 (2026-08..10): #280 / #288 / #284 / #281 / #282 / #285 | 12.72 / 27.30 / −2.08 / 2.62 / −30.81 / −4.13 %/yr | same | `data/public/batch8_raw.json` (Deribit, HL, Kamino, DefiLlama coins) | 2026-11-22 | measured; kill-only stage |
| B10a | #298 rows meeting the flag rule at 0 / 40 / 60 / 80% off (all 62; verified-price 35) | 18 / 39 / 52 / 55; 7 / 16 / 25 / 28 | `uv run python -m scripts.salewindow_20261122` (`docs/jx_runs/salewindow_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10 | 2026-11-22 | measured; resets discounted (optimistic) |
| B10b | #300 share-hedged stock-perp carry, Stage 1; #314 index perps | −13.28% / −2.21%/yr | `uv run python -m scripts.batch10_20261122` | `data/public/batch8_raw.json` HIP-3 funding 2026-08..10 | 2026-11-22 | measured |

## Liquidation best-case check (docs/PREREG_LIQ_BESTCASE_20261122.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| BC1 | Mean income per active non-top-3 bot-month, Aave five pools / Morpho Base: 24 months | $1,022 / $2,143 (median $0 for both) | `uv run python -I scripts/liq_bestcase_20261122.py` (`docs/jx_runs/liq_bestcase_20261122.txt`, re-run identical) | 2024-11..2026-10 | 2026-11-22 | measured, gas only |
| BC2 | Same, last 8 months (Mar–Oct 2026) | $587 / $881 (median $0) | same | 2026-03..10 | 2026-11-22 | measured, gas only |
| BC3 | Same, quiet months (venue gross < $200K) vs the 5 biggest months | $98 / $84 vs $3,127 / $5,351 | same | 24 months | 2026-11-22 | measured, gas only |
| BC4 | Parity case (one Aave-pool-sized plus one Morpho-sized entry): mean per month, 24 months / last 8 months | $3,165 / $1,468; "USD 500–1,500 best case" SUPPORTED as a parity case; new-bot parity unproven | same | same | 2026-11-22 | measured, gas only, upper bound |
| BC5 | Who wins same-block events (gap <= 1): distinct winners, top-3 / top-10 share, repeat-winner (>= 50 wins) share: Aave sample / Morpho sample | 109 winners, 0.38 / 0.71, 77% / 114 winners, 0.26 / 0.59, 75% | same | replay samples | 2026-11-22 | measured |
| BC6 | Fair share of the same-block pool per active bot, last 8 months: Aave five pools / Morpho Base | $815 / $4,322 a month, before costs (24-month figures $4,127 / $11,177) | same | same | 2026-11-22 | measured model, upper bound |
| S3a | #323 hedged extreme-funding harvest, Stage 1; coins/day above 100%/yr funding 2024 / 2025 / 2026 | −1.36%/yr; 1.3 / 0.1 / 0.1 | `uv run python -m scripts.sweep3_20261122` (`docs/jx_runs/sweep3_20261122.txt`, identical on re-run) | `data/public/hl_funding.parquet` | 2026-11-22 | measured |
| M300 | Months >= $300 / rolling-12m averaging >= $300/mo: Topstep 50K; Topstep+Lucid+TTP (1 each) | 20% / 39%; 27% / 61% (avg $341 and $1,007/mo; last 36 months $751 and $2,085/mo) | `uv run python -W ignore -m scripts.monthly300_20261122` (`docs/jx_runs/monthly300_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10 | 2026-11-22 | measured |
| B8s | #280 halves (registered); tradeable slice HL–Deribit BTC/ETH/SOL/XRP; #288 halves without survivorship | 16.28% / 9.86%; −1.42% / −0.17%; −5.60% / −4.86% | `uv run python -m scripts.batch8s_20261122` (`docs/jx_runs/batch8s_20261122.txt`, identical on re-run) | `data/public/batch8s_raw.json` | 2026-11-22 | measured |
| PV1 | Re-priced with official rules: Topstep Consistency path; TTP Instant at $499; LucidDaily corrected at $99/$199; FE Instant corrected | $46,492; $43,076 (no flag); $55,283 / $39,083; $39,117 | `uv run python -m scripts.prop_reprice_verified_20261122` (`docs/jx_runs/prop_reprice_verified_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; rules from official pages (`data/public/propverify`) | 2026-11-22 | measured; rules verified per docs/PROP_VERIFY_20261122.md |
| PJ1 | Priced at Jx-supplied checkout prices: DayTraders EOD 50K $105; LucidDaily EOD eval $85.40 promo; LucidFlex DLL ON $80.50 promo | $47,894 / $12,461 / −$3,265; $57,486 / $24,093 / −$3,758; $39,455 / $20,175 / −$4,478 | `uv run python -m scripts.prop_price_jx_20261122` (`docs/jx_runs/prop_price_jx_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; prices from Jx | 2026-11-22 | measured; prices third-party (Jx) |
| OW1 | #291 option wrap: real net; coin-flip median; worst dip | −$28,411; −$74,810 (0%); −$55,103 | `uv run python -m scripts.optionwrap_20261122` (`docs/jx_runs/optionwrap_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; VXN (FRED) | 2026-11-22 | modelled (Black-Scholes at VXN; 0DTE assumed for all years) |

## Liquidation: newer chains and Compound v3 (PREREG_LIQ_NEWCHAINS_20261122.md, PREREG_LIQ_COMET_20261122.md)

| # | figure | value | command | window | computed | status |
|---|---|---|---|---|---|---|
| NC1 | Stage-1 pilot gross, best venue: Sonic / Linea / Ink / zkSync / Soneium (kill line $3,750) | $1,874 / $755 / $257 / $84 / $482: all killed | `uv run python -I scripts/liq_newchains_20261122.py pilot` (`docs/jx_runs/liq_newchains_20261122_pilot.txt`) | 2026-08..10 | 2026-11-22 | measured |
| NC2 | Mantle pool 0xcfa5ae7c2c: registered test; 24-month gross; share under $50 | PASS (top-3 0.51/0.45; outside-top-3 net $4,586/$2,079 a month pooled); $161,853; 10,789 of 11,146 events | `uv run python -I scripts/liq_newchains_20261122.py full` (`docs/jx_runs/liq_newchains_20261122.txt`) | 2024-11..2026-10 | 2026-11-22 | measured, gas only |
| NC3 | Mantle pool: mean / median income per active non-top-3 bot-month, H1 / H2 | $147 / $64; median $0 | inline analysis of the same data (script `liq_newchains_20261122.py` output plus `liq_bestcase` method) | same | 2026-11-22 | measured, gas only |
| CM1 | Compound v3 stage-1 pilot gross: Base / Arbitrum / Optimism / Polygon | $9.1K / $102.6K / $3.6K (killed) / $0 (killed) | `uv run python -I scripts/liq_comet_20261122.py pilot` | 2026-08..10 | 2026-11-22 | measured |
| CM2 | Compound v3 stage 2: venues passing | 0 (Base USDC Comet misses by one month in H2; Arbitrum USDC Comet misses H1 top-3 0.602 and one month) | `uv run python -I scripts/liq_comet_20261122.py full` | 2024-11..2026-10 | 2026-11-22 | measured |
| CM3 | Compound v3 main USDC Comets, 24-month gross: Base / Arbitrum; last 8 months | $2.45M / $1.83M; $45K / $59K | same | same | 2026-11-22 | measured |
| CM4 | Mean income per active non-top-3 bot-month, Base / Arbitrum USDC Comet: 24 months vs last 8 months | $1,558 / $723 vs $2 / $11 (median $0) | same data, bestcase method | same | 2026-11-22 | measured, gas only |
| CM5 | Buy transactions that also absorb in the same transaction: Base / Arbitrum USDC Comet | 66.9% (139 sampled) / 46.1% (269 sampled): MIXED | job `liq_comet_timing`, `docs/jx_runs/fetch_public_*` | all | 2026-11-22 | measured sample |
| PB1 | Frozen 50K baseline: LucidFlex DLL ON; LucidFlex DLL OFF; DayTraders EOD; Blueberry Ascent (expiry = reset) | $40,545; $34,770; $47,894; $30,747 | `uv run python -m scripts.prop_baseline_20261122` (`docs/jx_runs/prop_baseline_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; inputs docs/radar/prop_assumptions_20261122.csv | 2026-11-22 | measured; inputs from Jx + official pages |
| B9 | MYR benchmark 2006–26 CAGR: S&P 500 / 70-30 / FD (assumed 2.5%); #292–#295 walk-forward CAGR | 11.42% / 9.06% / 2.53%; 6.05% / 13.57% / 8.36% / 13.46% (all FAIL) | `uv run python -m scripts.batch9_20261122` (`docs/jx_runs/batch9_20261122.txt`, identical on re-run) | FRED, Yahoo SPY, Cboe | 2026-11-22 | measured |
| B10c | #303 additions: mean excess per event, t-stat, halves; quarterly-only subset | +3.90%, 2.97, +4.19% / +3.72%; +3.49% (t 2.36, n 22) | `uv run python -m scripts.batch10_20261122` (`docs/jx_runs/batch10_20261122.txt`, identical on re-run) | Wikipedia constituents, Yahoo | 2026-11-22 | measured; subset is context |
| SC1 | #320 stablecoin pools Stage 1 | 21.27%/yr (KILL) | `uv run python -m scripts.smallcap_20261122` (`docs/jx_runs/smallcap_20261122.txt`, identical on re-run) | DefiLlama | 2026-11-22 | measured |
| S3b | #322 flow-weighted edge; #324 APY-based Stage 1; #325 Stage 1 | −6.95 bps; 94.78%/yr; −23.41%/yr | `uv run python -m scripts.sweep3_20261122` (`docs/jx_runs/sweep3_20261122.txt`, identical on re-run) | dYdX, HL, DefiLlama | 2026-11-22 | measured |
| S4 | #334 mean / t; #335 halves; #337 Stage 1; #303 tradeable check (post-announcement entry) mean / t / n | +0.28% / 0.03; −30.87% / +24.21%; −1.08%; +0.17% / 0.15 / 20 | `uv run python -m scripts.sweep4_20261122` (`docs/jx_runs/sweep4_20261122.txt`, identical on re-run) | Coinbase, HL, DefiLlama, Wikipedia, Yahoo | 2026-11-22 | measured; #303 check withdraws the batch-10 pass |
| CF1 | #296 FTMO 2-Step: 50K $300 / 100K $500 [sens] real, coin flip, dip | $71,038 / −$2,259 / −$44,881; $85,665 / −$85 / −$53,925 | `uv run python -m scripts.cfdprop_20261122` (`docs/jx_runs/cfdprop_20261122.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; rules from ftmo.com | 2026-11-23 | measured; price unverified |
| PMY1 | Malaysia-eligible portfolio (Topstep Consistency + TTP Prime + DayTraders EOD + LucidDaily list), 1 each / x5: net, per year, worst dip | $195,000, $18,006, −$13,858 / $974,999, $90,028, −$69,291 | `uv run python -m scripts.portfolio_my_20261123` (`docs/jx_runs/portfolio_my_20261123.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10; frozen inputs + verified rules | 2026-11-23 | measured; same trades on every account |
| MAN1 | Manual entry (3-min): Top One Elite ACCESS 50K $189 / $39 promo; LucidDaily $85.40 manual | $15,459 / $21,566; $48,761 | `uv run python -m scripts.manual_my_20261123` (`docs/jx_runs/manual_my_20261123.txt`, identical on re-run) | friend's NQ trades 2016-01..2026-10, 3-min delay; Top One rules from its help centre | 2026-11-23 | measured |
| FT1 | #350 / #351 / #352 / #353 / #354 walk-forward CAGR (OOS 2016-01..2026-10); #351 halves, costs ×1.5, worst DD | 11.72% / 20.72% / 0.46% / 8.75% / 1.09%; 26.94% / 14.97%, 20.20%, −22.3% (SPY −23.9%) | `uv run python -m scripts.futures_trend_20261123` (`docs/jx_runs/futures_trend_20261123.txt`, identical on re-run) | Databento GLBX ohlcv-1d continuous, 2010-06..2026-10; FRED DTB3 | 2026-11-23 | measured; fractional notional |
| FT2 | #351b whole-contract CAGR, second half: fractional 13-market / $15K / $50K / $100K / $250K | 16.15%, 9.81% / 10.00%, 3.08% / 15.19%, 7.89% / 17.06%, 10.87% / 15.94%, 9.23% | `uv run python -m scripts.futures_xsmom_small_20261123` (`docs/jx_runs/futures_xsmom_small_20261123.txt`, identical on re-run) | same; micro multipliers and costs assumed | 2026-11-23 | measured; margin not modelled |
| JLP1 | #363 hedged Jupiter JLP, CAGR on capital: Stage 1 (2026-05..10) / full / half 1 / half 2 / costs ×1.5; by year 2024 / 2025 / 2026; worst DD | 9.7% / 32.0% / 56.6% / 11.3% / 31.8%; 70.8% / 23.0% / 8.0%; −7.1% | `uv run python -m scripts.jlp_20261123` (`docs/jx_runs/jlp_20261123.txt`, identical on re-run) | DefiLlama coins (CoinGecko JLP, SOL, ETH, BTC), Hyperliquid funding | 2026-11-23 | measured; price-based hedge (tracking error included) |
| SR1 | #361 CoW: Stage 1 recipients / total / median outside top 5; 10th-ranked 2024 / 2025 / 2026 (gross) | 54 / $7,213,683 / $3,213/yr; $221,205 / $345,363 / $176,033 per yr | `uv run python -m scripts.solver_relay_20261123` (`docs/jx_runs/solver_relay_20261123.txt`, identical on re-run) | Blockscout listing of COW transfers from the Solver Payouts Safe; DefiLlama COW price | 2026-11-23 | measured |
| SR2 | #362 Across Oct 2026: priced fills / volume / spread / bps; 6th-ranked relayer; median bps fills ≤ $15K | 276,218 / $256,961,271 / $69,784 / 2.72; $8,790/yr; 3.32 bps | same command | Base + Arbitrum SpokePool FilledRelay logs (public RPCs, 0 missed); DefiLlama ETH/BTC | 2026-11-23 | measured (upper bound) |
| COWE1 | #364 CoW entrants: active A / B; median first-year net after fee A / B; share ≥ $15K; unregistered check medians (n) | 17 / 27; $129,087 / $25,509; 59% / 59%; $95,639 (7) / $48,411 (4) | `uv run python -m scripts.cow_entrants_20261123`, `uv run python -m scripts.cow_entrants_check_20261123` (`docs/jx_runs/cow_entrants_20261123.txt`, `cow_entrants_check_20261123.txt`, identical on re-run) | same data as SR1 | 2026-11-23 | measured; survivorship upper bound |
| COWG1 | #365 Stage 1: genuine 2026 entrants; 2024–25 entrants ≥ $15K in 2026; pool 2026-05..10 annualised vs 2025; top-1 share 2024/25/26; outside-top-5 win share mainnet / BNB; top-3 value share mainnet / BNB | 1; 5 of 11 (45%); $6,414,563 vs $10,637,374 (60%); 12% / 18% / 50%; 43.7% / 34.3%; 78% / 99% | `uv run python -m scripts.cow_gate_20261124`, `uv run python -m scripts.cow_gate_value_20261124` (`docs/jx_runs/cow_gate_20261124.txt`, `cow_gate_value_20261124.txt`, identical on re-run) | Blockscout payouts; CoW solver-competition API sample (Actions run 45313480778) | 2026-11-24 | measured; API window ~30 days approximate |
| COWS1 | #366 pilot: auctions received / baseline solutions; production auction endpoints answering 403; staging endpoints answering 200 (orders) | 0 / 0; 11 of 11; 11 of 11 (0–3 orders) | Actions `cow_shadow.yml` run 45329600886 (`docs/jx_runs/cow_shadow_run_45329600886.txt`); fallback job `cowauction` run 45332265118 (`docs/jx_runs/fetch_fallback_45332265118.txt`) | api.cow.fi / barn.api.cow.fi | 2026-11-24 | measured (live endpoints; a re-run reflects the endpoint state at that time) |
| COWW1 | #367: registry solvers / payout addresses; recipients examined / matched; 2026 ≥ $15K recipients by class (Established / Small / Unknown) with $/yr and share; small-team range | 89 / 112; 29 / 28; 10 $2,487,206 29% / 6 $810,935 9% / 7 $5,302,086 61%; $23,405–$385,541 | `uv run python -m scripts.cow_who_20261124` (`docs/jx_runs/cow_who_20261124.txt`, identical on re-run) | cms.cow.fi solver registry (Actions run 45344455035); Blockscout payouts | 2026-11-24 | measured; identity from named sources |
| CT1 | #370 walk-forward CAGR / worst DD / Sharpe; halves; costs ×1.5; BTC CAGR / DD; HL-listed-only hindsight config 2023–26 | 30.8% / −90.6% / 0.73; −5.2%, 80.3%; 28.5%; 18.4% / −76.7%; 0.3%, 61.2%, 58.8%, −6.9% | `uv run python -m scripts.crypto_trend_20261124` (`docs/jx_runs/crypto_trend_20261124.txt`, identical on re-run) | data.binance.vision archive (Actions run 45378975452), HL funding | 2026-11-24 | measured |
| CT2 | #382 HL-listed walk-forward CAGR / DD; years 2021–26; end value by start 2021/22/23/24/25 | 28.9% / −90.6%; +1,284%, −60.7%, −42.1%, +46.8%, +21.0%, −21.5%; ×4.39 / ×0.32 / ×0.81 / ×1.39 / ×0.95 | `uv run python -m scripts.crypto_trend_hl_20261124` (`docs/jx_runs/crypto_trend_hl_20261124.txt`, identical on re-run) | as CT1 | 2026-11-24 | measured |
| UX1 | #371 Arbitrum UniswapX Aug–Oct 2026: fills; volume / annualised; top-3 share (count); newcomer monthly shares; measured fills; volume-weighted gross spread; newcomer A / B gross per yr | 10,957; $191,936,273 / $761M; 89.0%; 9.9% / 9.7% / 5.2%; 5,051; 8.62 bps; $85,116 / $51,884 | `uv run python -m scripts.uniswapx_20261124`, `scripts.uniswapx_vol_20261124`, `scripts.uniswapx_margin_20261124` (`docs/jx_runs/uniswapx_*.txt`, identical on re-run) | Arbitrum public RPC logs + receipts (Actions runs 45379364066, 45401284013, 45406058307); DefiLlama daily/hourly prices | 2026-11-24 | measured; gross spread vs hourly mid |
| FB1 | Base flashblocks probe, free public endpoint | pending==latest+1 in 0/339 polls, 0 errors => NOT SUPPORTED | `uv run python scripts/fetch_public.py liq_flashblocks` (Actions) | docs/jx_runs/liq_flashblocks_20261124.txt |
| FB2 | Base docs: Denim 200 ms blocks 2026-11-05, Flashblocks retired | third-party (docs read via Actions) | `uv run python scripts/fetch_public.py liq_basedocs` | docs/jx_runs/fetch_public_45377543121.txt |
| UC1 | #391 HK IPO one-lot (AASTOCKS, 2024-01..2026-10): IPOs with fields; mean / median day-one; Rule A EV per yr; zero-fee EV per yr | 301; +35.6% / +8.2%; −US$277; +US$1,092 | `uv run python -m scripts.uncharted_hkipo_20261125` | docs/jx_runs/uncharted_hkipo_20261125.txt |
| UC2 | #385 short HL pre-launch perps (mapping-checked): n; mean / median; t; liquidated at 1× isolated; mean then | 27; +18.3% / +24.2%; 1.65; 11; −14.3% | `uv run python -m scripts.uncharted_hyperp_20261125` | docs/jx_runs/uncharted_hyperp_20261125.txt |
| UC3 | #389 Stage 1 HL X 15%: fills; mean per fill; t; $/yr on $15K; X 10/20/30% mean | 4,350; +2.61%; 15.45; $19,606; +0.91% / +6.24% / +13.21% | `uv run python -m scripts.uncharted_wick_20261125` | docs/jx_runs/uncharted_wick_20261125.txt |
| UC4 | #389 Stage 2: HL worst drawdown / day; sizing-fix $/yr; margin-reserved $/yr; Binance fills, mean, t, $/yr, years positive; Binance path drawdown | −$2,480 / −$2,307; $18,839; $6,423; 17,286, +1.48%, 14.98, $15,776, 6/6; −$22,260 | `uv run python -m scripts.uncharted_wick_s2_20261125` | docs/jx_runs/uncharted_wick_s2_20261125.txt |
| UC5 | #383 launch vaults: series; median first-year hedged; JLP / HLP / ZLP year 1 | 5; 32.1%; 82.6% / 86.8% / 32.1% | `uv run python -m scripts.uncharted_vaults_20261125` | docs/jx_runs/uncharted_vaults_20261125.txt |
| UC6 | #384 LST discounts (GeckoTerminal, 6 months): net per yr; #387 CCA: auctions / real / with 7-day price; median 7-day | $3; 1,152 / 16 / 8; −39.3% | `uv run python -m scripts.uncharted_lst_20261125`; `uv run python -m scripts.uncharted_cca_20261125` | docs/jx_runs/uncharted_lst_20261125.txt, uncharted_cca_20261125.txt |
| UC7 | #396 Binance perp launch short: n, mean, t; #397 cascade reversal HL: n, mean, t, positive; Binance: n, mean, t, positive | 17, +8.67%, 0.99; 26, +3.27%, 1.95, 62%; 72, +3.73%, 2.69, 62% | `uv run python -m scripts.uncharted_wave3_20261125` | docs/jx_runs/uncharted_wave3_20261125.txt (after uwave3) |
| FH1 | #407 new-listing wick bids HL X15%: fills, mean, t, $/yr; #408 1-day reversal HL: gross / cost / net per day, annualised; Binance net per day, annualised | 529, +1.48%, 2.47, $3,493; +0.070% / 0.148% / −0.076%, −42.8%; −0.077%, −55.8% | `uv run python -m scripts.five_high_20261125` | docs/jx_runs/five_high_20261125.txt |
| PR1 | Approved prop products 2016-26: ROI on fees (net / fees paid) and return on cash needed (net per yr / worst dip): LucidDaily promo, TTP Prime, DayTraders EOD, Topstep Consistency, Topstep Standard, LucidFlex, TradeDay; 4-firm portfolio | 416% / 141%; 330% / 117%; 382% / 135%; 272% / 122%; 260% / 116%; 267% / 91%; 274% / 68%; portfolio 345% on $58,311 fees, 151%/yr on $12,248 | `uv run python -m scripts.prop_roi_20261125` | docs/jx_runs/prop_roi_20261125.txt |
| NF58a | #804 odd-lot tenders 2015–26: deals; mean/deal at $50 fee (t); $/yr at $50 / $0 fee; ROI on peak / average capital | 114; +$258.5 (3.70); $2,491 / $2,973; 2% / 47% | `uv run python -m scripts.batch_nf58_20261201` | docs/jx_runs/batch_nf58_20261201.txt (re-run identical) |
| NF58b | #805 reverse-split round-up 2019–26: events; mean/event (t); win; $/yr; ROI on peak capital | 574; +$2.95 (10.51); 75%; $216 (2024–26 $324); 729% | `uv run python -m scripts.batch_nf58b_20261201` | docs/jx_runs/batch_nf58b_20261201.txt (re-run identical) |
| NF58c | #814 13E-3 cash mergers: companies; without ticker/price; priced pending deals; their median spread | 160; 111; 2; +36.7% | `uv run python -m scripts.batch_nf58b_20261201 --814` | docs/jx_runs/batch_nf58_814_20261201.txt (re-run identical) |
| G815a | Pre-IPO perp vs IPO offer at allocation: SpaceX (offer $135, xyz:SPCX close 2026-06-11); Cerebras (offer $185, xyz:CBRS close 2026-05-13) | $172.84 (+28%); ≈$289 (≈+56%) | candles from job `ugate815` (`data/public/gate815_candles.parquet`); offers third-party (Wikipedia, accessipos) | n=2, descriptive |
| S816 | #816 search best (D10/X0/W168) search t / plateau median; validate 2025 mean (t); stress mean | 4.87 / 4.21; +0.221% (0.98); −0.645% | `uv run python -m scripts.search_816_20261201` | docs/jx_runs/search_816_20261201.txt (re-run identical) |
| S817 | #817 chosen (E1/P0/no cap): search n/mean/t; validate n/mean/t; holdout n/mean/t; 2021–26 $/yr; ROI on peak | 61/+$253/3.05; 38/+$285/1.90; 14/+$231/1.26; $2,409; 2% | `uv run python -m scripts.search_817_20261201` | docs/jx_runs/search_817_20261201.txt (re-run identical) |
| L819 | #522 Binance 2022 mean per fill at hedge h 0 / 0.5 / 1.0 | −5.92% / −5.24% / −4.56% | `uv run python -m scripts.lever_819_20261201` | docs/jx_runs/lever_819_20261201.txt (re-run identical) |
| WS1 | #402 Binance 1h X8%: fills, mean, t, $/yr, worst peak-to-trough; #403 dYdX: fills, mean, t, $/yr, peak-to-trough; Aster mean, t, $/yr; #404 G2 drawdown cut / $ kept; #410 pooled fills, mean, t, $/yr | 34,813, +0.32%, 8.27, −$11,446, −$86,346; 2,076, +4.16%, 6.45, $16,529, −$5,966; +0.38%, 1.58, −$1,767; 55% / 77%; 2,378, +5.65%, 6.93, $20,557 | `uv run python -m scripts.wick_scale_20261125` | docs/jx_runs/wick_scale_20261125.txt |
| LS1 | Money needed to start, 118 monthly starts 2016-01..2025-10: deepest loss median / p25 / p10 / worst; days to first payout median; 12-month net median — LucidDaily $85.40; LucidDaily $122; Topstep Consistency | −$683 / −$1,687 / −$2,673 / −$3,758, 158 d, $3,971; −$1,054 / −$2,410 / −$3,819 / −$5,368, 158 d, $3,239; −$735 / −$1,248 / −$2,583 / −$3,520, 126 d, $1,704 | `uv run python -m scripts.lucid_start_capital_20261125` | docs/jx_runs/lucid_start_capital_20261125.txt |
| LS2 | Payouts (after split) LucidDaily $85.40 / Topstep Consistency: count 2016-26; median size; first payout median; first-12-month payouts median count and amount, share with none; first-12-month fees median | 93 / 44; $765 / $1,243; $798 / $1,002; 7 and $5,679, 26% / 3 and $3,628, 23%; $1,324 / $1,754 | `uv run python -m scripts.payout_size_20261126` | docs/jx_runs/payout_size_20261126.txt |
| DS1 | #412 Korean-premium spikes: Stage 1 HL events, mean, t; Stage 2b Binance 2020-23 events, mean, t; #413 hourly withdrawal discounts printed $/yr, events, losers (invalid NAV proxy) | 54, +2.53%, 2.10; 112, −1.20%, −1.07; $19,168, 372, 0 | `uv run python -m scripts.distinct_20261125` | docs/jx_runs/distinct_20261125.txt |
| LT1 | #414 short lottery coins: HL weeks, mean weekly, t, annualised, worst DD; Binance 2020-23 annualised | 177, −0.16%, −0.22, −28.6%, −84.3%; −31.8% | `uv run python -m scripts.lottery_20261125` | docs/jx_runs/lottery_20261125.txt |
| CF1 | #416 fade Binance funding-frequency flags: Stage 1 events, mean, t; #385 Stage 2 Binance pre-market events, mean, t | 21, −4.82%, −0.80; 17, +11.5%, 0.86 | `uv run python -m scripts.crowd_flag_20261125`; `uv run python -m scripts.prelaunch_binance_20261125` | docs/jx_runs/crowd_flag_20261125.txt, prelaunch_binance_20261125.txt |
| BV1 | Verification V: #429 Stage 2 events / verifiable on Binance spot / confirmed; #430 events / verifiable | 219 / 17 / 2 (12%); 19 / 0 | `uv run python -m scripts.verify_v_20261126` (`docs/jx_runs/verify_v_20261126.txt`, re-run identical) |
| BD1 | Batch D: #443 S2 mean net pts NQ/ES/YM/RTY, portfolio $/yr; #444 S1 NQ/ES; #445 S1 events, mean; #446 S1 / S2 mean net bp, week t; #440 alt S1 mean, t | −2.57/−1.46/−8.59/−0.68, −$2,939; −0.26/−0.40; 436, −0.355%; 3.31 (t 3.87) / −0.40 (t −0.70); −0.187%, −1.13 | `uv run python -m scripts.batch_d_20261126` (`docs/jx_runs/batch_d_20261126.txt`, re-run identical) |
| BC2 | Batch C final: #440 S1 BTC/ETH events, mean, t; #442 S1 BTC/ETH mean, t | 552 −0.15% −1.95 / 668 −0.30% −3.45; +0.05% 0.06 / +0.95% 0.98 | `uv run python -m scripts.batch_c_20261126` (`docs/jx_runs/batch_c_20261126.txt`, re-run identical) |
| BE1 | #447 Pendle PT spikes: S1 events, mean, t; S2 events, mean, t, $/yr; 8-pt variant S2 mean, t | 29, +1.19%, 3.49; 28, +0.43%, 0.75, $283; +1.52%, 3.18 | `uv run python -m scripts.batch_e_20261126` (`docs/jx_runs/batch_e_20261126.txt`, re-run identical) |
| BH1 | Batch H: #468 S1/S2 mean per timestamp, t, $/yr; #469 S1 pts; #470 S1; #471 S1 net; #472 S1 bp, t; #473 S1 excess; #474 S1/S2; #475 S2 mean, t; #476 S1; #477 S2 | 0.015% 0.33 / 0.128% 2.29, $23,866; −0.05; −0.437%; −0.162%; −2.61, −3.03; −1.568%; −0.035%/−0.022%; 0.523%, 0.84; −0.141%; −0.286% | `uv run python -m scripts.batch_h_20261126` (`docs/jx_runs/batch_h_20261126.txt`, re-run identical) |
| BH2 | #468 confirmation: unseen perps symbols, timestamps, mean, t, mean/t without best 10; Hyperliquid timestamps, mean, t | 110, 7,049, 0.071%, 1.62, 0.007%/0.19; 236, −0.108%, −0.71 | same command (`part468c`) |
| BF1 | Batch F: #448 BTC S2 mean, t; #449 BTC S1 mean; #450 S2 pooled t; #451 $/yr; #453 S2 pip (days served); #454 S2 mean, t; #455 S2 pooled mean, t, $/yr; #456 S2 pooled | +0.59%, 0.81; −0.04%; 1.99; $716; −2.45 (1,126/3,870); −0.81%, −2.35; +0.339%, 2.35, $3,193; −0.055% | `uv run python -m scripts.batch_f_20261126` (`docs/jx_runs/batch_f_20261126.txt`, re-run identical) |
| BG1 | Batch G: #458 S2 mean (n); #461 S1/S2 annualised, S2 t; #462 variant S2 mean, t, $/yr; #463 S1 excess; #466 S2 mean; #467 S2 mean | −0.85% (17); 82.5%/16.5%, 1.49; +0.872%, 2.20, $7,203; −0.99%; −0.05%; −0.05% | `uv run python -m scripts.batch_g_20261126` (`docs/jx_runs/batch_g_20261126.txt`, re-run identical) |
| AUD1 | Pre-live audit, loss limit on open P&L (corrected model): net 2016-26 closed -> real-time, coin-flip median: Topstep Consistency; LucidDaily $85.40 intraday-funded; LucidDaily EOD-funded $165.20; TTP Prime; DayTraders EOD. Topstep start money median / p25 / p10 / worst, first payout median and days, 12-month net median (share losing) | $46,492 -> $37,406, $6,384; $57,486 -> $27,301, $218; $44,558 -> $16,248, -$14,782; $50,495 -> $26,700, $3,521; $48,856 -> $33,760, -$5,937. Topstep: -$1,181 / -$1,919 / -$2,585 / -$3,475; $1,085, 132 d; $1,327 (39%) | `uv run python -m scripts.audit_pre_live_20261126` | docs/jx_runs/audit_pre_live_20261126.txt |
| AUD2 | Topstep Consistency, corrected model, execution stress: net and start worst: baseline; entry through; stop 2 ticks; 1 minute late; all three | $37,406 / -$3,475; $29,552 / -$3,573; $31,050 / -$4,466; $26,089 / -$3,458; $14,533 / -$4,160 | same | same |
| — | LS1, LS2, PR1 and every prop dollar figure before 2026-11-26 used the closed-P&L model (optimistic); superseded by AUD1; reproduce with `realtime_mll=False` | — | — | docs/AUDIT_PRE_LIVE_20261126.md |
| AUD3 | All previously approved prop products, corrected model, bot: real / coin flip — Topstep Std, Topstep Cons, TTP Prime, DayTraders EOD, LucidDaily intraday-funded, LucidDaily EOD-funded at $85.40, LucidFlex DLL ON, TradeDay $85; manual Topstep Cons; qualifying count | $35,124 / $6,205; $37,406 / $6,384; $26,700 / $3,521; $33,760 / -$5,937; $27,301 / $218; $34,124 / $5,723; $29,037 / $4,806; $18,567 / -$1,486; $29,020 / $4,540; 2 rows (Topstep Cons; LucidDaily EOD-funded at a price not on sale) | `uv run python -m scripts.audit_all_prop_20261126` | docs/jx_runs/audit_all_prop_20261126.txt |
| AUD4 | Each firm's own stated drawdown rule, bot: real / coin flip / dip / start median, p10, worst — LucidFlex DLL ON $80.50 (EOD, close-only); Topstep Consistency (real-time); LucidDaily $85.40 (EOD eval, intraday funded); LucidDaily EOD+EOD $165.20 | $40,545 / $21,522 / -$4,108 / -$708, -$2,906, -$4,108; $37,406 / $6,384 / -$3,524 / -$1,181, -$2,585, -$3,475; $30,380 / $6,110 / -$4,526 / -$1,025, -$3,519, -$4,612; $44,558 / $10,241 / -$7,269 (fails dip) | `uv run python -m scripts.audit_all_prop_20261126` | docs/jx_runs/audit_all_prop_20261126.txt |
| BJ1 | Batch J: #488 S2 mean, t; #489 S3 mean, t; #490 S2 mean, t; #491 S2 / S3 mean, $/yr; #492 S2 mean, t | +0.384%, 0.89; +5.305%, 2.31; +2.277%, 1.39; +3.228% / −1.849%, $25,643; −2.635%, −1.90 | `uv run python -m scripts.batch_j_20261126` (`docs/jx_runs/batch_j_20261126.txt`, re-run identical) |
| BK1 | Batch K: #493 S1 / S2 / S3 mean; #494 SPY S2 t, TLT S3 t; #495 S2 mean, t, $/yr; S3 mean, t | +2.416% / −0.079% / −0.176%; 0.95, 0.77; +0.784%, 1.80, $9,158; −0.934%, −2.62 | `uv run python -m scripts.batch_k_20261126` (`docs/jx_runs/batch_k_20261126.txt`, re-run identical) |
| BK2 | Batch K part 2: #496 ETH S2 mean; #497 BTC S2 mean, t; #498 S2 / S3 mean, t; #499 S2 mean, t; #500 S2 / S3 mean | −0.123%; −1.084%, −2.30; −1.780% (−2.52) / −1.261% (−1.86); +0.700%, 0.52; +0.241% / −0.456% | `uv run python -m scripts.batch_k2_20261126` (`docs/jx_runs/batch_k2_20261126.txt`, re-run identical) |
| PS2 | Prop search 2: DayTraders S2F 50K $199 real-time real / flip / dip; $342 EOD real / flip / dip; LucidDirect 50K $360.50 EOD real / dip | $46,100 / $20,996 / −$4,975; $45,718 / $17,406 / −$6,840; $38,128 / −$7,576 | `uv run python -m scripts.prop_search2_20261126` (`docs/jx_runs/prop_search2_20261126.txt`, re-run identical) |
| PS2C | Topstep Labs: 150K Static Consistency real / flip / dip; 100K Static Consistency; $3K Challenge ($49 / 10 micros = past Labs Drop #003, not on sale; current price: ledger CR1) | $74,841 / $29,508 (91%) / −$9,464; $42,491 / $17,271 / −$6,904; $15,071 / $6,988 / −$2,205 | `uv run python -m scripts.prop_search2_c2_20261126` (`docs/jx_runs/prop_search2_c2_20261126.txt`, re-run identical) |
| AUD5 | Re-run after the open-loss fix (2026-11-27; supersedes AUD1-AUD4 values). Firm's own rule, bot: real / coin flip — LucidFlex DLL ON; Topstep Cons; Topstep Std; LucidDaily $85.40 EOD eval + intraday funded; DayTraders EOD; TTP Prime. Topstep Cons start median / p10 / worst; 1-min-late; all-three stress | $40,545 / $21,522; $39,949 / $7,699; $38,034 / $7,648; $35,798 / $8,115; $40,161 / -$3,389; $27,843 / $4,554. -$932 / -$2,813 / -$3,862; $24,416; $17,136 | `uv run python -m scripts.audit_all_prop_20261126`; `uv run python -m scripts.audit_pre_live_20261126` | docs/jx_runs/audit_all_prop_20261126.txt, audit_pre_live_20261126.txt |
| AUD6 | Topstep 50K payout options, corrected model: Std no DLL; Std + $1,000 DLL (cap $4,000); Cons no DLL; Cons + DLL (cap $6,000); No-Activation $75/mo + DLL, Cons: net / coin flip | $38,034 / $7,648; $35,227 / $8,124; $39,949 / $7,699; $39,949 / $7,817; $42,496 / $7,945 | `uv run python -m scripts.audit_topstep_dll_20261127` | docs/jx_runs/audit_topstep_dll_20261127.txt |
| PS3 | Prop search 3: LucidFlex 50K ES real / flip / dip; L5 mix vs all-NQ net, cash; FFN 50K promo real / flip / dip; FFN break-even 50K/100K/150K (activation waived); DayTraders 100K/150K Static break-even | $26,480 / $14,926 / −$2,230; $163,177 vs $206,104, $9,987 vs $19,528; $24,037 / $6,122 / −$4,074; $96 / $154 / $149; $90 / $93 | `uv run python -m scripts.marketmix_corrected_20261126`, `uv run python -m scripts.prop_search3_20261126`, `uv run python -m scripts.prop_search3_e2_20261126` (re-runs identical) |
| PS3b | $3K Challenge ($49 / 10 micros = past Labs Drop #003, not on sale; current price: ledger CR1) (corrected engine) real / flip / dip, break-even; start money worst: LucidFlex ES, FFN 50K/100K/150K promo | $24,757 / $7,674 / −$1,176, $68; −$2,404, −$4,074 / −$5,340 / −$5,579 | `uv run python -m scripts.prop_search3_p2_20261126`, `uv run python -m scripts.prop_search2_c2_20261126` (engine3; re-runs identical) |
| BI1 | Batch I: #481 S2 mean, t (n); #482 S2 mean excess, t; #486 S2 mean bp, t; data: EURUSD/AUDUSD/XAUUSD days | −0.276%, −1.69 (679); −42.1%, −7.76; +7.40, 1.84; 516 / 170 / 682 | `uv run python -m scripts.batch_i_20261126` (`docs/jx_runs/batch_i_20261126.txt`, re-run identical) |
| PS3c | At Jx's prices: DayTraders 100K Static $80 real / flip / dip; 150K Static $95; FFN 50K $89 (reset $100) flip | $21,960 / $7,544 / −$4,000; $48,361 / $5,436 / −$3,090; $4,823 | `uv run python -m scripts.prop_search3_p3_20261127` (`docs/jx_runs/prop_search3_p3_20261127.txt`, re-run identical) |
| XT1 | CrossTrade bar timing vs Yahoo `MNQ=F` 1-minute (third party), 2026-11-27: connector bars (close stamp moved to open) with all four prices within 1 point at shift 0 / at shifts -2, -1, +1, +2 | 94.9% of 823 minutes (median difference 0.00) / 0.0% | `uv run python scripts/crosstrade_bar_check.py` (CrossTrade variables, NinjaTrader connected) | docs/jx_runs/crosstrade_bar_check.txt. Live rolling window, so a later run is not identical: runs minutes apart gave the same shares, with minute counts a few apart |
| XT2 | CrossTrade Sim101 bracket test, 2026-11-27: time from entry fill to stop accepted (one sample); sim realised P&L of the probe | about 1.3 s (16:14:52.167 to 16:14:53.430); -$4.50 | `scripts\crosstrade_test.ps1 -Step brackettest -Account Sim101 -Collect` | docs/jx_runs/crosstrade_bracket_test_ntlog_20261127.txt. Single live-market run; not repeatable to identical output |
| XT3 | CrossTrade nightly dry run order timing: seconds from the signal's bar close (`valid_from`, in the `key`) to the `placed` journal row, 27 Nov / 30 Nov 2026 | 3 s / 3 s | read `key` and `ts` of the `placed` rows in docs/jx_runs/crosstrade_test_journal_20261127.jsonl and _20261130.jsonl (from 1 Dec also the `order_timing` row's `latency_s`) | journals in docs/jx_runs; journal-row timestamps are whole seconds; two samples |
| XT4 | 27 Nov CrossTrade dry-run signal vs research engine (NQ Databento): valid_from; side; size; entry/stop/target CrossTrade vs research | 16:11 UTC both; sell both; 6 MNQ both; 26553.875/26619.0/26488.75 vs 26553.375/26618.75/26488.0 | generate_orders(LIVE_CONFIG) on NQ 2026-11-27 vs docs/jx_runs/crosstrade_test_journal_20261127.jsonl placed row | inline check; data bucket |
| PR1 | Prop live engine minute-by-minute replay vs cached backtest orders: days; identical; logic/price-only; no-data holidays | 150 (147 with data); 147 (100%); 0/0; 3 | `uv run python -m scripts.prop_replay_20261201 2>/dev/null \| grep -E "^Prop\|^   (identical\|price-only\|logic\|no data)\|^VERDICT"` | docs/jx_runs/prop_replay_20261201.txt (re-run identical) |
| EX1 | #529 executor replay v1 (planner design), HL 2024-02..2026-10, harsh, $15K: engine; reproduction; live with / without kill switch | $15,118; $14,350; $8,079 / $9,273 | v1 executor code was never committed (replaced by v2 the same hour); output kept in docs/jx_runs/replay_529_executor_20261201.txt | NOT reproducible: superseded design, not used for any decision |
| EX2 | #529 executor replay v2 (own exit per lot, capacity watcher, $7,500 kill): live program $/yr; deep-day both-fill effect alone; capacity alone | $8,341 (55%); −$5,668; −$0 (98.3% of reproduction) | `uv run python -m scripts.replay_529_executor_20261201` | docs/jx_runs/replay_529_executor_20261201_v2.txt |
| EX3 | #522-only executor replay (v3): engine #522 alone; reproduction; live program; worst month; largest drawdown; 2024/2025/2026 | $9,084; $9,166 (100.9%); $9,776; −$2,432; −$4,998; +$13,932 / +$11,093 / +$1,847 | `uv run python -m scripts.replay_529_executor_20261201 --v3` | docs/jx_runs/replay_529_executor_20261201_v3.txt |
| EX4 | Engine merge vs #522 alone: HL; dYdX with R12's 100-order cap (#522 one order per coin) | $15,118 vs $9,084 (60%); $14,504 vs $13,254 (91%) | `uv run python -m scripts.restate_529_522only_20261201` | docs/jx_runs/restate_529_522only_20261201.txt; deep-day #389 lots: 966, mean −0.74% (EX2 diagnostic in NOTES_NONPROP) |
| EX5 | #522-alone start risk, $15K pot, harsh: HL deepest loss median / 1-in-4 / 1-in-10 / worst; Binance same; Binance 12-month losing share; reserve | −$353 / −$1,387 / −$1,862 / −$2,699; −$11,838 / −$21,059 / −$25,256 / −$36,224; 26%; $25,256 | `uv run python -m scripts.start_risk_529_20261129 --rule522` | docs/jx_runs/start_risk_529_522only_20261201.txt (re-run identical) |
| EX6 | Cash plan with a $5K #522 pilot: set aside; combined 1-in-10 / worst; pilot 12-month losing / worst | $4,000; −$3,681 / −$6,898; 26% / −$11,580 | `uv run python -m scripts.cashplan_20261130 --rule522` | docs/jx_runs/cashplan_522only_20261201.txt (re-run identical) |
| EX7 | #522 mean net per fill by year: Binance 2020..2026; HL 2024..2026; Binance 2026 pot-weighted $ | +9.85, +13.39, −5.92 (506), +2.74, +7.46, +1.15, +0.01%; +8.67, +3.19, +3.92%; −$32,273 | `uv run python -m scripts.decompose_529_20261201` | docs/jx_runs/decompose_529_20261201.txt (re-run identical) |
| EX8 | #520 mean net per fill by year: HL 2024..2026; Binance 2020..2026 (2022 n) | +8.31, +5.04, +2.66%; +3.75, +9.15, −3.04 (507), +1.92, +7.13, +1.39, +0.78% | `uv run python -m scripts.durability_520_20261201` | docs/jx_runs/durability_520_20261201.txt (re-run identical) |
| RG1 | #522 mean per fill by regime (bull / flat / bear): Binance perps; spot 2018–19; HL | +8.40 / −1.55 / +4.49%; +12.62 / +0.97 / +6.98%; +10.80 / −0.39 / +6.78% | `uv run python -m scripts.regime_522_20261201` | docs/jx_runs/regime_522_20261201.txt (re-run identical) |
| RG2 | #522 non-bear, Binance perps 2020–24 vs 2025–26: mean per fill; fills per 1,000 eligible coin-days | +5.27% vs +0.36%; 12.2 vs 6.2 | same | same |
| RG3 | #800 (#522 without bear days), Binance perps: start risk 1-in-10 / worst; 2025–26 $; HL $/yr | −$21,355 / −$31,746; −$13,545; $7,132 | same | same |
| NF43A | NF43 executable set (hyperp listed before sale end): events; #752 cost-lock per $1,000; median | 3 (PUMP, MON, MEGA); +$706 / +$180 / +$1,451; +71% | hyperp first days from docs/jx_runs/uncharted_hyperp_20261125.txt vs sale ends (third-party) in docs/PREREG_BATCH_NF43_20261128.md; gains from docs/jx_runs/batch_nf43_20261128.txt | no new run; selection audit |
| FB1 | Fill bound, Topstep 50K Cons, orders on time: baseline; entry 1 tick through; stops 2 ticks; both (pass row); through + stops 3 ticks — net / coin-flip median; touch-only fills | $39,949 / $7,699; $31,189 / $6,549; $34,034 / $7,460; **$30,704 / $6,536 (PASS)**; $26,080 / $6,818; 7 of 2,185 (0.3%) | `uv run python -m scripts.fill_bound_20261127` | docs/jx_runs/fill_bound_20261127.txt (re-run identical) |
| CR1 | Topstep $3K Challenge re-priced at what is on sale (help.topstep.com 18466040, 2026-11-27): past Labs Drop #003 $49/10 micros/$1,000 (check); **on sale $199/50 micros/$1,000 (= Labs Undead)**; Labs Slasher $65/20 micros/$500 (target/payout assumed $3K) — real / coin flip / dip, verdict, break-even | $24,757 / $7,674 / −$1,176, QUALIFIES, $68; **−$7,904 / −$33,053 / −$17,516, fails, break-even $89**; $4,065 / −$15,680 / −$7,020, fails, break-even $20 | `uv run python -m scripts.challenge_reprice_20261127` | docs/jx_runs/challenge_reprice_20261127.txt (re-run identical) |
| ST1 | Topstep Starter Challenge ($10 + $14.50 API month), bot at 1 micro, 118 monthly starts 2016–25: P(payout); outcome split; median days; expected net | **29%** (34/118); round 2 fail 39%, round 1 expired 19%, round 1 fail 11%, round 2 expired 2%; 16 days; +$4.31 | `uv run python -m scripts.starter_challenge_20261127` | docs/jx_runs/starter_challenge_20261127.txt (re-run identical) |
| BL1 | Batch L #501–#504 (short after Binance risk-parameter announcements, excess vs BTC − 0.09%): Stage 2 2025–26 mean (t, n); Hyperliquid-listed mean (n); $/yr at $5K/event | #501 −5.67% (t −0.91, 83), HL +1.93% (69), −$12,363; #502 +12.75% (t 1.93, 27), HL +21.12% (5), $9,048; #503 no events; #504 −1.17% (t −0.55, 70), HL −0.32% (64), −$2,156 | `uv run python -m scripts.batch_l_20261127` | docs/jx_runs/batch_l_20261127.txt (re-run identical) |
| BM1 | Batch M #505–#508: Stage 2 mean (t, n), $/yr | #505 −17.28% (n 1), −$272; #506 −0.74% (t −1.31, 13; KILL S1 −0.65%), −$1,107; #507 −0.50% (t −0.56, 14; KILL S1), −$149; #508 +0.23% (t 0.16, 12), $104 | `uv run python -m scripts.batch_m_20261127` | docs/jx_runs/batch_m_20261127.txt (re-run identical) |
| BN1 | Batch N #509–#511 (#389 rule): Stage 2 mean per fill (t, fills), $/yr | #509 X5% −0.97% (t −10.0, 3,440), $9,446 (KILL at S1 +0.12%); #510 X15% +0.92% (t 0.88, 4,600), $17,552; #511 X15% +0.75% (t 0.96, 297), $595 | `uv run python -m scripts.batch_n_20261127` | docs/jx_runs/batch_n_20261127.txt (re-run identical) |
| BO1 | Batch O #512–#514: Stage 2 mean (t, n), $/yr | #512 +3.77% (t 0.76, 8; KILL S1 −2.41%), $1,698; #513 +0.39% (t 0.13, 8; KILL S1 −6.08%), $173; #514 +0.21% (t 2.11, 8, no carry), $1,795 at $1.5M | `uv run python -m scripts.batch_o_20261127` | docs/jx_runs/batch_o_20261127.txt (re-run identical) |
| BP1 | Batch P #515–#518: Stage 2 mean (t), $/yr | #515 JGB auctions −0.25 bp (week t −0.60, 649), −$826; #516 JGB month-end −0.53 bp (t −2.56; KILL S1), −$317; #517 Bund −0.18 bp (KILL S1), −$111; #518 Gilt +0.06 bp (t 0.13), $35 | `uv run --with xlrd python -m scripts.batch_p_20261127` | docs/jx_runs/batch_p_20261127.txt (re-run identical) |
| WF1 | Wick family: #389 ref, #519 asks above spikes, #520 vol-scaled bids — Stage 2 2025-01..2026-10 mean/fill (t, fills), $/yr | #389 +1.33% (t 5.67, 2,484), $14,372; #519 X15% −0.34% (KILL S1 −1.15%); **#520 +3.92% (t 6.60, 753), $6,374** | `uv run python -m scripts.wick_family_20261128` | docs/jx_runs/wick_family_20261128.txt (re-run identical) |
| WK1 | Batch WK Stage 2 2025-01..2026-10 (HL perps unless noted): #521 k2 (costs ×1.5); #522 hold +1 day; #523 HIP-3; #524 HL spot; #525 Binance | +0.28%/fill (t 2.54), $17,833 FAIL; **+3.97% (t 5.89, 776), $8,269 PASS**; −0.65%; +2.86% (t 1.92); **+2.45% (t 6.47, 3,089) confirmed** | `uv run python -m scripts.batch_wk_20261128` | docs/jx_runs/batch_wk_20261128.txt (re-run identical) |
| WK2 | Batch WK2 Stage 2 2025-01..2026-10: #526 h3 (costs ×1.5); #527 eq-risk; #528 skip BTC crash days; **#529 #389+#522 one pot**; decomposition (#389 alone / minus overlap) | $6,524; $6,625; $6,172 (worst mo −$918); **$26,680, +2.66%/fill t 10.58, worst month −$417**; $13,813 / $23,279 | `uv run python -m scripts.batch_wk2_20261128` | docs/jx_runs/batch_wk2_20261128.txt (re-run identical) |
| BW1 | Batch W Stage 2: #530 UGA−USO end-Jan→end-Apr 2017–26; #531 short UNG end-Nov→end-Mar winters 2016–25; control short UNG Apr→Oct | +2.97% (t 0.87, 10), $1,338; +13.35% (t 1.25, 10), $6,007; −3.45% (t −0.37) | `uv run python -m scripts.batch_w_20261128` | docs/jx_runs/batch_w_20261128.txt (re-run identical) |
| BX1 | Batch X Stage 2 2016–26 (#520 rule, 4σ30 clipped 1–30%, same-day exit): #532 34 US ETFs; #533 14 FX pairs (artifact) | −0.53%/fill (t −4.92, 360); +0.87% (t 19.3, 467) of which 97% spike-only bars (bad prints) | `uv run python -m scripts.batch_x_20261128` | docs/jx_runs/batch_x_20261128.txt (re-run identical) |
| BZ1 | #534 funding gaps HL/Aster/Lighter pooled (#208 rule): Stage 1 (last 3 mo); halves; fees ×1.5 H2; $/yr on $40K | 3.75%/yr (KILL < 4%); 14.60% / 4.12%; −0.61%; $3,743 | `uv run python -m scripts.batch_z_20261128` | docs/jx_runs/batch_z_20261128.txt (re-run identical) |
| NF1 | Batch NF Stage 2: #535 HL spot days 1–14 X20%; #536 Aster+dYdX perps days 1–30 X15% (Aster / dYdX); #536 top-10 share | +32.7%/fill (t 1.23, 139), $5,267 ($710 ex best day); **+1.74% (t 2.29, 1,737), $15,375** (+1.38% t 2.03 / +4.80% t 1.11); top 10 fills = 109% of P&L | `uv run python -m scripts.batch_nf_20261128` | docs/jx_runs/batch_nf_20261128.txt (re-run identical) |
| NF2 | Batch NF2 Stage 1 / Stage 2 mean per trade (t, n): #537 fade; #538 pump short; #539 crash long; #540 bleed short | −7.70% / +3.37% (Aster +6.61% t 2.84); +15.6% / +0.44%; +17.0% / +4.03%; −0.29% / **+7.18% (t 3.70, 187)** | `uv run python -m scripts.batch_nf2_20261128` | docs/jx_runs/batch_nf2_20261128.txt (re-run identical) |
| NF3 | Batch NF3 Stage 1 / Stage 2 mean excess (n): #543; #544; #545; #546 | −9.95% (19) / +3.73% (15); −13.05% (11) / +11.14% (36, t 2.14); n 2 / +5.99% (9); — / −3.35% (15) | `uv run python -m scripts.batch_nf3_20261128` | docs/jx_runs/batch_nf3_20261128.txt (re-run identical) |
| NF4 | Batch NF4 Stage 1 / Stage 2: #547 frenzy fade; #548; #549; #550; baseline random HL alt short vs BTC (3/7/14 d) 2023-24 vs 2025-26 | −0.26% / **+2.28% (t 3.17, 323)**; n2 / −1.15%; n0 / n3; −10.3% / +5.97% (t 2.02); −0.15/−0.21/−0.10% vs +0.33/+0.95/+1.99% | `uv run python -m scripts.batch_nf4_20261128` | docs/jx_runs/batch_nf4_20261128.txt (re-run identical) |
| NF5 | Batch NF5 Stage 1 / Stage 2: #552; #553; #554; #555 (short baseline 3 d / 14 d: S1 −0.15/−0.10%, S2 +0.33/+1.99%) | +2.92% / +2.11%; — / −2.91%; −7.72% / −0.94%; +3.25% / **+4.54% (t 2.49, 54)**, $3,880 | `uv run python -m scripts.batch_nf5_20261128` | docs/jx_runs/batch_nf5_20261128.txt (re-run identical) |
| NF6 | Batch NF6 Stage 1 / Stage 2: #556 BtcTurk pump; #557 Indodax pump; #558 BtcTurk frenzy; #559 Indodax frenzy | −4.90% / +1.40%; +6.25% / +2.71% (t 1.27); −2.27% / +0.74%; −0.52% / +0.47% | `uv run python -m scripts.batch_nf6_20261128` | docs/jx_runs/batch_nf6_20261128.txt (re-run identical) |
| NF7 | Batch NF7 Stage 1 / Stage 2: #560; #561; #562; #563 | −6.82% / +7.42%; −1.28% / +0.64%; +7.54% (n5) / +0.76%; n2 / −3.19% | `uv run python -m scripts.batch_nf7_20261128` | docs/jx_runs/batch_nf7_20261128.txt (re-run identical) |
| NF8 | Batch NF8 Stage 1 / Stage 2: #564 short; #565 long; #566 long; #567 long | −0.26% / −0.10%; +3.39% / +0.51%; +3.51% / +3.39% (n11); −0.90% / +2.33% | `uv run python -m scripts.batch_nf8_20261128` | docs/jx_runs/batch_nf8_20261128.txt (re-run identical) |
| NF9 | Batch NF9 Stage 1 / Stage 2 (HL hourly, 2026-04..08 / 08..11): #568; **#569**; #570; #571 | +0.20% / −0.13%; **+1.37% / +0.34% (t 2.74, 932)**; +0.54% / +0.22%; +1.25% (n5) / +1.09% (n7) | `uv run python -m scripts.batch_nf9_20261128` | docs/jx_runs/batch_nf9_20261128.txt (re-run identical) |
| NF10 | Batch NF10: #572 / #573 Stage 2; #574 post-hoc clean Binance hourly 2023-24 / 2025-26; #575 Stage 2 | −0.11% / −0.10%; +0.35% (t 5.44) / −0.32% (t −3.46); −0.05% | `uv run python -m scripts.batch_nf10_20261128` (+ post-hoc snippet output in docs/jx_runs/batch_nf10_574_posthoc_20261128.txt) | re-run identical |
| NF11 | Batch NF11 Stage 1 / Stage 2 (vs SPY): #576; #577; #578 short; #579 | −1.17% / −4.61%; −3.10% / −7.52%; +2.13% / +0.98%; +0.43% / −4.74% | `uv run python -m scripts.batch_nf11_20261128` | docs/jx_runs/batch_nf11_20261128.txt (re-run identical) |
| W2-588 | Radar week 2 #588 Ember USDC (Sui): Stage 1 / half 1 / half 2 net %/yr | 16.31 / 10.94 / 15.32 (FAIL) | `uv run python scripts/incentives_w2_20261128.py` | docs/jx_runs/incentives_w2_20261128.txt (re-run identical) |
| NF14 | Batch NF14 Stage 2 means: #590 Bluefin; #591 Apex; #593 Extended; #594 Pacifica; #595 Backpack; #596 pooled new; #597 venue discount | +2.37%; −1.72%; +0.72%; +0.15%; −1.43%; −0.72%; +0.53% (t 2.74, invalid) | `uv run python -m scripts.batch_nf14_20261128` | docs/jx_runs/batch_nf14_20261128.txt (re-run identical) |
| NF14-D | #597 Stage 2 diagnostics: flat bars share; traded ≥$100K n / mean / venue leg / HL leg | 89%; 99 / +2.29% / −0.80% / +3.23% | `uv run python -m scripts.batch_nf14_diag_20261128` | docs/jx_runs/batch_nf14_diag_20261128.txt |
| NF16 | Batch NF16 Stage 2 means: #603 dup-book; #604 stable dip; #605 GRVT; #608 Hibachi; #609 pooled new | +1.83% (t 5.24, invalid); +1.12% (Stage 1 KILL −0.36%); −1.43%; +0.91%; −4.17% | `uv run python -m scripts.batch_nf16_20261128` | docs/jx_runs/batch_nf16_20261128.txt (re-run identical) |
| NF16-D | #603 diagnostics: as registered → one-hour delayed entry mean (n 56); next-hour gap median | +2.01% → +0.08% (t 0.16); −0.23% | `uv run python -m scripts.batch_nf16_diag_20261128` | docs/jx_runs/batch_nf16_diag_20261128.txt (re-run identical) |
| NF15 | Batch NF15 Stage 1 / Stage 2 means: #598 Backpack; #599 Extended; #600 Pacifica; #601 Apex; #602 local hedged | +1.62% / −0.02%; +0.52% / +0.01%; +0.04% / −0.53%; +0.88% / −0.10%; +1.12% (n 3) / −0.41% (n 5) | `uv run python -m scripts.batch_nf15_20261128` | docs/jx_runs/batch_nf15_20261128.txt (re-run identical) |
| NF18 | Batch NF18 #614 pre-IPO gap Stage 2: n / mean (t) / median signal gap | 113 / −0.34% (t −4.89) / −5.38% | `uv run python -m scripts.batch_nf18_20261128` | docs/jx_runs/batch_nf18_20261128.txt (re-run identical) |
| NF19 | Batch NF19 Stage 2 means: #619; #620; #621; #622 | no trades (Stage 1 n 11); −0.23% (Stage 1 KILL −0.28%); +0.05%; −0.18% (t −6.58) | `uv run python -m scripts.batch_nf19_20261128` | docs/jx_runs/batch_nf19_20261128.txt (re-run identical) |
| NF22 | Batch NF22 Stage 2 weekly means: #631 reversal; #632 momentum; #633 volume shock; #634 dormant awakening | −2.94%; −3.90% (Stage 1 KILL); +1.71% (n 10); −5.34% | `uv run python -m scripts.batch_nf22_20261128` | docs/jx_runs/batch_nf22_20261128.txt (re-run identical) |
| NF23 | Batch NF23: #636 Paradex wick bids Stage 2 n / mean (t) / $/yr / stress mean; #638 Paradex #569 Stage 2 mean | 69 / +5.25% (t 4.87) / $1,581 / +5.18%; −0.20% | `uv run python -m scripts.batch_nf23_20261128` | docs/jx_runs/batch_nf23_20261128.txt (re-run identical) |
| NF23-D | #636 diagnostics: median low-hour USD volume; share < $1,500; executable subset n / mean; HL-also-fell n / mean | $531; 61%; 27 / +5.72%; 32 / +3.50% | `uv run python -m scripts.batch_nf23_diag_20261128` | docs/jx_runs/batch_nf23_diag_20261128.txt (re-run identical) |
| NF17 | Batch NF17 Stage 2: #611 n / mean (t); #613 n / mean; #612 n / mean | 131 / +1.67% (t 12.09, invalid); 323 / +0.04%; 9 / +0.44% | `uv run python -m scripts.batch_nf17_20261128` | docs/jx_runs/batch_nf17_20261128.txt (re-run identical) |
| NF17-D | #611 one-hour-delayed entry Stage 2: n / mean (t); median gap h → h+1 | 122 / −0.07% (t −0.57); 2.11% → 0.57% | `uv run python -m scripts.batch_nf17_diag_20261128` | docs/jx_runs/batch_nf17_diag_20261128.txt (re-run identical) |
| NF24 | Batch NF24 Stage 1 / Stage 2 means: #639; #640; #641; #642 | −0.07% / +0.46%; −0.17% / −0.95%; −0.15% / −0.46%; +0.10% / −0.05% | `uv run python -m scripts.batch_nf24_20261128` | docs/jx_runs/batch_nf24_20261128.txt (re-run identical) |
| NF26 | Batch NF26 Stage 2: #647; #649 n / mean (t); #650 | +0.04%; 31 / +0.43% (t 2.77); +0.16% | `uv run python -m scripts.batch_nf26_20261128` | docs/jx_runs/batch_nf26_20261128.txt (re-run identical) |
| NF26-D | #649 entry delayed 1h / 2h: Stage 2 mean; top-market share of return | −0.02% / −0.11%; 238% | `uv run python -m scripts.batch_nf26_diag_20261128` | docs/jx_runs/batch_nf26_diag_20261128.txt (re-run identical) |
| NF25 | Hyperliquid points-period volume (live perps) 2023-11..2024-05 / ..2024-11-29; airdrop $ per $1M volume | $162B / $419B; ~$7,400 / ~$2,900 | `uv run python -m scripts.batch_nf25_20261128` | docs/jx_runs/batch_nf25_20261128.txt (re-run identical) |
| NF27 | Batch NF27 Stage 2 mean net / funding / price leg: #651; #652; #653; #654 | −0.09% / +0.34% / −0.25%; −0.12% / +0.60% / −0.54%; −0.44% / +0.34% / −0.61%; −0.24% / +0.36% / −0.43% | `uv run python -m scripts.batch_nf27_20261128` | docs/jx_runs/batch_nf27_20261128.txt (re-run identical) |
| NF20 | Batch NF20 Stage 2 monthly means: #623; #625; #626; #624 Stage 1 per 90-day hold | +2.49%; +3.95%; +4.12% (t 1.77); +49.5% (t 3.02, n 57; Stage 2 n 1) | `uv run python -m scripts.batch_nf20_20261128` | docs/jx_runs/batch_nf20_20261128.txt (re-run identical) |
| NF21 | Batch NF21 Stage 2 monthly means: #627 momentum; #628; #629; #630 | +6.93% (t 1.77; +6.38% without best 3); −8.94%; +1.67%; −1.47% | `uv run python -m scripts.batch_nf21_20261128` | docs/jx_runs/batch_nf21_20261128.txt (re-run identical) |
| NF21-D | #627 diagnostics: placebo percentile; price-only Stage 2 mean (t); top-3 subnet share; 6-wk / 8-wk lookback Stage 2 | 96th; +3.40% (t 0.95); 87%; +11.43% (t 4.24) / +8.65% (t 2.74) | `uv run python -m scripts.batch_nf21_diag_20261128` | docs/jx_runs/batch_nf21_diag_20261128.txt (re-run identical) |
| NF32 | #627 rule elsewhere, Stage 2 monthly mean / placebo mean / percentile: #668 HL spot; #669 HL perps | −11.69% / −13.86% / 96th; −2.28% / −1.15% / 22nd | `uv run python -m scripts.batch_nf32_20261128` | docs/jx_runs/batch_nf32_20261128.txt (re-run identical) |
| NF30 | Virtuals agent pools: with candles; median daily volume ≥ 20K; #663 Stage 2 n / mean | 647; 2; 10 / −25.94% (t −4.83) | `uv run python -m scripts.batch_nf30_20261128` | docs/jx_runs/batch_nf30_20261128.txt (re-run identical) |
| D1 | #529 rule on Binance 2020-01..2023-05: pooled mean / t / $/yr; 2022 mean; bear-regime mean | +4.87% / 26.2 / $31,461; +0.85% (t 2.56); +3.34% | `uv run python -m scripts.batch_d1_20261128` | docs/jx_runs/batch_d1_20261128.txt (re-run identical) |
| NF21-Y | #627 yield model vs on-chain dividends (12 subnets × 5 dates): median ratio; share within 0.5–2 | 0.87; 95% (GATE PASSED) | `uv run python -m scripts.batch_nf21_yield_20261128` | docs/jx_runs/batch_nf21_yield_20261128.txt (re-run identical) |
| NF33 | Hourly wick bids Stage 2 mean: #674 HL same-hour; #675 HL +4h; #676 Paradex (delayed); #677 thin venues | −0.23%; +0.01% (Stage 1 +0.60%); +0.90% (delayed −0.14%, invalid); −0.09% | `uv run python -m scripts.batch_nf33_20261128` | docs/jx_runs/batch_nf33_20261128.txt (re-run identical) |
| D2 | Prop at sale prices (real 2016–26): LucidFlex list / 50% / 70%; TTP Prime coin flip list / 50% off | $40,545 / $42,799 / $43,700; $4,554 / $6,980 (qualifies) | `uv run python -m scripts.batch_d2_20261128` | docs/jx_runs/batch_d2_20261128.txt (re-run identical) |
| D3 | Binance 2020-01..2023-05: #536 pooled mean / t / 2022; #569 pooled mean / 2022 / flat regime | +2.62% / 4.68 / +0.47%; +1.36% / −0.30% / −0.18% | `uv run python -m scripts.batch_d3_20261128` | docs/jx_runs/batch_d3_20261128.txt (re-run identical) |
| NF34 | Binance new listings first 72h hourly bids, Stage 2: #682 (+4h) n / mean / t; #683 (same hour) | 67 / +2.49% / 2.89; 82 / +0.84% / 2.65 | `uv run python -m scripts.batch_nf34_20261128` | docs/jx_runs/batch_nf34_20261128.txt (re-run identical) |
| NF35 | #529 on other venues: printed Stage 2 $/yr sum; HL-confirmed fill means Aster / Extended / Backpack / Pacifica; dYdX HL-confirmed mean | $129,927; +1.51% / +1.43% / +1.11% / +1.46%; +0.00% | `uv run python -m scripts.batch_nf35_20261128` + `batch_nf35_diag_20261128` | docs/jx_runs/batch_nf35_*.txt (re-run identical) |
| D4 | Binance spot 2018–19: #529 pooled mean / t / 2018 / 2019 / bear; #536 flat-regime mean | +4.52% / 19.9 / +5.61% / +2.93% / +3.68%; −0.18% | `uv run python -m scripts.batch_d4_20261128` | docs/jx_runs/batch_d4_20261128.txt (re-run identical) |
| NF36 | Crowded funding directional, Stage 2 mean / funding received: #699; #700; #701 (placebo); #702 | −0.60% / +3.50%; −0.27% / +4.57%; −0.54% (placebo +0.25%); −0.30% / +2.28% | `uv run python -m scripts.batch_nf36_20261128` | docs/jx_runs/batch_nf36_20261128.txt (re-run identical) |
| D5 | #529 on Luno MYR 2019–26: mean / t / fills; capacity estimate (current volume) | +5.47% / 23.2 / 2,171; ~$1,322/yr | `uv run python -m scripts.batch_d5_20261128` | docs/jx_runs/batch_d5_20261128.txt (re-run identical) |
| D6 | #529 on unseen 2018–23 (Binance): mean $/month; worst month; losing months; max drawdown | $3,003; −$1,523; 5%; −$1,523 | `uv run python -m scripts.batch_d6_20261128` | docs/jx_runs/batch_d6_20261128.txt (re-run identical) |
| R1 | #529 fill/cost robustness: base vs S5 (2% through + costs ×3) mean/fill and $/yr — Binance spot 2018–19; Binance perps 2020-01..2023-05; HL 2023-06..2026-10 | +4.52% $42,396 → +3.60% $26,712; +4.87% $31,483 → +3.93% $18,463; +4.56% $29,908 → +3.84% $16,415 | `uv run python -m scripts.batch_r1_20261128` | docs/jx_runs/batch_r1_20261128.txt (re-run identical) |
| NF38 | Stop-run reversal Stage 2 mean: #706 Binance; #707 HL; #708 short (placebo); #709 deep | −0.63%; −0.86%; −0.36% (−0.38%); −1.08% | `uv run python -m scripts.batch_nf38_20261128` | docs/jx_runs/batch_nf38_20261128.txt (re-run identical) |
| D7 | Majors dip ladder Stage 2 mean: fixed list same/next close vs point-in-time same/next/+3; PIT worst month (same close) | +1.20% / +1.77% vs +0.06% / +0.09% / −0.04%; −$7,465 | `uv run python -m scripts.batch_d7_20261128` + `batch_d7_pit_20261128` | docs/jx_runs/batch_d7_*.txt (re-run identical) |
| OS1 | #822 P-own on Lucid (5 own strategies, one per account, anti-hedge on), 2021-01..2026-10: net, $/yr, cash on hand; holdout 2024-01..2026-10 $/yr | $74,660, $12,821/yr, $2,642; $8,599/yr | `uv run python -m scripts.own_portfolio_822_20261201 --exclude ote_retracement` | docs/jx_runs/own_portfolio_822_gate_20261201.txt (registered 6-strategy run docs/jx_runs/own_portfolio_822_20261201.txt re-run identical)  **SUPERSEDED 2026-12-01: LucidFlex 40% evaluation consistency was missing; see OS5, PL3** |
| OS2 | #822 comparison, same window, Lucid: 5 × friend's strategy (B-5) net $/yr and cash on hand; friend + 5 own (P-mix) | $29,282/yr, $6,410; $17,655/yr, $2,883 | same | same  **SUPERSEDED 2026-12-01: LucidFlex 40% evaluation consistency was missing; see OS5, PL3** |
| OS3 | #822 executable replay (80 random days each, 5-min steps, closed bars only): identical days | silver_bullet, turtle_soup, ob_retest, breaker_retest, sfp_reversal 100%; ote_retracement 21% (removed) | `uv run python -m scripts.replay_822_20261201` | docs/jx_runs/replay_822_20261201.txt |
| OS4 | #822 robustness (6-strategy P-own, Lucid, 2021-26): entries 1 / 3 min late $/yr; coin-flip portfolio median $/yr (share positive); years 2021–26 | $17,007 / $18,016; $29,817 (100%); +$21.6K, +$20.1K, +$13.8K, +$16.2K, +$9.4K, +$16.0K | `uv run python -m scripts.own_portfolio_822_robust_20261201` | docs/jx_runs/own_portfolio_822_robust_20261201.txt  **SUPERSEDED 2026-12-01: LucidFlex 40% evaluation consistency was missing; see OS5, PL3** |
| PL1 | Account plans after #822, 2021-01..2026-10 $/yr and cash on hand (holdout 2024–26 $/yr): A Topstep 1×friend; B +Lucid 5 own; C Topstep 3×friend + Lucid 5 own; D Topstep 5×friend + Lucid 5 own; E Topstep 5 + Lucid 5 all friend | A $6,149 / $2,143 ($7,317); B $17,569 / $2,465 ($13,215); C $27,395 / $3,551 ($24,233); D $37,221 / $5,250 ($35,251); E $60,026 / $10,960 ($69,054). Excludes CrossTrade $49/mo and TopstepX API $14.50/mo | `uv run python -m scripts.plan_822_20261201` | docs/jx_runs/plan_822_20261201.txt  **SUPERSEDED 2026-12-01: LucidFlex 40% evaluation consistency was missing; see OS5, PL3** |
| NF58T | #814 / #810 on Tiingo delisted prices: scored deals; Stage 1 completion and median (#814); $/yr and ROI on peak (#810) | #814 15 scored, completion 33%, median +$76 → KILL; #810 7 scored, $271/yr, 5%/yr → FAIL | `uv run python -m scripts.batch_nf58b_20261201 --814` / `--810` | docs/jx_runs/batch_nf58_81[04]_tiingo_20261201.txt (re-run identical) |
| PL2 | #822 plans, start-month risk (118 monthly starts 2016-01..2025-10; 2016–20 in-sample for the own-strategy selection): deepest dip median / 1 in 10 / worst; 12-month net median, share losing | A −$2,143 / −$2,428 / −$3,297, $1,822, 36%; B −$2,465 / −$2,894 / −$4,111, $10,773, 14%; D −$5,005 / −$7,550 / −$10,068, $16,727, 21% | `uv run python -m scripts.plan_822_starts_20261201` | docs/jx_runs/plan_822_starts_20261201.txt (re-run identical)  **SUPERSEDED 2026-12-01: LucidFlex 40% evaluation consistency was missing; see OS5, PL3** |
| OS5 | #822 corrected (LucidFlex 40% eval consistency, addendum C): strategies selected on SEARCH; P-own 2021–26 $/yr, cash; verdict. With 50% add-on: selected, P-own $/yr (holdout), net per $ cash vs B-5 | 2 selected (ob_retest, breaker_retest), $4,482/yr, $2,764 → **FAIL**; add-on: 5 selected, $10,776/yr ($6,317), 18.8 vs 26.6 → **FAIL**. Friend's LucidFlex figures unchanged (its days never exceed 40%) | `uv run python -m scripts.own_portfolio_822_20261201 --exclude ote_retracement --lucid-cons 0.40` (and `0.50`) | docs/jx_runs/own_portfolio_822_cons40_20261201.txt, _cons50_ |
| PL3 | Plans with the corrected Lucid rule (information; #822 failed): A / B / D $/yr 2021–26 and cash; start risk B, D worst dip | A $6,149 / $2,143; B $12,107 / $3,172; D $31,758 / $6,677; worst dip B −$5,950, D −$12,614. E (all friend) unchanged $60,026 / $10,960 | `uv run python -m scripts.plan_822_20261201 --lucid-cons 0.40`; `plan_822_starts_20261201 --lucid-cons 0.40` | docs/jx_runs/plan_822_cons40_20261201.txt, plan_822_starts_cons40_20261201.txt |
| DT823 | #823 own strategies at DayTraders 150K/100K Static: strategies selected; coin-flip medians on SEARCH | none selected; all negative (−$67 to −$5,215) → FAIL | `uv run python -m scripts.own_dt_823_20261201` | docs/jx_runs/own_dt_823_20261201.txt (re-run identical) |
| TG824 | #824 own setups 0.75/1.0/1.25R at LucidFlex (40% rule): kept on SEARCH; P-own $/yr; observation 1.0R real by window (silver_bullet, ob_retest, breaker_retest) | turtle_soup 1.0R only, $2,394/yr → FAIL; $15.4K/$18.8K/$22.1K, $13.8K/$11.0K/$20.9K, $5.3K/$22.1K/$30.3K (data-selected, forward-only #825) | `uv run python -m scripts.own_targets_824_20261201` | docs/jx_runs/own_targets_824_20261201.txt (re-run identical) |
| ZE826 | #826 zero-edge trades (friend's 2,185 trade dates, win prob 1/(1+k)), median 2016–26 net and best k: LucidFlex 40% / add-on / Topstep Consistency / LucidDaily | k 1.25 $29,423 / k 1.5 $31,768 / k 1.5–2.0 $29,649 / k 1.5 $32,314 (≈ $2.7–3.0K/yr per account, 98–100% positive) | `uv run python -m scripts.zero_edge_826_20261201` | docs/jx_runs/zero_edge_826_20261201.txt (re-run identical) |
| ZE826b | #826 addendum A: zero-edge $/yr per account at 51 / 101 / 151 / 202 trades a year (LucidFlex 40% k 1.25; LucidDaily k 1.5; Topstep k 1.75) | $532 / $1,170 / $1,923 / $2,717; $547 / $1,445 / $2,069 / $2,984; $378 / $1,260 / $2,243 / $2,882 | `uv run python -m scripts.zero_edge_826b_20261201` | docs/jx_runs/zero_edge_826b_20261201.txt (re-run identical) |
| NF40S2 | NF40 Stage 2, sessions 11-28 / 11-30, non-BTC/ETH 60 s maker net: Lighter; Paradex; Extended; Pacifica | +1.02 / −0.74 bps; −9.28 / −0.68; −0.76 / −2.83; −2.74 / −2.37 → FAIL all | `uv run python -m scripts.batch_nf40_20261128 --s2` | docs/jx_runs/batch_nf40s2_interim2_20261201.txt |
| ZE826c | #826 addendum B: zero-edge $/yr per account at $15/30/50/80/110 commission per trade (LucidFlex 40% k1.25; LucidDaily k1.5; Topstep k1.75) | $3,441/2,839/2,264/1,627/58; $3,689/3,224/2,239/1,537/50; $3,666/3,043/2,499/1,610/509 | `uv run python -m scripts.zero_edge_826c_20261201` | docs/jx_runs/zero_edge_826c_20261201.txt (re-run identical) |
| SO828 | #828 3 Lucid session ORB accounts (ASIA 30m, LONDON 30m, NY 15m, 1.25R, 40% rule): 2021–26 $/yr and cash; holdout $/yr; full 2016–26 $/yr; coin-flip portfolio $/yr; start worst dip; replay identical | $10,502 / $2,324; $6,824; $6,458; $8,638 (100% positive); −$4,487; 180/180 days | `uv run python -m scripts.session_orb_828_20261201`; `..._robust_20261201`; `replay_828_20261201 ASIA:30:1.25 LONDON:30:1.25 NY:15:1.25` | docs/jx_runs/session_orb_828_*.txt, replay_828_20261201.txt (re-run identical) |
| P5 | #829 5 Lucid own accounts (NQ ASIA 30m, LONDON 30m, NY 15m; ES NY 15m, LONDON 30m; 1.25R; 40% rule): 2021–26 $/yr, cash; holdout $/yr; full $/yr; late 1/3 min $/yr; coin-flip $/yr; start worst dip; 12-month median | $14,951, $2,885; $14,875; $11,218; $9,331 / $9,274; $13,006 (100%); −$3,046; $9,312 | `uv run python -m scripts.es_session_orb_829_20261201`; `p5_robust_829_20261201`; `replay_828_20261201 --es NY:15:1.25 LONDON:30:1.25` | docs/jx_runs/es_session_orb_829_20261201.txt, p5_robust_829_20261201.txt, replay_829_20261201.txt (re-run identical) |
| ST830 | #830 Lucid 5 accounts × 2 session streams: 2021–26 $/yr, cash; holdout $/yr; coin-flip $/yr; vs P5 | $24,723, $3,930; $25,855; $24,415; P5 $14,951 / $2,885 | `uv run python -m scripts.stacking_830_20261201` | docs/jx_runs/stacking_830_20261201.txt (re-run identical)  **SUPERSEDED 2026-12-01: day-merge artifact; see ST830c** |
| ST830r | #830 robustness: late 1/3 min $/yr; full 2016–26 $/yr; start worst dip; 12-month median, share losing | $13,670 / $13,044; $18,192; −$4,644; $13,846, 5% | `uv run python -m scripts.stacking_830_robust_20261201` | docs/jx_runs/stacking_830_robust_20261201.txt (re-run identical)  **SUPERSEDED 2026-12-01: day-merge artifact; see ST830c** |
| ST830c | #830/#831 corrected (stop after first loss of the day): stacked 2 streams $/yr, cash, holdout; 3 streams $/yr, cash | $10,419, $6,394, $10,596 → FAIL; $5,819, $13,682 → FAIL | `uv run python -m scripts.stacking_830_20261201`; `stacking_831_20261201` | docs/jx_runs/stacking_830_corrected_20261201.txt, stacking_831_corrected_20261201.txt |
| SP832 | #832 stream pool top-5 by SEARCH (RTY NY 30, ES NY 15, YM NY 15, ES LON 30, YM ASIA 30): 2021–26 $/yr, cash; holdout | $9,257, $2,403; $9,799 → FAIL | `uv run python -m scripts.stream_pool_832_20261201` | docs/jx_runs/stream_pool_832_20261201.txt (re-run identical) |
| UXB6 | #371 Stage 6 UniswapX bench, 48 h: orders; budget share vs Kyber; latency p50/p95; verdict | 189; 70.9% vs 66.1%; 227 / 271 ms; FAST, NOT BETTER | `.github/workflows/uniswapx_bench.yml` (tools/uniswapx_bench) | data/uniswapx_bench/uniswapx_bench_summary.txt |
| PL4 | Plans after #829 (anti-hedge across all; friend's Topstep trades skipped 865 against own NY streams): Lucid 5 own; + Topstep 1 / 3 / 5 friend — 2021–26 $/yr, cash; holdout; worst start dip | $15,470, $2,804, $14,780, −$3,046; $17,653, $2,620, $18,775, −$3,440; $22,020, $4,112, $26,766, −$4,596; $26,386, $6,280, $34,757, −$6,866 | `uv run python -m scripts.plan_829_20261201` | docs/jx_runs/plan_829_20261201.txt |
| PL5 | #834 no-NY own (Lucid 3) + Topstep n friend, n=1/3/5: $/yr, holdout, worst start dip | $12,500 / $11,436 / −$4,214; $24,797 / $26,070 / −$9,918; $37,094 / $40,704 / −$15,622 | `uv run python -m scripts.plan_834_20261201` | docs/jx_runs/plan_834_20261201.txt |
| LD835 | #835 5 LucidDaily accounts (#829 streams at 1.5R): 2021–26 $/yr, cash; holdout; with #829 (10 accounts) $/yr, holdout, cash | $12,693, $5,466; $10,649; $27,645, $25,524, $6,471 | `uv run python -m scripts.luciddaily_835_20261201`; replay `replay_828_20261201 ASIA:30:1.5 LONDON:30:1.5 NY:15:1.5` and `--es NY:15:1.5 LONDON:30:1.5` | docs/jx_runs/luciddaily_835_20261201.txt, replay_835_*.txt (re-run identical) |
| DT836 | #836 #829 streams on DayTraders EOD 50K, 5 accounts: $/yr at $199 real-time / $199 EOD / $99 real-time / $99 EOD | $1,533 / $7,085 / $8,093 / $11,652 | `uv run python -m scripts.dt_eod_836_20261201` | docs/jx_runs/dt_eod_836_20261201.txt |
| ZE826d | #826 addendum C: zero-edge $/yr per account at risk $500/700/900/1,100: LucidFlex 40% k1.25; Topstep k1.75 | $600/1,332/2,839/2,681; $756/1,774/3,043/3,332 | `uv run python -m scripts.zero_edge_826d_20261201` | docs/jx_runs/zero_edge_826d_20261201.txt (re-run identical) |
| DT836b | #836 DayTraders EOD 50K price sweep (real-time, 5 accounts): $/yr at $99/119/139/159/179; highest passing | $8,093 / 6,781 / 5,469 / 4,157 / 2,845; $99 | `uv run python -m scripts.dt_eod_836b_20261201` | docs/jx_runs/dt_eod_836b_20261201.txt |
| P5R | #829 P5 under Lucid rule changes: base / $120 / $160 / 30% consistency / cap $1,500 / all three: $/yr | $14,951 / $12,106 / $9,248 / $10,997 / $12,894 / $4,166 | `uv run python -m scripts.p5_rules_829_20261201` | docs/jx_runs/p5_rules_829_20261201.txt (re-run identical) |
| TTP837 | #837 #829 streams on TTP Prime 50K $99, 5 accounts: real-time / EOD-only $/yr, holdout | $4,176 / $12,104; $2,840 / $14,146 | `uv run python -m scripts.ttp_837_20261201` | docs/jx_runs/ttp_837_20261201.txt |
| P5T | #829 P5 with "through" entry fills: 2021–26 $/yr, holdout, cash | $13,001; $12,326; $3,605 (touch: $14,951 / $14,875 / $2,885) | `uv run python -m scripts.p5_through_829_20261201` | docs/jx_runs/p5_through_829_20261201.txt |
| OAD838 | #838 one trade a day from two streams per account: touch / through $/yr; holdout; cash | $15,276 / $14,228; $15,573; $4,406 → FAIL (bar $17,194) | `uv run python -m scripts.one_a_day_838_20261201` | docs/jx_runs/one_a_day_838_20261201.txt |
| TTP837b | #837 TTP Prime on verified close-only drawdown ($99, reset $79): 5 streams $/yr, holdout, cash; 4 streams no ASIA; friend's strategy 1 account real / coin flip / dip | $13,223, $15,271, $3,230; $10,689, $13,965, $2,688; $50,495 / $18,512 (98%) / −$4,920 | `uv run python -m scripts.ttp_837b_20261201` | docs/jx_runs/ttp_837b_20261201.txt |
| RS839 | #839b Lucid 5 accounts + 5 reserve evaluations (#829 streams): touch 2021–26 $/yr, holdout; through 2021–26, holdout; cash; validation (pieces vs plain) | $19,190, $17,826; $17,550, $17,719; ~$3.1–3.9K; $87,068 = $87,068 | `uv run python -m scripts.reserve_839_20261201` | docs/jx_runs/reserve_839b_20261201.txt (re-run identical) |
| RS840 | #840 Topstep reserve Combine, friend's strategy, 1 account: 2021–26 no reserve / with reserve $/yr; holdout; validation pieces vs plain | $6,149 / $6,376; $7,317 / $8,022; $34,442 vs $35,806 (3.8%) → FAIL | `uv run python -m scripts.reserve_840_20261201` | docs/jx_runs/reserve_840_20261201.txt (re-run identical) |
| OS841 | #841 #829 streams, 5 accounts per product, real-time model: DT S2F 50K $199 / $342 $/yr, holdout, cash; TTP Instant $299; FTMO Growth / Pro; Blueberry Ascent | $9,989, $11,009, $4,975 PASS / $5,814, $5,695, $8,550; $10,390, $10,606, $6,578; $861 / $3,132; $216 | `uv run python -m scripts.own_streams_841_20261201` | docs/jx_runs/own_streams_841_20261201.txt (re-run identical) |
| OS841b | #841 info: price grid, 5 accounts real-time, S2F $149/$199/$249/$299/$342; TTP Instant same prices ($/yr) | S2F $11,449 / $9,989 / $8,529 / $7,070 / $5,814; TTP Instant $15,644 / $13,893 / $12,141 / $10,390 / $8,883 | `uv run python -m scripts.own_streams_841b_20261201` | docs/jx_runs/own_streams_841b_20261201.txt |
| LS842 | #842 LucidFlex 50K funded scaling plan (Lucid page 12945808), before → corrected: #829 P5 touch / through $/yr; #839b touch / through; friend's strategy 1 LucidFlex 50K 2016–26 / 2021–26 $/yr | $14,951 → $14,943; $13,001 → $13,005; $19,190 → $19,175; $17,550 → $18,224 (all within 5%); friend $3,925 → $3,628 (−7.6%), $5,856 → $5,315 (−9.2%) → **every earlier figure of the friend's strategy on LucidFlex (PB1, PJ1, OS2, PL1, PL3, Plan E, M300) is about 8–9% too high; superseded by this correction** | `uv run python -m scripts.lucid_scaling_842_20261201` | docs/jx_runs/lucid_scaling_842_20261201.txt (re-run identical) |
| LL843 | #843 Lucid move-to-live model (variant A, judged): #829 P5 touch / through 2021–26 $/yr, holdout, cash; #839b touch / through; variant B (decline live) | $13,259 / $12,237; holdout $13,096 / $11,141; cash $3,567 / $4,888; #839b $15,342 / $14,874 (holdout $15,122 / $15,460; 1.16× / 1.22× no reserve); B: P5 $13,497 / $11,434, #839b $14,593 / $13,778 → **supersedes P5 ($14,951 / $13,001) and RS839 ($19,190 / $17,550) headlines** | `uv run python -m scripts.lucid_live_843_20261201` | docs/jx_runs/lucid_live_843_20261201.txt (re-run identical) |
| LL843F | #843 addendum A: friend's strategy on 5 LucidFlex 50K (Plan E's Lucid half), #842 ladder: no event / A move live / B decline, 2021–26 $/yr (holdout), cash | $26,577 ($31,980); **$31,119 ($34,721)**, cash $6,812; $26,440 ($32,916). A vs old OS2 share $29,282: +6.3% (Plan E's Lucid half stands; live accounts keep earning for a strategy with an edge) | `uv run python -m scripts.lucid_live_843_20261201 --friend` | docs/jx_runs/lucid_live_843_friend_20261201.txt (re-run identical) |
| PT844 | #844 payout threshold X = $500 / $1,000 / $1,500 / $2,000, touch, $/yr: SEARCH; JUDGED (through JUDGED) | SEARCH $5,891 / $5,801 / $4,915 / $5,041; JUDGED $13,259 / $13,728 / $13,683 / $14,603 (through $12,237 / $12,561 / $12,871 / $12,249) → FAIL (SEARCH picks $500) | `uv run python -m scripts.payout_threshold_844_20261201` | docs/jx_runs/payout_threshold_844_20261201.txt (re-run identical) |
| NN845 | #845 no-NY own plans under #843 (touch; through): A 3 accounts; B 5 with copies; C 5 other lengths — JUDGED $/yr, HOLDOUT | A $6,463, $4,118 ($3,653); B $12,128, $6,270 ($7,865); C $9,007, $4,766 ($7,670) → FAIL (B holdout < $7K). Overlap: NQ NY 38%, ES NY 31% of trades opposite a friend trade; ASIA/LONDON 0% | `uv run python -m scripts.no_ny_845_20261201`; `uv run python -m scripts.overlap_845_20261201` | docs/jx_runs/no_ny_845_20261201.txt (re-run identical), overlap_845_20261201.txt |
| NF846 | #846 NY streams closed on an opposite friend fill, #843 model: touch JUDGED / HOLDOUT $/yr; through | $13,497 / $10,641; $10,856 / $8,064 → FAIL (holdout −18.7%) | `uv run python -m scripts.ny_flatten_846_20261201` | docs/jx_runs/ny_flatten_846_20261201.txt (re-run identical) |
| TTP837c | #837 addendum B: TTP Prime 50K payout cap $2,000 (accounts bought from 2 Dec 2026): 5 streams JUDGED / HOLDOUT $/yr, cash; 4 streams; friend 1 account 2016–26 | $14,008 / $17,776, $3,230; $11,775 / $16,470; $48,141 (coin flip $18,125, 98%) → #837 still passes (TTP837b within 6%, higher: smaller payouts leave more buffer) | `uv run python -m scripts.ttp_837b_20261201 --cap2000` | docs/jx_runs/ttp_837b_cap2000_20261202.txt (re-run identical) |
| DA847 | #847 DayTraders minimum activity rule, 5 own streams, before → with: EOD 50K $99 / $149; S2F 50K $199 / $342 ($/yr, 2021–26; holdout) | EOD $8,093 → $6,876 ($5,248), $4,813 → $3,304; S2F $9,989 → $6,580 ($8,977, cash $5,572), $5,814 → −$1,278 → **#836 and #841 fail; supersedes DT836/OS841** | `uv run python -m scripts.dt_activity_847_20261202` | docs/jx_runs/dt_activity_847_20261202.txt (re-run identical) |
| IN848 | #848 no keep-alive trades: Lucid (30 d, #843) JUDGED / HOLDOUT $/yr; TTP Prime (21 d, $2K cap) | $13,259 → $13,259 / $13,096 → $13,068; $14,008 → $13,954 / $17,776 → $17,748 | `uv run python -m scripts.inactivity_848_20261202` | docs/jx_runs/inactivity_848_20261202.txt (re-run identical) |
| LL843D | #843 addendum B: #829 streams entered 0 / 1 / 2 minutes late, move-live model, touch: JUDGED (HOLDOUT) $/yr | $13,259 ($13,096); $9,331 ($12,011); $4,957 ($7,456) | `uv run python -m scripts.lucid_live_843_20261201 --delay` | docs/jx_runs/lucid_live_843_delay_20261202.txt (re-run identical) |
| FF849 | #849 own streams on 5 FFN Std MAX 50K: $89 touch / through $/yr, holdout, cash; $178 | $5,622 / $5,098, $4,909, $2,634; $4,277 / $3,860 → PASS at $89 | `uv run python -m scripts.ffn_849_20261202` | docs/jx_runs/ffn_849_20261202.txt (re-run identical) |
| LC850 | #850 Lucid commissions, #829 under #843: model / Lucid micros $1.00 / minis + micros — touch JUDGED (HOLDOUT); through | $13,259 ($13,096) / **$13,926 ($13,730)** / $14,066 ($14,174); $12,237 / **$12,920** / $12,801 → Lucid own headline now $12.9–13.9K/yr | `uv run python -m scripts.lucid_comm_850_20261202` | docs/jx_runs/lucid_comm_850_20261202.txt (re-run identical) |
| AO851 | #851 Lucid 50% add-on vs 40%, #829 streams (#843 + #850): touch / through JUDGED $/yr | identical: $13,926 / $12,920 (extra $0) | `uv run python -m scripts.lucid_addon_851_20261202` | docs/jx_runs/lucid_addon_851_20261202.txt (re-run identical) |
| PT852 | #852 Lucid payout timing, touch: LOCK_FIRST vs IMMEDIATE JUDGED (HOLDOUT) $/yr; through | $13,926 ($13,730) vs $12,876 ($12,627); $12,920 vs $13,092 → FAIL (keep LOCK_FIRST) | `uv run python -m scripts.payout_timing_852_20261202` | docs/jx_runs/payout_timing_852_20261202.txt (re-run identical) |
| PL6 | Own streams at Lucid (#843, model commissions) + TTP Prime (#837B) + FFN $89 (#849), 5 accounts each, touch: JUDGED / HOLDOUT $/yr, cash; worst / median start dip | $32,889 / $35,781, $7,958; −$12,358 / −$8,593 (Lucid part +$0.7K/yr with #850's real commissions) | `uv run python -m scripts.plan_pl6_20261202` | docs/jx_runs/plan_pl6_20261202.txt (re-run identical) |
| C3K853 | #853 own streams on Topstep $3K Challenge: JUDGED attempts / paid / net per attempt; HOLDOUT; VALIDATE coin-flip median per attempt | 584 / 29 (5.0%) / $100; 308 / 17 (5.5%) / $117; $80 (99% positive) | `uv run python -m scripts.challenge3k_853_20261202` | docs/jx_runs/challenge3k_853_20261202.txt (re-run identical) |
| TS854 | #854 own streams on Topstep Static 50K / 100K / 150K (both paths identical): $/yr, holdout, VALIDATE coin flip | −$4,249 / −$5,382 / −$7,196; −$5,302 / −$6,789 / −$9,167; −$5,688 / −$7,304 / −$9,891 → FAIL | `uv run python -m scripts.topstep_static_854_20261202` | docs/jx_runs/topstep_static_854_20261202.txt (re-run identical) |
| FF849A | #849 addendum A: FFN with $120 activation and 3-days-in-29 activity rule, $89 touch / through $/yr, holdout, cash; $178 | $2,886 / $2,661, $2,364, $6,750; $1,449 → **FAIL, supersedes FF849** | `uv run python -m scripts.ffn_849_20261202 --addendum-a` | docs/jx_runs/ffn_849a_20261202.txt (re-run identical) |
| TTP837d | #837 addendum C: + one reward per 7 days: 5 streams JUDGED / HOLDOUT; friend coin flip | $14,008 / $17,776 (unchanged: payouts were already > 7 days apart); $18,145 | `uv run python -m scripts.ttp_837b_20261201 --cap2000 --every7` | docs/jx_runs/ttp_837b_every7_20261202.txt (re-run identical) |
| C3K853A | #853 addendum A: own streams on the $1.5K / $6K Challenges: JUDGED and HOLDOUT net per attempt; VALIDATE coin flip | $1.5K: $57 / $48, coin flip $24 (81%); $6K: $145 / $124, coin flip $77 (73%) → **corrected 2026-12-02:** the $1.5K and $6K have a purchase limit of 5 per trader ever (closed accounts count), so at most 5 attempts (≈ $285 / $725 expected in total); and all Challenges are compliance-blocked (Topstep account-stacking clause) until Topstep answers | `uv run python -m scripts.challenge3k_853_20261202 --sizes` | docs/jx_runs/challenge_sizes_853_20261202.txt (re-run identical) |
| LD855 | #855 own streams on LucidDirect 50K, plain recycle EOD, $299 / $360.50: JUDGED (HOLDOUT) $/yr, cash | $7,959 ($8,951), $5,980; $6,417 ($6,992), $7,210 → worse than LucidFlex ($14,951) | `uv run python -m scripts.luciddirect_855_20261202` | docs/jx_runs/luciddirect_855_20261202.txt (re-run identical) |
| TTP837e | #837 addendum D: own streams on TTP Prime at $1.00 / $1.24 / $1.50 / $2.00 per micro: JUDGED (HOLDOUT) $/yr | $14,555 ($17,980) / $14,008 ($17,776) / $14,430 ($16,861) / $13,115 ($16,184) → robust to TTP's unknown commission | `uv run python -m scripts.ttp_837b_20261201 --cap2000 --every7 --comm` | docs/jx_runs/ttp_837b_comm_20261202.txt (re-run identical) |
| SL843C | #843 addendum C: stop-exit slippage 1 vs 3 ticks, #829 under #843 + #850: JUDGED (HOLDOUT) $/yr, cash | $13,926 ($13,730), $3,446; $13,880 ($13,212), $4,890 → robust | `uv run python -m scripts.slip_843c_20261202` | docs/jx_runs/slip_843c_20261202.txt (re-run identical) |
| FF849B | #849 addendum B: FFN at $53.40 (70% off), activity rule; activation $120 / $0: touch (through) $/yr, holdout, cash | $3,460 ($3,193), $3,045, $5,896; $5,315 ($4,903), $5,168, $3,622 → only both promos together reach #849's bar | `uv run python -m scripts.ffn_849_20261202 --promo70` | docs/jx_runs/ffn_849b_20261202.txt (re-run identical) |
| LP843D | #843 addendum D: Lucid own line (#843 + #842 + #850 A) at eval/reset $80.50/$80, $100, $115: touch JUDGED / through JUDGED $/yr | $13,926 / $12,920; $12,591 / $11,565; $11,581 / $10,539 (≈ −$70/yr per $1 of price) | `uv run python -m scripts.lucid_price_843d_20261202` | docs/jx_runs/lucid_price_843d_20261202.txt (re-run identical) |
| DF857 | #857 friend on 5 DayTraders EOD 50K, $99 / $105: JUDGED (HOLDOUT) $/yr, cash; coin flip 1 account VALIDATE; plan with Lucid own (anti-hedge across all) | $33,677 ($30,318), $16,910 / $33,393 ($30,021); coin flip −$12/yr (50%); Lucid $14,703 + DT $2,916 = $17,619 (holdout $26,005), worst quarterly-start dip −$17,049 | `uv run python -m scripts.dt_friend_857_20261202` | docs/jx_runs/dt_friend_857_20261202.txt (re-run identical) |
| DF857A | #857 addendum A: friend on 5 DayTraders EOD 50K ($99), 2016-01..2026-10 $/yr, cash; years negative | $20,428/yr, cash $18,890; 5 of 11 years negative (2016 −$13.7K, 2018 −$14.7K, 2022 −$8.2K, 2024 −$3.9K, 2025 −$1.3K); 2023 +$70.4K, 2026 +$54.1K carry it | `uv run python -m scripts.dt_friend_857_20261202 --full` | docs/jx_runs/dt_friend_857a_20261202.txt (re-run identical) |
| CFD862 | #862 own streams on 4 CFD prop templates (50K, 5 accounts): JUDGED $/yr (HOLDOUT), cash | T1 −$11,419 (−$13,998), $66,500; T2 −$8,328 (−$10,175), $48,500; T3 −$10,166 (−$12,308), $60,350; T4 +$18,758 (+$15,963), $20,732 | `uv run python -m scripts.own_streams_862_20261202` (out: docs/jx_runs/own_streams_862_20261202.txt) | JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10 | 2026-12-02, identical on re-run | current |
| CFG863 | #863 friend's strategy risk per trade $900 → $1,300, one account, HOLDOUT $/yr (Topstep 50K Consistency; Lucid with scaling plan and DLL on open loss) | Topstep $7,317 → $11,369; Lucid $6,396 → $13,012; full 2016–26 real Topstep $41.8K → $57.7K, Lucid $39.3K → $72.2K | `uv run python -m scripts.prop_config_863_robust [--mae-dll]` (out: docs/jx_runs/prop_config_863_robust*.txt) | SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10 | 2026-12-02, identical on re-run | current |
| SLTP866 | #866 friend's strategy, target 1.0R → 0.75R (stop buffer 1.0), $1,300 risk, one account, HOLDOUT $/yr, target fills "through" | Lucid $12,984 → $15,156; Topstep $11,247 → $13,745; full 2016–26 Lucid $72.4K → $93.0K, Topstep $57.0K → $71.1K | `uv run python -m scripts.friend_sltp_866_robust --through` (out: docs/jx_runs/friend_sltp_866_through_20261202.txt) | SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10 | 2026-12-02, identical on re-run | current |
| COMBO868 | #868 best combination W (lookback 6, penetration 2.0, confirm 45, FVG 0.5, mid, buffer 0.5, target 0.5R, max stop 60) vs his rules at 0.75R, $1,300 risk, one account, $/yr SEARCH / VALIDATE / HOLDOUT | Lucid 3,659/11,007/15,796 → 4,732/24,070/19,680; Topstep 2,379/7,379/14,192 → 3,222/27,356/19,185; strict fills (both through) HOLDOUT Lucid $15,152, Topstep $11,703 (his $12,572 / $10,959); full 2016–26 real Lucid $154.8K, Topstep $156.3K vs coin flip $10.3K / $1.1K | `uv run python -m scripts.friend_combo_868_20261203` (out: docs/jx_runs/friend_combo_868_20261203.txt); `uv run python -m scripts.robust_868_20261203` (out: docs/jx_runs/robust_868_20261203.txt) | SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10 | 2026-12-03, merge and robustness identical on re-run | current |
| COMBO872 | #872 registered pass W2 vs W, strict fills, $1,300 risk, one account, HOLDOUT $/yr; and 1-min-late entry | base: Lucid $15,152 → $16,758, Topstep $11,703 → $14,345; 1 min late: Lucid $14,454 → $9,460, Topstep $9,834 → $7,932 (killed) | `uv run python -m scripts.friend_combo_872_20261203` (out: docs/jx_runs/friend_combo_872_20261203.txt); `uv run python -m scripts.robust_872_20261203` (out: docs/jx_runs/robust_872_20261203.txt) | SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10 | 2026-12-03, merge and robustness identical on re-run | current (fail) |
| COMBO873 | #873 top 3 vetted vs W, worst of strict and strict + 1 min late, $1,300 risk, one account, HOLDOUT $/yr | W: Lucid $14,454, Topstep $9,834; best vetted: $13,109 / $10,769; none ≥ 1.20 × W at both firms | `uv run python -m scripts.friend_combo_873_20261203` (out: docs/jx_runs/friend_combo_873_20261203.txt) | SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10, EARLY 2010–15 | 2026-12-03, merge re-run identical | current (fail) |
| CMPTOP | Friend's original ($900, 1:1) vs $1,300, 0.75R, W, #868a, #868c, #872i (info; fails replay gate); $/yr per account, one account, SEARCH / VALIDATE / HOLDOUT and 2016–26 time-weighted; touch, strict, strict + 1 min late; ratio vs original | strict 2016–26 (Lucid / Topstep): original $2,876 / $2,938; W $10,815 / $9,817 (×3.76 / ×3.34); #868a $10,986 / $9,504; #868c $9,990 / $10,501; #872i $12,966 / $14,182 (not executable-faithful). HOLDOUT strict: W $15,152 / $11,703 | `uv run python -m scripts.compare_friend_top_20261203` (out: docs/jx_runs/compare_friend_top_20261203.txt) | 2016-01..2026-10 | 2026-12-03, re-run identical | current (descriptive) |
| UNI820 | #820 UniswapX shadow quoter (Arbitrum), 3 bps margin: win share and mean post-fill profit per won order | 205 orders, 91 wins (44.4%), +6.56 bps (median +3.05), p95 latency 275.6 ms | `cd data/uniswapx_shadow && python ../../tools/uniswapx_shadow.py` summary (out: docs/jx_runs/uniswapx_shadow_820_final.txt) | 2026-12-01..03 live shadow | 2026-12-03, identical on recompute | superseded by UNI820AUD (mean depends on OpenOcean quotes) |
| UNI820B | #820b second shadow window, 3 bps margin, as pre-registered | 162 orders, 94 wins (58.0%), mean +30.86 bps, median +4.46, 88.3% positive, p95 290.9 ms | `python3 tools/uniswapx_shadow.py --dir data/uniswapx_shadow2 --summarize` (out: docs/jx_runs/uniswapx_shadow_820b_final.txt); robust: `python3 tools/uniswapx_robust.py data/uniswapx_shadow2` (out: docs/jx_runs/uniswapx_robust_820_820b.txt) | 2026-12-03..04 live shadow | 2026-12-07, identical on recompute | superseded by UNI820AUD |
| UNI820AUD | #820/#820b at 3 bps without OpenOcean quotes; OpenOcean vs best other source post-fill | #820b: mean +1.66 bps, median +2.68, $56; #820: mean −42.09 bps, median +3.00, −$856. OpenOcean above best other: p90 +126 bps (#820b), max +2,974 bps (#820) | `python3 tools/uniswapx_source_audit.py data/uniswapx_shadow2` and `... data/uniswapx_shadow` (out: docs/jx_runs/uniswapx_source_audit_820.txt) | 2026-12-01..04 | 2026-12-07, re-run identical | current |
