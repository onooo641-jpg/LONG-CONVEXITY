# FREE1K (30 Dec 2026): BrightFunded's free $1,000 challenge next to plan C

**Why:** it costs nothing and is always offered, so it can't need more own money. On 23 Dec it was set aside at the desk as "too small" without a calculation.
**Rules (help.brightfunded.com, article 15946298, saved page):** one phase, 10% target, at least 5 trading days, 3% daily limit, 6% loss limit that follows the highest open equity and stops at the start balance once +6% was reached; funded with the same limits; first payout 30 days after the first funded trade, then every 14 days, 80%, no smallest amount. One per person (my note of 23 Dec).
**Model:** the same trade as plan C, two-year histories, 57% edge, payouts cost $10 + 2%. The highest equity counts before a stop is hit, the lowest before a winner's high. 3 working days until the funded account opens, 4 until money arrives. Lot steps and news minutes are ignored (in its favour).
**Grid:** challenge risk 1 / 1.4 / 1.8 / 2.4%, funded risk 0.7 / 1 / 1.4 / 2%, every morning or clean mornings only (each part), money left in the account at a payout 0 / 3 / 6% (after +6% the limit sits at the start balance, so taking everything ends the account). A payout is asked for when at least $25 arrive.
**Known at each decision:** balance, limit, day count, the 9:30-9:36 move.
**Rule:** best average first-year money on 2016-23 (seeds 2821-2822) is shown on fresh histories (2823-2824) in both markets. **Not worth adding if it brings under $60 on average in the first year** (about 2% of plan C) in either market. It would be a second MT5 window every evening, and Jx wants one account.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.free1k_20261230` -> `docs/jx_runs/free1k_20261230.txt`

## Result (`free1k_20261230.txt`, repeat identical)
**Not worth adding.** The best of the 192 settings (challenge 1%, funded 2%, clean mornings only, 6% left in the account) brings $13.1 / $19.7 on average in the first year (full edge $17.2 / $25.5) on fresh histories, against the line of $60. It passes in 33 / 43% of the histories, but only 5 / 8% ever get a payout: the 6% limit that follows the highest equity ends most accounts before the 30 days are over.
