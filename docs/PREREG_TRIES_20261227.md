# PREREG TRIES (2026-12-27): what each number of tries gives (information, no setting changes)
**Jx: "Find a way to reduce capital needed".** Measured, both periods, slow, 57% edge, seeds 1831-1834, 200 histories each: FundingPips $10K (1.4% / 1.4%) with 1 or 2 tries; first $60.06 (XMAS22), second $67.76 (reset within 7 days) and $77 (new account); WSFunded Ultra $10K with 1-3 tries at $39.50 (its 50% code, assumed to work each time, the kindest case). Stop when the tries are used up before a payout. After the first payout everything goes on at list price.
Shown: money needed, payout chance, typical day and amount, year-1 average and typical, chance of ending year 1 below zero. The first payout at FundingPips stays at 80% here.
**Better only if** less money needed AND payout chance and year-1 average not lower than FundingPips with two tries.
Command: `COSTLIM=1 uv run python -u -m scripts.fp_tries_20261227`

## Result (repeated identically)
FundingPips two tries $128 (discount + reset): 63.2% / 74.1%, year-1 average $2,808 / $3,500. Every cheaper plan gives a lower chance and a lower average: one try $60 39.6% / 46.2%; WSFunded at half price 2 tries $79 46.1% / 54.0%, 3 tries $118 58.5% / 68.0%. None is 'better only if'.
