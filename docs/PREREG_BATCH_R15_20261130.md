# PREREG Batch R15 #781 (2026-11-30): harsh-fill robustness of #529 on Extended, Backpack and Pacifica

**Why.** NF35's credible core (≈ $17K/yr, Hyperliquid-confirmed fills) sits on Aster, Extended, Backpack and Pacifica. R9 tested
only Aster (NOT ROBUST) and dYdX (ROBUST). Extended, Backpack and Pacifica have never been tested under harsh fills. This is
`docs/REEVALUATION_20261129.md` redirect step 2: scale #529 with more venue capacity.

**Rule:** #529 exactly as R9 (`f529`): costs (0.02%, 0.05%) per side, $15K pot, per-fill cap $1,500, 1% of volume. Same data files as
NF35 (`N35.venues()`), window 2024-02-01..2026-10-31 (each venue from its first data).
- **Base:** 0.5% through, costs × 1. **Harsh (S5):** 2% through, costs × 3.

**Hyperliquid-confirmed subset** (NF35 diagnostic definition):
- HL's same coin, same day, traded within 5% of the venue's low.
- Venue-only wicks (HL's low stayed more than 5% above the venue's low) are reported separately.
- Coins not on HL are also reported separately.

**ROBUST per venue if all hold:**
1. harsh mean > 0 and harsh $/yr ≥ 50% of base (R9's bar);
2. **the HL-confirmed harsh subset** has n ≥ 30 and mean > 0. A venue cannot pass on unverifiable venue-only spikes.
3. harsh $/yr ≥ $1,000. Below that a venue is not worth running.

**Also reported:**
- monthly correlation with HL #529 harsh;
- the share of harsh P&L from HL-confirmed fills.

```
uv run python -m scripts.batch_r15_20261130 | tee docs/jx_runs/batch_r15_20261130.txt
```
