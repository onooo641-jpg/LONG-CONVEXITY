# PREREG CFDADDON (2026-12-21): payout-cycle choices and paid add-ons on the CFD accounts

## Question
Jx (19 Dec): "find one or two more ways to improve profit". The strategy and sizing levers are used up (CFDLEVER).
What is left is how each firm pays: reward cycles and checkout add-ons. Which ones raise $/yr, and for the paid ones,
up to what checkout price are they worth buying?

## Facts used (source, status)
- **FundingPips 1-Step Flex** (official help centre page, render cfd63, read 2026-12-19): the Master account chooses
  its reward cycle. Bi-Weekly: 80% split, every 14 days, minimum 1% of size (current model). On Demand: 100% split,
  needs a 35% consistency score (no single day > 35% of total profit; does not reset after a reward) and at least 7
  profitable days of >= 0.5% each, minimum 1%. Weekly 60% also listed. Free choice, no fee. Verified (official).
- **FunderPro Classic** (official article 412020): optional add-ons "90/10 Profit Split", "First Reward in 7 Days",
  "No Minimum Trading Days", "Swing", "Second Chance". Prices not published outside checkout. Verified exists; price unknown.
- **Funded Squad 1-Step Lite** (official intercom 17013649): "Optional Add-ons (Available At Checkout): 100% Reward
  Split, Weekly Rewards, Rewards on Demand, Remove 60 seconds holding time". Prices unknown; on-demand terms unknown.
- **WSFunded Ultra 2-Phase** (propfirmmatch, third-party): 90% split with an add-on (80% standard). Third-party only.
- Finotive, Finotive Pro, Hola Prime: no payout add-on found that applies (swap-free/weekend only). Not priced.

## Model (each decision and when its inputs are known)
Same engine and settings as CFDFINAL2 (`scripts/cfdlever_20261219.py --final`, reproduced identical on 2026-12-21):
real US100 tick fills where adopted, Funded Squad on bars at cost x2. Only the funded payout rule changes:
| Account | Variant | Model change |
|---|---|---|
| FundingPips | ondemand100 | mode ('ondemand', 7 days >= 0.5%, threshold 1%), cons 0.35, split 1.0 |
| FundingPips | weekly60 | mode ('every', 7), split 0.6 |
| FunderPro | split90 (add-on) | split 0.9 |
| WSFunded | split90 (add-on, third-party) | split 0.9 |
| Funded Squad | split100 (add-on) | split 1.0 |
| Funded Squad | weekly (add-on) | mode ('every', 7) |
| Funded Squad | ondemand (add-on) | mode ('ondemand', 0, 0, threshold 1%): terms unknown, ASSUMED |
| Funded Squad | nohold (add-on) | the book's standard no-hold rule: OD 09:35, F 0.125, K 8, `InpMinHoldSec` 0 |
| Funded Squad | all four together | |
The model's consistency check resets after each payout (stricter than FundingPips' cumulative wording, so the
On Demand estimate is conservative). Payout decisions use only the account's balance and days up to that trade.

## Decision rules
- Free choices (FundingPips cycle): adopt if real-fill 2024-26 $/yr >= 1.03x the current cycle **and** the 2016-20
  real-fill window is not lower and stays >= 0; else keep Bi-Weekly.
- Paid add-ons: break-even checkout price per account bought = (gain in $/yr before FX) / (accounts bought per year),
  on 2024-26 and on 2016-20 separately, add-on never refunded (conservative). Recommendation: buy at checkout only if
  its price is below the lower of the two; if either window gains nothing, do not buy.
- Report cash needed, ratio and first-payout days for every variant (same columns as CFDFINAL2).
Robustness: none beyond the two windows (these are firm rule options, not strategy parameters).
Adopted results are re-run once and must be identical.

## Outputs
`docs/jx_runs/cfdaddon_20261221.txt`, ledger row CFDADDON, CANDIDATES/NOTES_JX, `00_JX_START_HERE` dashboard and
bot-setup pages. Code: `scripts/cfdaddon_20261221.py`.
