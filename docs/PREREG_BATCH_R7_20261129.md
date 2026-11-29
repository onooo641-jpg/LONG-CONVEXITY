# Batch R7 (robustness track, #759): #529 capacity curve — how $/yr scales with pot size and per-fill cap on Hyperliquid 2023–26 — pre-registered 2026-11-29, before running

**Why:**
- Every #529 figure assumes a $15K pot and $1,500 per fill (≤ 1% of the day's volume).
- Jx's target is ≥ $10K/yr. The decision "how much capital to allocate" needs the curve: does $/yr scale with capital, or does
  volume cap it?

**Grid (HL 2023-06..2026-10, `uncharted_385_candles`, HL costs 0.015% + 0.045%):**
- pot $15K / $30K / $60K;
- per-fill cap $1,500 / $3,000 / $6,000;
- volume share 1% (registered) and 0.5% (stricter).

**Fills:** under R1's harsh scenario S5: 2% through, costs × 3. Also the base (0.5% through, costs × 1) for reference.

**Reported per cell:**
- $/yr;
- return on pot;
- worst month;
- max drawdown on monthly P&L;
- share of fill-days where the pot cap binds.

**Reading rule (no pass/fail; this informs sizing):**
- "Scales" if doubling the pot from $15K to $30K, with the cap doubled, raises S5 $/yr by ≥ 50%.
- "Capped" if it raises it by < 20%.

**Script/output:** `scripts/batch_r7_20261129.py` → `docs/jx_runs/batch_r7_20261129.txt`, re-run identical.
