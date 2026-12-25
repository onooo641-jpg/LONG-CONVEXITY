# CFDONE (25 Dec 2026): more profit from ONE FundingPips $10K, no extra accounts, no extra own cash

Jx: "the previous one is increasing capital for increasing profit". So: one account at a time, own cash and payout days not higher.

**Strike question settled by the official page** (render cfd76, article 34501697434385, Bi-Weekly box): "Consistency Score and Striking System apply to On Demand only." The comparison page shows no Max Open Risk limit for 1 Step Flex. So the 1.4% file (CFDFRISK, once $308 ahead) needs no answer and is the **reference** here (2% daily limit, $77).
- **R (higher funded risk once four fees ahead):** 1.5%, 1.6%, 1.7% instead of 1.4%. 1.4% was the top of the old grid. The 2% daily limit caps it (stops slip 1.07x on average, 1.19x at the 99th percentile).
- **V (the 3% daily-limit version for re-buys):** when an account has failed and payouts minus fees are at least 8 fees ($616), the next one is the 3% version ($111), challenge risk 2.0% (at most 13.3x, two-thirds of the margin), funded risk 1.4%, 1.8% or 2.2% from its first day (tier cap as now). Below $616: the usual $77 account (file 4 from $308 ahead, file 3 below).
- One account open at any time in every arm. Known in time: payouts and fees so far, the failure, price, stop width.
**Stage 1 (2016-23, seeds 171, 172, 57% share and bad stops):** highest profit among the six arms with own cash (typical, 95%) not above the reference and bad-stops profit not lower. **Stage 2 (seeds 173-178):** PASS as CFDLADDER, but profit at least +5% (one account, no new money). One repeat if it passes.
**Information, no verdict: account reset.** Official: within 7 days of a breach a reset costs 12% less (challenge) or 7% less (funded) than the purchase price, always available, no code. Shown for the reference at 7% and 12% off every fee after the first (the truth lies between).

## Result: PASS (V, funded 2.2%)
$3,855 -> $4,870 (+26%) / $3,948 -> $4,934 (+25%); days 66 / 66, own cash $154 typical and $568 / $539 bad unchanged; first year $3,072 -> $3,513 / $3,032 -> $3,354; red 5.2% -> 5.3% / 5.8% -> 5.8%; higher at full and half edge and under bad stops. Fees a year $738 -> $1,298 / $628 -> $1,212. 2.2% was the top of the grid; no higher risk is tried (one bad stop must stay inside the 3% daily limit, and margin is already at the two-thirds cap on about half the days).

## Correction (25 Dec, after Jx asked for the first payout): the 1% minimum request was missing
FundingPips pays only from 1% of the account ($100 on a $10K). `A.book()` never carried it, so 16% of simulated payouts were too small. Fixed in `cfdfrisk.setup` (`MINPAY=0` gives the old runs). Same seeds, same rules, re-run for CFDONE and CFDLADDER Addendum B; the verdicts below replace the earlier ones if they differ.

**Re-run with the fix (`docs/jx_runs/cfdone_minpay_20261225.txt`):** stage 1 now drops V 2.2% (95% own cash $616 -> $621 on 400 histories) and picks 1.6% on the $77 version, which passes (+7% / +9%). V 2.2% on the stage 2 seeds with the fix: +26% / +25%, own cash and days unchanged.
**Confirmation, written before running:** V 2.2% only, fix in, fresh seeds 181-186 (1,200 histories per market), all PASS checks. PASS = it stays adopted. FAIL = it is withdrawn and 1.6% on the $77 version takes its place. Final either way.

**Confirmation result: PASS, final.** $3,810 -> $4,855 (+27%) / $3,939 -> $4,814 (+22%); days 66 / 79, own cash $154 typical, $616 / $539 bad unchanged; red +0.2 / +0.1 points. Stays adopted.
