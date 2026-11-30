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

## Result (2026-11-30; `docs/jx_runs/cashplan_20261130.txt`, re-run identical)
70 monthly starts, 2020-01..2025-10.

| Deepest cash loss | Median | 1 in 4 | 1 in 10 | Worst |
|---|---|---|---|---|
| Topstep 50K Consistency | −$743 | −$1,101 | −$1,591 | −$2,340 |
| LucidFlex 50K | −$446 | −$853 | −$1,308 | −$1,498 |
| #529 $5K (Binance, harsh) | −$237 | −$738 | −$1,050 | −$2,474 |
| **Combined** | **−$588** | **−$1,449** | **−$2,010** | **−$3,355** |
| Naive sum of the parts | | | −$3,164 | −$4,699 |

**12-month net (median / share losing / worst):**

| Part | Median | Losing | Worst |
|---|---|---|---|
| Topstep | $3,031 | 24% | — |
| LucidFlex | $3,498 | 13% | — |
| #529 $5K | $5,796 | 4% | — |
| **Combined** | **$16,313** | **6%** | **−$2,208** |

**Recommendation:**
- Set aside **$2,500** in cash (the combined 1 in 10 is −$2,010, rounded up to $500), plus the $5K #529 pot.
- The worst case is −$3,355.
- The parts offset each other: the combined 1 in 10 is about two-thirds of the naive sum.

**Caveats (known, not modelled):**
- **CrossTrade Pro for Lucid ($49/month)** is not in the LucidFlex model: −$588 a year from the combined net. It deepens the loss by
  at most about $49 × the months to the deepest point; allow **+$500** of reserve.
- **These are 2020–25 starts only** (the #529 Binance data starts in 2020). Topstep's weaker 2016–19 starts made its own 1 in 10
  −$2,813 across 2016–25.
- **#529 here uses Binance prices as a stress path.** Live trading would be on HL or dYdX.
- **This is the backtest.** Live fills are checked by the forward tests.
