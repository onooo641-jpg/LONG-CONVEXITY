# PREREG CFDNEW (2026-12-16): a NEW strategy built for CFD/perp prop rules (not W, not Z)

Jx: "Should be completely new strategy not W or Z because completely different thing, try."
Lessons kept from CFDSWEEP/CFDSWEEP2/CRYPTOSTOCK: firm rules from the firm's own pages before any pass; real leverage
caps and per-trade rules; one account (copy bans); out-of-sample check on data not used to choose anything; no rule
evasion (no all-in "binary" bets, martingale, grid, account cycling: these are banned at Propr/MFP and most CFD firms).

Data: NQ 1-minute bars (`ict.data.load("1m")`) as the US100 CFD price. US100 cost 1.5 index points per round trip per
micro-equivalent (2× = 3 pts). FX 1.5% on positive $/yr. Overnight financing (CFD swap) 7%/yr of notional per night
held, ×3 on Fridays (0% reported as context only). Engine: `recycle()` via the CFDSWEEP helpers, leverage cap applied.

Products (one account each; rules as recorded in CFDSWEEP Addenda B/D and CRYPTOSTOCK; any pass still needs the
firm's own pages + rules gate):
| key | product | floor | daily | cons | split | payouts | lev (US100) | price |
|---|---|---|---|---|---|---|---|---|
| OFP | OFP Instant 100K | 5% static (equity) | 3% | – | 80% | 30 d | 1:20 | $1,499 |
| BG | Blue Guardian Instant Standard 100K | 6% trailing | 3% | 20% | 80% | on demand | 1:10 | $779 |
| IFUNDS | IFUNDS Instant 100K | 6% static | – | – | 50% | on demand | 1:20 | $2,200 |
| EVER | Evercrest Static Instant 100K | 5% static | 3% | 20% | 80% | 14 d | 1:20 | $1,699 |
| PROPR | Propr 1-Step Max 50K, DLL on | 5% static; target 10% | 3% | – | 80% | on demand | 1:40 | $495 |
| VELO | Velotrade Classic 1-Step 100K | 7% static; target 10% | 4% | – | 80% | on demand | 1:20 | $499 (assumed) |
| TPL-H | template: instant 6% static, balance-based | 6% | 4% | 20% | 80% | 14 d | 1:20 | $1,000 |
| TPL-C | template: 2-step 8/4, 8% static, balance-based | 8% | 4% | – | 90% | 14 d | 1:20 | $500 |

## Stage 1: does the rule structure itself pay? (zero-edge strategy)
Strategy R (random brackets): each trading day, one entry at a random minute 09:35–14:30 New York time, random
direction (seeded), stop S points, target k·S points, exit at 15:55 if neither is hit; same-bar stop and target →
stop. Grid S ∈ {15, 30, 60}, k ∈ {1, 2, 4}, risk per trade ∈ {0.5%, 1%, 2%} of account size (≤ daily limit),
20 seeds. Window 2016-01..2026-10. Statistic: median over seeds of $/yr (worse leverage case is the product's own cap).
Reported per product: the best cell's median $/yr and share of seeds positive. **Kill-only use:** this stage decides
nothing on its own. If no product has a cell with median > 0, the structure does not pay by itself, and a new strategy
must carry its own edge (Stage 2 judges that).
Inputs known at each decision: entry minute and direction from the seed (fixed before the day); size from risk %.

## Stage 2: three new strategies, fixed in advance (published index anomalies, no parameter search)
- **N1 overnight long:** buy US100 at 15:55 NY, sell at 09:35 next session, every session.
- **N2 overnight long in uptrend:** as N1, only when the 15:55 price is above the 200-session average of 15:55 prices
  (known at entry).
- **N3 turn of month:** buy at 15:55 on the last trading day of the month, sell at 15:55 on the 3rd trading day of the
  new month.
No stop (time exits); MAE/MFE from 1-minute bars while held (gaps included). Size = notional exposure L × account size,
L ∈ {0.5, 1, 2, 3, 5, 10}, capped at the product's leverage. Costs: 1.5 pts per round trip per micro-equivalent + swap.
Windows: L chosen on **2016-2020** (best ROI with $/yr ≥ 0); then **2021-23** and **2024-26** read once.
**PASS (per strategy × product):** 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49%, 2024-26 at 2× cost > 0, both
neighbouring L steps > 0 in 2024-26, and the same strategy on own capital (no prop, L = 1, 2016-26) has a positive
return net of costs (an edge that exists without the firm). Context also reported: swap at 0%.
Inputs known at each decision: entry/exit clock times fixed; N2's filter uses prices up to entry; L from 2016-20 only.
A PASS then goes to the firm's own pages (overnight/weekend holding allowed, swap rate, Malaysia, EAs) and the rules gate.
