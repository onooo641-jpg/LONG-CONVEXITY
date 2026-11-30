# PREREG Batches NF52–NF55 #787–#795 (2026-11-30): prediction-market structural ideas (analysis only; Jx decides on legality)

Written **before any NF51 Polymarket data was analysed** (the fetch is still running).
- **Data:** NF51's Polymarket universe (closed, binary, volume ≥ $100K; daily prices; entry measured from the last price point), plus
  two small extra fetches (events and DVOL).
- **Costs:** half-spread 1 cent (harsh: 2 cents) per side, plus 0.1% slippage. Exits before resolution pay the half-spread again.
- **Splits:** markets ending before 2025-01-01 = Stage 1 (kill-only: n ≥ 30 and mean ≤ 0 → KILL); 2025-01-01 onward = Stage 2.
- **Category** = NF51 addendum 2.
- **Multiple-testing guard:** this family has many variants, so every Stage 2 pass needs **t ≥ 2.5**.

**Sources:**
- Kalshi favourite–longshot: Bürgi, Deng & Whelan (CEPR DP 20631; GWU WP 2026-001).
- Polymarket arbitrage: Saguillo et al. (arXiv 2508.03474).
- Overreaction: Clinton & Huang (2024 election markets).
- Polymarket BTC thresholds vs options: arXiv 2606.19517.

## NF52 #787–#789: certainty premium curve
**Who pays:** capital is locked until resolution, so near-certain outcomes trade below $1 (time value plus a tail premium).

**Rule:** buy the side priced **≥ $0.95** at the last price point − **30 / 14 / 3 days** (#787 / #788 / #789). Hold to resolution.

**PASS** needs all of:
- harsh n ≥ 100, mean ≥ +0.5%, t ≥ 2.5;
- **annualised mean** (mean return / mean days held × 365) ≥ 10%;
- every category with ≥ 30 trades positive;
- positive without the 3 best categories.

## NF53 #790–#791: daily repricing (momentum vs overreaction)
**Signal:** a side's daily close rises by **≥ 0.15** versus the previous day, with the previous close in 0.15–0.85, and the market still
≥ 4 days from its last price point.
- **#790 momentum:** buy that side at the close.
- **#791 reversal:** buy the other side at the close.

**Exit:** the side's price 3 days later (half-spread paid on both legs).

**PASS:** harsh n ≥ 100, mean ≥ +1%, t ≥ 2.5, categories positive, and positive without the 3 best categories. At most one of
#790 / #791 can pass.

## NF54 #792: multi-outcome sum (descriptive only)
**Data:** gamma events (closed, weekly windows) with their markets and the `negRisk` flag.

**Measure:** on each day, the sum of daily-close YES prices across all outcomes of a negRisk event. Report the share of event-days
with a sum > 1.03 (buying all NOs then nets the sum − 1 − costs).

**No pass/fail:**
- Daily closes are not simultaneous, so they cannot show that the arbitrage was executable.
- The research shows bots take it within seconds.

Reported only, to size the opportunity.

## NF55 #793–#795: crypto threshold markets vs options-implied probability
**Universe:** markets whose question parses as "Bitcoin / Ethereum above $K on DATE" (#793/#794) or "reach $K by DATE" (#795,
touch), using registered regexes. Markets that do not parse are excluded and counted.

**Implied probability:**
- σ = Deribit **DVOL** / 100 (BTC; ETH DVOL for ETH), S = the daily close (Binance USD-M file, HL after it ends), T = days to DATE
  / 365.
- **Above:** P = N(d2) with r = 0. **Touch:** P ≈ 2 × (1 − N(|ln(K/S)| / (σ√T))).

**Entry:** the last price point − 7 days, comparing the market's YES price with P.
- **#793 / #795:** if YES − P ≥ **0.05**, buy NO.
- **#794:** if P − YES ≥ 0.05, buy YES.

Hold to resolution.

**PASS:** harsh n ≥ 50, mean ≥ +1%, t ≥ 2.5, and positive in both BTC and ETH where each has ≥ 15 trades.

```
uv run python -m scripts.batch_nf52_55_20261130 | tee docs/jx_runs/batch_nf52_55_20261130.txt
```

## Data note (2026-11-30)
- **NF54 events fetch returned 0 rows,** although the probe shows gamma `/events` accepts `volume_min` and `end_date_*` and carries
  `negRisk`. The cause is not yet known. NF54 is descriptive only, so it is re-fetched after NF51–NF53 and NF55 are scored.
- **DVOL (NF55):** 3,290 daily rows fetched.

## Stage 1 results (2026-11-30; `docs/jx_runs/batch_nf52_55_20261130_stage1.txt`, re-run identical; Stage 1 data complete as in NF51)

| # | Stage 1 harsh | Verdict |
|---|---|---|
| 787 (≥ 0.95, 30 d) | n 680, −0.66% | **KILL** |
| 788 (≥ 0.95, 14 d) | n 1,016, −0.14% | **KILL** |
| 789 (≥ 0.95, 3 d) | n 1,438, −0.76% | **KILL** |
| 790 (momentum) | n 1,369, −10.96% | **KILL** |
| 791 (reversal) | n 1,369, −10.27% | **KILL** |

- **790 / 791:** with a 2-cent half-spread on entry and exit, round-trip costs of ~8% on mid-priced contracts swamp any repricing
  effect in either direction.
- **792 (descriptive):** the events fetch returned no rows; not run.
- **793–795 (crypto thresholds vs DVOL):**
  - only 976 of 28,035 crypto-named markets parse as "above/reach $K" with data, giving 27 positions on partial data;
  - Stage 1: #793 n 2, #795 n 10 (no kill possible);
  - **next:** a targeted history fetch for the parsed threshold markets only, then Stage 2.

## NF55 result (2026-11-30; `docs/jx_runs/batch_nf55_20261130.txt`, re-run identical; after the targeted history fetch for 4,560 parsed threshold markets): **all FAIL**
- **5,461 BTC/ETH threshold markets** parsed, with a YES/NO resolution and data. Only **59** showed a YES-vs-DVOL gap of ≥ 5 points
  seven days before the end of trading. **Polymarket's threshold prices mostly agree with options-implied probabilities.**

| # | Stage 1 | Stage 2 | Verdict |
|---|---|---|---|
| 793 (YES rich, buy NO) | n 2 | n 12, +17.5% (t 0.51) | **FAIL** (n < 50) |
| 794 (YES cheap, buy YES) | — | n 2 | **FAIL** |
| 795 (touch, YES rich, buy NO) | n 10, −40.3% | n 33, +42.3% (t 2.27) | **FAIL** (n < 50, t < 2.5; Stage 1 opposite sign) |

Not pursued. #795 is too small and unstable to log forward.
