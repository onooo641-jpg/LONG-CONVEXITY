# Batch D2 (durable track, #678–#679): prop recycling bought only at sale prices — pre-registered 2026-11-28, before running

**Why:**
- Prop recycling is the durable core: a structural payer, backtested 2016–26.
- Sales are routine: Apex runs 90%-off codes every 1–2 months, and the Nov 2026 Black Friday banners show 50–85% off (FFN 70%,
  Phidias 85%; research notes, sponsored sources).
- The audit (`audit_all_prop_20261126`) priced every firm at list price. This batch asks:
  - how much the qualifying firms gain if every evaluation is bought at a sale price;
  - whether firms that failed at list price (TTP Prime, DayTraders, and LucidDaily with EOD funded) qualify on discount.

**Model:**
- `audit_all_prop_20261126.py`'s `price()` and its VERIFIED rule set (each firm's own stated rule; bot orders at signal time;
  2016–26 NQ; loss limit on open P&L unless the firm states EOD), unchanged except:
  - `one_time_price` × (1 − d) for one-time-priced firms;
  - Topstep (subscription) left at list price, because discounts cover only the first month.
- **Resets and activation stay at list price** (sales usually exclude them).
- The qualification bar is the audit's: real ≥ 50% of Topstep Standard at list price, coin-flip median ≥ $5,000, worst dip no worse
  than 1.5 × Topstep's.

| # | Scenario |
|---|---|
| 678 | every evaluation bought at **50% off** |
| 679 | every evaluation bought at **70% off** |

**Reported:** real net 2016–26, coin-flip median and share positive, and worst dip for each firm row, with the gain over list price.

**Honesty:** buying only during sales means waiting between accounts. The model assumes a sale price is available whenever an account
is restarted; that is optimistic if sales are monthly. It is a ceiling, not a forecast.

**Script/output:** `scripts/batch_d2_20261128.py` → `docs/jx_runs/batch_d2_20261128.txt`, re-run identical.
