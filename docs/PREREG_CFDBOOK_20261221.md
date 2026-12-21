# PREREG CFDBOOK (2026-12-21): combined cash and $/yr when all CFD accounts run together (measurement, no pass/fail)

**Question (Jx's pasted plan, avenue 1 "portfolio-level risk allocation").** The dashboard's "most cash needed" is per
account (the deepest hole of one account started on 2021-01-01). Every account trades the same US100 signal, so their
losing stretches line up. What is the real combined cash need, and the combined $/yr, for one account at each firm?

**Accounts and settings:** the six CFD accounts at current v1.27 settings as on the dashboard (CFDQUOTE "after"
settings; FunderPro with its funded 20% margin cap = leverage 6, CFDREGIME Addendum A). Funded Squad uses a separate
corrected engine and is added at its own dashboard cash ($8,019) as an upper bound.

**Engine/data:** CFDLEVER `evaluate` path on the 2024-26 US100 tick replay with the bot's quote rule
(`data/public/cfdlever_us100_eaquote.csv`; bars before 2024), cost x1: the dashboard's numbers. The firm simulator's own
cash events (fees, resets, payouts) per account are merged by time.

**Outputs, per window (2021-01-01..2026-10-29 = the dashboard's cash window; 2024-01-01..2026-10-29; 2016-01-01..
2020-12-31):** sum of single-account cash needs vs the combined deepest hole; combined $/yr (must equal the sum of the
accounts). Also the combined hole when every account starts on the first trading day of each month 2021-01..2025-12
(median and worst). No decision depends on this; it sets the cash figure on the dashboard.

**Run:** `CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m
scripts.cfdbook_20261221` -> `docs/jx_runs/cfdbook_20261221.txt`; re-run for identical output.
