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

## Result (2026-11-28; `docs/jx_runs/batch_d2_20261128.txt`, re-run identical)

| Firm row (each firm's stated rule, bot) | List: real / coin flip / dip | 50% off | 70% off |
|---|---|---|---|
| Topstep 50K Consistency (subscription; not discounted) | $39,949 / $7,699 / −$3,862 ✔ | same | same |
| LucidFlex 50K (EOD) | $40,545 / $21,522 / −$4,108 ✔ | $42,799 (+$2.3K) ✔ | $43,700 (+$3.2K) ✔ |
| LucidDaily $85.40 (EOD eval, intraday funded) | $35,798 / $8,115 ✔ | $38,402 (+$2.6K) ✔ | $39,444 (+$3.6K) ✔ |
| LucidDaily $165.20 (EOD both) | $44,558 / $10,241 / **−$7,269** ✘ | $48,854 ✘ (dip −$6,691) | $50,572 ✘ (dip −$6,459) |
| **TTP Futures Prime 50K** | $27,843 / **$4,554** ✘ | **$30,813 / $6,980 / −$4,790 ✔** | $32,001 / $7,994 ✔ |
| DayTraders EOD 50K | $40,161 / **−$3,389** ✘ | coin flip −$543 ✘ | coin flip +$549 ✘ |

**Reading:**
- Sale prices add **$2–6K over ten years** per firm path. That helps, but it does not change the plan.
- **TTP Futures Prime moves from fail to QUALIFIES at 50% off** (coin flip $4.6K → $7.0K). If TTP runs a ≥ 50% sale, it becomes a
  fourth qualifying firm.
- DayTraders stays a fail: its coin flip is near zero even at 70% off, so its result depends on the strategy rather than the
  structure.
- **Ceiling caveat:** this assumes a sale price at every restart. Monthly sales mean some waiting.

**Jx (2026-11-28) after this result:** "Prop recycling doesn't count." D2 is recorded for the prop workstream; it does not count for the durable non-prop track.
