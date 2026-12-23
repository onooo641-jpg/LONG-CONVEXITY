# CFDPAP: pay-after-pass firms not priced before (Jx: "Other types?", 23 Dec 2026)

Why: FXIFY passes because a failed try costs $5. Which other firms sell that? Desk list (official pages where marked, else comparison sites):
| Firm | Status |
|---|---|
| **ForRealFunding Pay After Pass 1-Step** | test. MT5; EAs allowed on evaluation and funded, all countries (its FAQ, via search; a third-party review says sanctioned countries only) |
| **FundingRock Pay After You Pass 200K** | test. cTrader/TradeLocker only (would need a port); EA policy unread |
| FXIFY Pay Later, EverFunded Flash, Propanium, The Prop Trade PayFlex | priced earlier |
| Alpha Funded Pay Later | out: automated trading banned, and reported as no longer sold (review sites) |
| For Traders, Instant Funding | out: bots banned |
| AquaFunded | out: Malaysia |
| NEOM ACCESS | out: largest size $10K |
| Atlas Access | out earlier with the firm (see CFDFIRMS4 Addendum H) |
| TrueFund | out: 10%/10% targets, bots banned |

## Rules used
- **ForReal 100K / 200K:** $9.99 + $692 / $1,290 at pass; 4% target, 8% daily, 15% static, no minimum days; funded 3% daily, 6% static, 5 days, best day <= 25% of profit; first payout 30 days after the first trade then every 14;
  90%. Index leverage 1:30 (its page; the homepage says 1:20): sizing 12, lower case sizing 4. One Pay After Pass account at a time.
- **FundingRock 200K:** $5 + $999 at pass; 3% target, no daily, 8% trailing on equity locking at the start; funded 4% daily, 8% trailing that locks at the start with the first payout, best day <= 15%; on demand, $100 minimum, 80%. Sizing 12 / 4.
- Funded days capped at (best-day share) x (evaluation target), the guard used in CFDRESCUE3; also without the guard.

## Test (same steps as FXIFY; no new choices)
Stage A setting on 2016-23 (`cfdfirms4`), Part A challenge/funded risk grid chosen on 2016-23 (`cfdrescue`), then 2024-26 real ticks (`cfdrescueb`). Inputs known at 09:35 on the day.
Pass: 2024-26 ticks >= $10K/yr, $/yr / cash >= 2, 2016-20 and 2021-23 >= 0, and still passing at +1 and +2 points of cost in both phases. Commission and US100 spread unread at both.

## Stage B and Addendum A (written after Stage B, before the stress run)
Ticks 2024-26: ForReal 200K $28,866 (sizing 4) / $51,964 (sizing 12) on $3.9K; 100K $14,306 / $25,888 on $2.1K; FundingRock 200K $12,963 / $12,893 on $3.0-3.3K.
**Not a pass yet:** the median first payout is $33-52K from one $200K demo account, so the figure rests on a few very large withdrawals and on rules I could not open (site blocked here).
Stress, same settings and ticks, ForReal 200K and 100K, sizing 4 and 12, FundingRock 200K (risk cells unchanged):
- S0 none; S1/S2 +1/+2 points both phases; S3 $6/lot; S4 each payout at most 10% of the account; S5 at most 5%; S6 at most $10,000 (common industry cap); S7 80% split; S8 funded loss limit trailing 3% (a Trustpilot complaint);
  S9 only one payout per funded account, then it is closed; S10 = S2 + S5. Above a cap the rest is forfeited (engine default).
- Also the number of payouts in 2024-26 and the share of income from the largest one.
**Verdict cell: sizing 4, S2 and S6 must both pass** (>= $10K/yr, ratio >= 2, all periods >= 0). S5, S8, S9 are reported as risks.
