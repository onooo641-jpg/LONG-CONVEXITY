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

## Result (2026-11-29; `docs/jx_runs/batch_r7_20261129.txt`, re-run identical): **SCALES** (+93% $/yr from $15K → $30K)

| Pot / per-fill cap (1% share) | Base $/yr (on pot) | **S5 harsh $/yr (on pot)** | S5 worst month | S5 max drawdown |
|---|---|---|---|---|
| $15K / $1.5K | $29,908 (199%) | **$16,415 (109%)** | −$1,827 | −$2,109 |
| $30K / $3K | $57,952 (193%) | **$31,648 (105%)** | −$3,656 | −$4,154 |
| $60K / $6K | $111,757 (186%) | **$61,364 (102%)** | −$7,289 | −$8,086 |
| $30K / $1.5K (cap not raised) | $39,058 | $21,600 | −$3,159 | −$3,159 |
| $60K / $1.5K | $51,903 | $31,138 | −$6,030 | −$6,030 |

- A 0.5% volume share changes $/yr by only 2–5%: fill sizes are cap-bound, not volume-bound, on daily volume.
- Raising the pot without raising the per-fill cap scales much less.
- Risk scales with size: worst month is about −12% of the pot in S5.

**Diagnostic (post-run, labelled; `scripts/batch_r7_diag_20261129.py` → `docs/jx_runs/batch_r7_diag_20261129.txt`, re-run identical):**
real wick depth on HL, from the 2026 hourly data (2026-04-26..10-31; 407 fills).
- Volume in the hours at or below the bid: p10 $30K, p25 $120K, **median $586K**, p75 $2.7M. 34% are one-hour wicks.
- A $6,000 fill fits within 10% of wick-hour volume on 85% of fills. With size ≤ 10% of wick-hour volume, $/yr is $75.2K vs $79.1K
  uncapped (95%) at a $60K pot. At $30K: $38.5K vs $39.5K.
- **Caveats:**
  - Wick-hour volume counts the whole hour, not only prints below the bid.
  - Only 7 months of HL hourly data.
  - Other bots compete for the same wicks.

**Reading:** on backtest and HL depth evidence, #529 scales roughly linearly to about $60K of capital, with drawdowns scaling too. The
forward test (N10) should be read per $ of capacity. If it confirms, Jx's capital choice ($15K vs $30K+) sets income at about
100–110% a year on the pot under harsh fill assumptions.
