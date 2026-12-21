# PREREG CFDREGIME (2026-12-21): regime-based risk sizing (entry and exit rules unchanged)

**Question (Jx pasted a research plan: "regime-based risk adjustment", after portfolio allocation).** Already covered:
per-account risk (CFDBOOST/CFDLEVER, adopted), state/loss-based sizing (CFDLEVER, rejected; adding size after losses is
banned at Finotive/FunderPro/WSFunded), other US indices (CFDMORE-B, CFDBOOST: never chosen), account size/leverage
(CFDSIZE), payout cycles (CFDADDON), ~100 firm programs screened. New: vary the trade's risk by a market regime known
before entry, never by the account's own results.

**Regimes (all known at 09:36 NY, computed from bars before the entry):**
- V (volatility): today's 20-day median RTH range / median of that value over the previous 250 sessions.
- T (trend): 20-session efficiency of RTH closes, |C[t-1] - C[t-21]| / sum of |daily close changes| over those 20.
- D (drive): |09:35 close - 09:30 open| / S (how strong this morning's drive is).
Each day is put in a tercile by thresholds from that feature's own earlier days only (expanding, from 250 prior days;
before that, multiplier 1).

**Variants (7):** BASE; for each of V, T, D: "up" = low/mid/high terciles x0.5/x1/x1.5 risk, "down" = x1.5/x1/x0.5.
Same multiplier in challenge and funded. FundingPips: multiplier capped at 1.0 (its 1%-per-idea guideline). Leverage
caps as in the engine.

**Accounts, data, costs, engine, timing:** as CFDEXIT2: six CFD accounts at v1.27 settings, NQ 1m bars 2016-26, cost x2,
CFDLEVER firm simulator (bars). The multiplier is fixed at entry from the regime value; nothing after entry is used.

**Decision per account (same as CFDEXIT2):** choice by the best mean of the 3 worst years 2016-23; Stage 1 PASS only if
not BASE and 2024-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x BASE, cash <= 1.25x BASE. A pass goes to the 2024-26
tick replay (bot quote rule, >= 1.05x real-fill $/yr) and a compliance read before any bot change.

**Output:** `uv run python -u -m scripts.cfdregime_20261221` -> `docs/jx_runs/cfdregime_20261221.txt`.
