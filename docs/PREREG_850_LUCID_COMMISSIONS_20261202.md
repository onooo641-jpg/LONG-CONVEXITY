# PREREG #850 (2026-12-02): Lucid's real commissions, and minis + micros instead of micros only

**Found (Lucid, "Approved Products and Commissions", 11508978, captured in `data/public/help_sitemaps.json.gz`):** per
side, MNQ and MES $0.50; NQ and ES $1.75. So:
- a micro costs $1.00 round trip (the model charges $1.24);
- a mini costs $3.50 round trip, the same exposure as 10 micros ($10.00).

#829's trades are sized in micros (about 10–22 per trade), so most of a trade's commission could be saved by sending the
whole-mini part as minis.

**Variants (#829's book; only the commission changes: net = gross − cost):**
- **0:** model as is ($1.24 per micro).
- **A (correction, no bot change):** micros only at Lucid's $1.00.
- **B (bot change):** n micros sent as floor(n/10) minis at $3.50 + (n mod 10) micros at $1.00. The exposure is
  identical, so gross P&L and open-loss figures are unchanged.

**Model:** #843 move-live (variant A) with the #842 ladder, 5 Lucid accounts, touch and through fills, JUDGED and
HOLDOUT. Lucid's scaling plan counts 1 mini as 10 micros, which the ladder already does.

**Rules:**
- A replaces the Lucid own-stream headline (it is Lucid's stated price).
- **Build B in the bot** if B ≥ 1.10 × A on JUDGED (touch) and B > A on HOLDOUT.

```
uv run python -m scripts.lucid_comm_850_20261202 | tee docs/jx_runs/lucid_comm_850_20261202.txt
```
