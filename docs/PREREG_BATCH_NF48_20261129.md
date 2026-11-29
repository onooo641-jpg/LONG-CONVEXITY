# PREREG Batch NF48 #778 (2026-11-29): #529 wick bids on Bursa Malaysia stocks

**Idea.** #529 (buy forced selling, exit the same or next day) is the only non-prop mechanism that has survived every regime tested
(D1, D4, D6, R-track). Bursa Malaysia small caps have documented **forced selling**: margin-account force-selling, share-pledge
liquidations by banks, and abrupt penny-stock collapses. Bursa is regulated, local and legal for Jx.
- **Execution:** day limit orders at a licensed Malaysian broker, placed before the open, manually or through a broker API where one
  exists (checked in Stage 0 after the result, only if it passes).

**Data:** Yahoo Finance daily OHLCV, split-adjusted, with dividend and split events (`.KL` symbols).
- **Universe:** every 4-digit Bursa stock code 0001–9999 that Yahoo serves (fetch job `ubatchnf48`).
- **Window:** 2015-01-01..2026-11-27.
- **Known bias:** Yahoo serves few delisted stocks (survivors). That biases a long rule **upward**, so a pass is forward-log only,
  and a fail is strong.

**Rule (#529 exactly, adapted to Bursa):**
- **#389:** bid at the previous close × 0.85, exit at that day's close.
- **#522:** bid at the previous close × (1 − clip(4σ30, 5%, 30%)), exit at the next close.
- A coin-day where both fill counts as #522.
- **Bids are rounded down to the Bursa tick:** RM0.005 below RM1; RM0.01 for RM1–10; RM0.02 for RM10–100; RM0.10 at RM100 and
  above.
- **Fill** if the low ≤ bid × (1 − through). The fill price is min(bid, open).
- **Pot:** $15K, per-fill cap $1,500, size ≤ 1% of the day's traded value (MYR → USD at 4.4).

**Data-quality rules (set now):**
- The previous close must be **≥ RM0.20**; below that the tick is ≥ 2.5% of the price.
- Contiguity on **trading days** (Bursa has holidays): the previous bar must be the stock's previous bar within 5 calendar days.
  #522 needs 31 bars in the last 45 calendar days, and its exit bar within 5 calendar days.
- **Day value** ≥ RM100,000 **and** ≥ 100 × the fill size.
- **Fills on a Yahoo split or dividend date are dropped**, and so are fills on the bar right after one.
- Pools with fewer than 60 bars are dropped.

**Costs:** per side, brokerage 0.10% + stamp duty 0.15% + clearing 0.03% = 0.28%.
- **Harsh case:** price must trade 2% through, costs × 3.
- **Base case:** 0.5% through, costs × 1.

**Stages** (harsh fills):
- **Stage 1 (kill-only):** 2015–2021. KILL if n ≥ 30 and the mean ≤ 0.
- **Stage 2:** 2022-01-01..2026-11-27. **PASS** needs all of:
  - n ≥ 30, mean ≥ +0.3%/fill, t ≥ 2, ≥ $3,000/yr, positive without the best day;
  - **durability:** no calendar year 2015–2026 with ≥ 20 fills has a harsh mean below −1%.
- A pass leads to a forward log first (survivorship), then a broker check.

**Diagnostics (reported, not part of the verdict):**
- top-10 fills' share of P&L;
- results by year;
- share of fills that filled at the open (gap-down opens);
- the base case.

```
uv run python -m scripts.batch_nf48_20261129 | tee docs/jx_runs/batch_nf48_20261129.txt
```
