# PREREG #855 (2026-12-02, information): #829's streams on LucidDirect 50K instead of LucidFlex

- LucidDirect is instant funded (no evaluation) and shares Lucid's 5-account cap.
- Lucid's pages (12890148/164/178/185/192):
  - 20% consistency per payout cycle;
  - profit goal $3,000, then $2,500;
  - EOD drawdown $2,000, locking at +$100;
  - fixed DLL $1,200.
- Model: `LUCID_DIRECT50` (scripts/radar_models2.py) with `realtime_mll=False` (EOD, as LucidFlex); prices $299 and
  $360.50; DLL $1,200 as a per-trade cap.
- Plain `recycle()` per account (no move-live model), compared with LucidFlex on the same plain model ($14,951/yr).
- Information: worth a support question only if LucidDirect ≥ LucidFlex.

```
uv run python -m scripts.luciddirect_855_20261202 | tee docs/jx_runs/luciddirect_855_20261202.txt
```
