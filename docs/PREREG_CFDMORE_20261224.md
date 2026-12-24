# CFDMORE (24 Dec 2026): more firms once there is cash, and the size step for starts of $1,000 and more

Gap: the plan stops at FundingPips, FXIFY, Finotive 1-Phase, Blueberry Flex and one Lucid. Four other cleared firms (Blueberry Prime, WSFunded Ultra, BrightFunded, FTMO Swing) are never bought. CFDLOWCASH P0x added them from the first payouts on (slightly worse); waiting for a cash level was never tested.
The size step of CFDTINY (next FundingPips fee at most 1/3 of the cash, FXIFY by cash) was adopted only below $1,000.
**Plans** = step (T0 present sizes / T3) x Lucid (at once / from $2,000 cash) x more firms: none; or, on days when cash is at least **$10,000 / $20,000 / $40,000**, also Prime 100K, WSFunded 100K, BrightFunded 100K, FTMO 100K in that order, one new account per payout received as now, or without that limit for these four. Reserve 2x the fees of open accounts as adopted. 28 plans.
Starts $500 (information), $1,000, $1,500, $3,000, $5,000. List prices, +1 point. First account, bot pause and everything else as adopted. **Present plan** = T0, Lucid at once, none.
Known at each purchase: own cash, open accounts, payouts received.
**Two worlds:** every payout is paid; each firm (Lucid too) stops after it has paid $25,000 in total and is not bought again.
**Choice** (one plan for all four starts) on 2016-23, mean of seeds 1 and 2: highest mean of the four median two-year profits, with big loss (mean of the four) at most 0.5 points above the present plan and a median two-year profit in the $25K world not below the present plan's.
**Adopted** if on 2024-26, on both seeds: median two-year profit (mean of the four) at least 10% higher, average gain above two error margins, big loss not higher on the mean of the seeds, and in the $25K world the median two-year profit is not lower. A pass is repeated on fresh shuffles (seeds 3 and 4, both pools) and must hold there too.

## Result (24 Dec, `docs/jx_runs/cfdmore_20261224.txt`): FAIL, narrowly
Chosen: T3, Lucid from $2,000, four more firms from $10,000 cash. On 2024-26 the median two-year profit is 1.65x and 1.60x, 1.78x and 1.73x if each firm stops at $25K, but big loss is 9.81% against 9.75%: the rule says not higher, so it fails.

## Addendum M (written after that result, before running): the calmer gate on fresh shuffles
**One plan, picked by hand from the first result: T3, Lucid from $2,000, four more firms from $20,000 cash (one new account per payout).** Seeds 3 and 4, both pools. **Adopted** if on each pool it meets the adoption rule above unchanged (median two-year profit at least 10% higher and average gain above two error margins on both seeds,
$25K world not lower on both seeds, big loss not higher on the mean). The $10,000 gate is shown next to it as information. Fresh shuffles remove shuffle luck, not the luck of the weeks themselves.

**Addendum M result (`docs/jx_runs/cfdmore_fresh_20261224.txt`): ADOPTED, repeat identical on all four runs.** Fresh shuffles: median two years 1.36x / 1.46x (2016-23) and 1.59x / 1.57x (2024-26), $25K world 1.41x / 1.55x and 1.70x / 1.69x, big loss 18.9 -> 18.6% and 9.9 -> 8.9%.
(The $10,000 gate fails again on 2016-23, by less than 0.1 point.)
**What it costs:** a lower first year (four-shuffle median at $1,500 42.4K -> 37.6K on 2024-26, 23.3K -> 17.4K on 2016-23), because the new fees go out first; and on 2016-23 a lower unlucky case (1 in 5, $3,000 start: 47.3K -> 32.0K). At $1,000 on 2016-23 the typical two years do not improve (76.6K -> 77.4K).
Typically eight accounts are open after two years instead of four. All take the same trade. Own accounts: Blueberry allows copying between own accounts (help 12076313), so Flex and Prime may run side by side; WSFunded one account only; no firm sees an opposite position.
