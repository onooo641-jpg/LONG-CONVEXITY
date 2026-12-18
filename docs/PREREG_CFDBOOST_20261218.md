# PREREG CFDBOOST + CFDREAL 2026-12-18: more profit per CFD account, then every account's stats on real fills

Written before any run. Jx asked to improve profit at every CFD firm "by all means", and for real-fill stats for every
row of the dashboard (FundingPips and Hola had only an estimate or a partial row).

## Part A: CFDBOOST (levers not tested before)

Engine: CFDCOST2 / CFDAUDIT (NQ 1-minute bars, `CI.days`, `CI.frame`, `firm_sim2`), adopted entry rule, f, k and hold
per account (Funded Squad f 0.15 since CFDCOST2).

**Levers, all combinations per account:**
- **L1 funded risk per trade:** 0.75 / 1.0 / 1.25 / 1.5% of the account.
  - Funded Squad is capped at 1.25%, because its Max Risk Rule counts a 1.5% floating loss as a breach.
- **L2 challenge risk per trade:** 1.0 / 1.25 / 1.5 / 2.0%.
- **L3 second index on the same account,** same opening-drive rule on that market's own bars and own 20-day range:
  - none;
  - +S&P (ES bars as US500) or +Dow (YM bars as US30), each at the full risk per trade, with each market limited to
    half of the account's leverage so the combined margin fits;
  - the same two pairs with the risk split half and half.
  - The two positions of one day are scored as one trade: P&L summed, worst open loss summed (conservative).

**Leverage:** each firm's modelled leverage. FundingPips uses challenge 1:20 and funded 1:5 (official, CFDFPLEV).

**Hola 1-Step Fly** is scored with the $8/lot round-trip funded commission at $1 per point per lot (HOLACOMM). A
second market pays the same commission on its own lots.

**Decision timing:**
- Settings are fixed before each account starts.
- Selection uses only 2016-23: the highest mean of the 3 worst calendar years 2016-23, at cost x2 (the real-cost
  estimate from CFDFILLS). Ties go to the adopted setting.
- Judgement is on 2024-26.

**Pass (per account; otherwise the adopted setting stays):**
- 2024-26 $/yr at cost x2 is at least 1.10x the adopted setting's;
- 2016-20 at cost x2 is not negative;
- 2024-26 at cost x1 is not below the adopted setting's;
- $/yr ÷ cash (max hole 2021-26) at cost x2 is at least 0.8x the adopted setting's.

## Part B: CFDREAL (context table, no pass/fail), after Part A fixes the settings

For each account at its final settings, the full dashboard row:
- 2024-26 $/yr and 2016-20 $/yr;
- cash (max hole 2021-26) and $/yr ÷ cash;
- first payout: median and 90th-percentile days, fees paid by then, first payout amount, share unpaid, with starts every
  2nd trading day 2024-01..2026-04 (CFDFIRSTPAY method).

**Basis, called "real fills":**
- NQ legs at f 0.125: the tick adjustment (CFDFILLS TK, with model cost kept).
- Legs the tick table does not cover (Funded Squad f 0.15, any second market): cost x2.

**Context columns:** quoted fills, and $/yr with challenge fees at 50% (sale prices).

**Hola rows:**
- Fly with commission at $1/pt (headline) and at $10/pt;
- 2-Step Lite with $0 commission.

Commands:
- `uv run python -u -m scripts.cfdboost_20261218 | tee docs/jx_runs/cfdboost_20261218.txt`
- `VMODE=real uv run python -u -m scripts.cfdboost_20261218 | tee docs/jx_runs/cfdreal_20261218.txt`

## Result (2026-12-18; both parts re-run identical)

**Part A, CFDBOOST.** Settings chosen on 2016-23 at cost x2. The second index was never chosen for any account.

| Account | Chosen funded / challenge risk | 2024-26 at cost x2 (adopted → chosen) | Cash | At cost x1 | Verdict |
|---|---|---|---|---|---|
| Finotive Pro | 1.25 / 2.0% | 25,264 → 37,593 (1.49x) | 12,796 | 39,806 → 44,869 | ADOPT |
| WSFunded | 1.25 / 2.0% | 30,656 → 39,510 (1.29x) | 8,464 | 37,646 → 47,467 | ADOPT |
| Hola Fly with commission | 1.5 / 2.0% | 11,254 → 30,819 (2.74x) | 13,499 | 15,561 → 33,013 | ADOPT |
| Finotive | 0.75 / 2.0% | 1.02x | | | KEEP |
| FundingPips | 1.0 / 2.0% | 1.07x, and lower at cost x1 | | | KEEP |
| FunderPro | 1.0 / 2.0% | 0.96x | | | KEEP |
| Funded Squad | 1.0 / 1.5% | 1.06x | | | KEEP |

Rule fit at Finotive (official page, render cfd49/50/54):
- floating-drawdown strike at 2% on funded accounts only (1.25% risk fits; a rare gap could reach it);
- no floating penalty in the challenge;
- notional limit 5,000% of the account (our maximum is about 14x).

**Part B, CFDREAL.** Full rows on real fills: `docs/jx_runs/cfdreal_20261218.txt`.

| Account | 2024-26 $/yr | Cash |
|---|---|---|
| WSFunded | 33,977 | 5,025 |
| Finotive Pro | 31,208 | 13,710 |
| Hola Fly ($1/pt) | 26,771 | 13,534 |
| Finotive | 26,021 | 5,903 |
| FunderPro | 25,556 | 6,468 |
| FundingPips | 22,032 | 2,664 |
| Funded Squad | 21,829 | 7,290 |

The first-payout columns are in the file.
