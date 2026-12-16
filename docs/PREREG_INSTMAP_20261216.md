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
