# FREECUP (29 Dec 2026): the same trade, placed by hand, in Audacity's free monthly competition

Jx: "... reduce capital needed ..." A free entry needs none. **Why look again:** CFDDUO dropped free competitions on 24 December in one line ("the leader is up 325%"). The FINAL standings were not read then. Read today (audacity.capital/trading-competition/<month>):
| Place | Prize (Ability Challenge, 2-Step) | Sep 2026 | Oct | Nov |
|---|---|---|---|---|
| 1 | $200K account | +138.2% | +71.2% | +155.5% |
| 2 | $100K | +66.5% | +63.4% | +98.3% |
| 3 | $50K | +40.0% | +52.7% | +81.8% |
| 4 | $25K | +37.3% | +47.6% | +65.3% |
| 5 | $10K | +32.2% | +46.0% | +49.5% |
| 6 / 7 / 8 | $5K | +26.5 / 24.8 / 22.9% | +44.3 / 41.8 / 38.6% | +36.8 / 32.7 / 31.6% |
| 9 / 10 | $5K | +16.9 / 13.1% | +28.1 / 24.6% | +31.2 / 25.9% |
Stress: the live December list, not yet cleaned of people who break a rule: +237, 221, 99, 97, 88, 81, 75, 57, 51, 50%.

**Search gate.** New: yes (final standings). Access: "open to traders worldwide aged 18+", Malaysia not excluded. Payer: the firm's advertising. Cost: $0. Repeats: every month since at least September. Data: the standings above, Nasdaq minutes. Replay: below.
**Rules (official page):** $100K practice account for one calendar month, free, one account per person; 5% daily and 10% maximum loss; at least 5 trading days; best day at most 50% of the total net profit; at most 5 lots on an index ($10 a point each, read on Audacity's own test login = $50 a point); overnight, weekend and news allowed; ranking by net profit; identity check for winners. **"EAs and bots are not; every trade is placed by you."** So no bot of any kind: Jx would place each trade by hand.

**Rule.** Every evening: at 09:36 New York plus L minutes (L = 1 main, 2 shown) buy if the 09:30-09:35 candle closed up, sell if down. Stop S (0.125 x median range of 20 days), target k x S, both set as orders. A trade still open is left overnight and closed by hand at 09:25 New York the next trading day. Size: the smallest of 5 lots, R% of the start balance at the stop, and what is left above the 10% floor.
Grid: k 4, 6, 8, 12; R 2.4, 3.5, 4.5%; every morning or clean mornings only (24 rules).
**Costs:** spread 2.2 + commission 1 point at today's 27,700, stops 1.25 points worse, overnight 0.02% a night (3 nights over a weekend). Edge: winners scaled to 57% of the measured edge, as everywhere.
**Known at each decision:** the 09:35 close, the last 20 ranges, the own balance.
**Sample:** every run of 21 trading days (start each day), 2016-23, 2024-26, 2010-15. Result = net profit if no limit was touched, 5 days traded and the best-day rule kept, else no place. Place = how many of the finished months' real scores are higher; average over September, October, November.
**Worth of a prize:** what ONE Audacity 2-Step account brings until it is lost (today's settings and simulator, no re-buying), scaled with the account size.
**Stage 1 (2016-23):** the rule with the most value a month. KILL if under $100 a month or the chance of a top-10 place is under 5%.
**Stage 2 (2024-26 and 2010-15, that one rule):** offered to Jx as a free extra only if value is at least $100 a month and the top-10 chance at least 10% in 2024-26, and value above $50 in 2010-15; also shown: December's scores, two minutes late, prizes above $50K counted as $50K.
Not a change of the $10K plan: it is a second, free account, and it costs a few minutes by hand every trading evening.
Command: `uv run python -u -W ignore -m scripts.freecup_20261229 value | s1 | s2` -> `docs/jx_runs/freecup_*_20261229.txt`

## Result (29 Dec): KILLED at stage 1
One won $10K account pays 613 (2016-23) / 632 (2024-26) on average until it is lost.
Best rule by value (target 12 stops, 3.5% risk, every morning): worth $145 a month on paper, but a top-10 place only 4.8% of months (limit 5%): on average one prize in about 21 months, with a trade by hand every evening. Only 5% of months keep all rules with a profit.
The highest chance of a place among the 24 rules is 9.8% (8 stops, 2.4%, clean mornings), worth $82 a month. Stage 2 was not run. The row table was checked by hand against raw prices on one day. Output: `freecup_20261229.txt`.
