# PREREG INSTMAP (2026-12-16): which instant-funding rule shapes pay a zero-edge strategy

Jx (2026-12-16): "investigate more options". OFP showed instant CFD rules can pay even random trading. Before hunting
firms, map which rule shapes do, so any firm found can be priced from its rules at once.

**Data/trades:** CFDNEW random brackets on US100 (NQ 1m), one entry per day 09:35-14:30 NY, random side, stop S,
target k·S, exit 15:55; 1.5 pts cost, 1:20; seeds 1-10; (S,k) ∈ {(15,4),(30,1),(30,2),(60,2)}; risk 1% and 2%.
Inputs known at decision: entry time/side random (known at entry), size from fixed risk (known at entry).
**Simulator:** the independent one (`scripts/cfdnew_indep_20261216.py`, Addendum G), confirmed against the engine.
**Grid (100K, 80% split, floor resets after each payout):** static floor {4,5,6,8,10}%; daily {3,4,5%, none};
consistency (best day ≤ x of profit since last payout) {none, 20%, 35%}; review every {7,14,30} days; minimum
withdrawal {0, 1%, 5%} of size.
**Output per shape:** for risk 1% and 2%, (S,k) chosen on the 2016-20 median at fee $500; then the highest fee per 100K
at which the 10-seed median passes: 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49% (cash = median worst dip).
This is a map, not a pass: a firm matching a paying shape still needs the rules gate, bot policy, Malaysia access and
its payout record, then its own pricing.

## Result (`docs/jx_runs/instmap_20261216.txt`)
All 540 static-floor shapes have a passing fee for a zero-edge strategy (map, not a pass). Median highest passing fee
per 100K: floor 4% $1,200, 5% $1,250, 6% $1,300, 8% $1,800, 10% $2,100; consistency none $2,050 vs 20% $1,100; review
7/14 days $1,600 vs 30 days $1,200; the daily limit and minimum withdrawal barely matter at ≤ 2% risk. Firms found that
match a paying shape and allow own bots: The Funded Way (priced in `docs/PREREG_TFWPRICE_20261216.md`), Audacity FTP
(10% static, own EAs only, but "uncritical directional trading" banned and 35% consistency per PropFirmMatch), Sway
Funded (8%, 20% consistency, intraday trailing unless the free fixed add-on; 1 PFM warning), Blue Guardian (rules
conflict between sources; official pages 404). OFP is the other paying firm (decision with Jx).
