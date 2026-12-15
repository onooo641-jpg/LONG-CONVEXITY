# PREREG PROPROI2 (2026-12-15): the 7 approved prop products' ROI, re-run on today's corrected Z book

**Why.** Jx asked: "show me the 7 prop firms and their ROI".

The 7 are the products in `docs/jx_runs/prop_roi_20261125.txt`:
- LucidDaily promo
- TTP Prime
- DayTraders EOD
- Topstep Consistency
- Topstep Standard
- LucidFlex
- TradeDay

Those figures predate the corrections made since: the open-P&L / EOD breach audit, AUDITW's stop look-ahead fix,
certain-only fill bar, and 1-minute-late entry. This re-run uses the current book.

## Book
`C875._book(C875._bars(), {}, 1300, late=True)`: Z at our $1,300 risk, certain-only fills, 1 minute late, each firm's
own commission as already modelled in its rules.

## Rules
The same rule objects as `prop_roi_20261125.py` (`portfolio_my_20261123.P` and `radar_price.MODELS`), with one change:
the breach basis follows BREACHAUDIT (2026-12-09).
- **Closed balance** (`realtime_mll=False`): Lucid (Daily, Flex) and TTP.
- **Live open P&L:** Topstep, DayTraders and TradeDay.

**DLL** where the product has one (DayTraders $1,250, LucidFlex $1,200): applied on open loss with `PC.capped_mae`.

**Policy:**
- LOCK_FIRST where the funded floor locks.
- IMMEDIATE otherwise, as in the original script.

## Output (one account, run sequentially with `recycle()`)
**Windows:**
- 2024-01..2026-10 (headline)
- 2016-01..2026-10 (context)

**Per product:**
1. Net $/yr.
2. Fees per year.
3. ROI on fees = net ÷ fees.
4. Worst dip: the cash needed, i.e. the deepest fall of monthly cumulative net below its running peak, starting from 0.
5. Return on cash = net per year ÷ |worst dip|.
6. Evaluations bought and payouts.

Platform fees (CrossTrade/API) and FX are not deducted, as in the original table. The note gives them.

**Status column:** current rules-gate notes, i.e. what changed since November. Descriptive; re-run only if it backs a
decision. Output: `docs/jx_runs/proproi2_20261215.txt`.

## Result (2026-12-15)
`docs/jx_runs/proproi2_20261215.txt`. 2024–26, Z $1,300, one account, net $/yr / ROI on fees / return on cash:

| Product | Net $/yr | ROI on fees | Return on cash |
|---|---|---|---|
| LucidDaily promo | +$8,813 | 356% | 543% |
| TTP Prime | +$6,636 | 309% | 332% |
| LucidFlex | +$5,626 | 263% | 346% |
| Topstep Consistency | +$2,440 | 73% | 115% |
| DayTraders | +$1,238 | 41% | 28% |
| TradeDay | +$1,144 | 43% | 30% |
| Topstep Standard | +$1,083 | 33% | 26% |

The closed-balance firms (Lucid, TTP) are 3–8× the live-breach firms.

**Caveats:**
- LucidDaily and TradeDay are not re-checked in the current rules gate.
- TTP has a Malaysia access risk (SC alert, ISP block; Jx accepts DNS).
- Descriptive; not re-run.

**Correction note (same day, after reading DAILYZ 2026-12-11).** The LucidDaily row uses November's simple rules
object. It does not model LucidDaily paying out everything above the buffer, which leaves a $2,000 cushion after
each payout and so causes more busts.

The dedicated full-pipeline test DAILYZ priced LucidDaily for Z at $5,601/yr in 2024–26, against $5,794 for
LucidFlex, and worse in 2016–23, and killed it. DAILYZ stands. The LucidDaily row here is optimistic and must not be
used.
