# PREREG 2026-11-30: combined cash plan (Topstep + LucidFlex + #529 $5K pilot)

**Question.** Jx's plan is one Topstep 50K Consistency account, then one LucidFlex 50K, plus a $5K #529 pilot. How much cash can the
**whole setup** be down at once, starting in any month? The ~$6K figure so far just added each part's own worst. Timing and offsetting
gains between the parts were never modelled.

**Parts (each as already validated, no parameter changes):**
- **Topstep 50K Consistency path:** the corrected real-time model, $900 risk (`AUDIT_PRE_LIVE` product).
- **LucidFlex 50K, DLL on, $80.50:** EOD drawdown ignoring open P&L (the 2026-11-27 qualifying model), $1,200 daily loss limit, as in
  `scripts/audit_all_prop_20261126.py`.
- **#529, $5K pot** (per-fill cap $500), harsh fills, on **Binance USD-M 2020–26.** This is the longer stress path; HL covers only
  2024–26.

**Starts:** monthly, 2020-01..2025-10.
- Each part starts on the same date. Cash P&L is cumulated on a daily grid: prop from its recycle timeline (net after fees), #529 from
  its daily P&L.

**Report** (combined and each part alone, same starts):
- deepest combined cash loss: median, 1 in 4, 1 in 10, worst;
- 12-month combined net: median and share losing;
- the sum of the three parts' separate deepest losses (the naive figure), for comparison.

**Recommendation rule (set now):** cash to set aside = the combined 1-in-10 deepest loss, rounded up to the next $500. Also state the
worst case. The $5K #529 pot itself is extra; the deepest loss is measured against all money put in.

```
uv run python -m scripts.cashplan_20261130 | tee docs/jx_runs/cashplan_20261130.txt
```
