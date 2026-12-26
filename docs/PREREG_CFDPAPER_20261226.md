# CFDPAPER (26 Dec 2026): the published rule and a public re-test on our data (diagnostic, no settings change)

Jx: what happened in the public re-tests? Sources read in full: mql5.com/en/blogs/post/776235 (T. Krueger, 25 Sep 2026) and quantconnect.com discussion 21814 (L. Marx).
- **Data:** our NQ 1-minute bars, Jan 2015 - Jun 2026 (their period), plus 28 Oct 2026 for our bot.
- **Paper's rule:** direction of the 09:30-09:34 candle, enter 09:35 open, stop at the other side of that candle, target 10 x risk, out 15:55 (theirs: session close). Gross; then 2.5 points a round trip on trades with risk of at least 5 points, as Krueger did.
- **Our bot:** same data, cost 0.0075% of price (ours) and 2.5 points (theirs); all mornings and clean mornings.
- **Reading, fixed now:** our data and code agree with the outside test if the paper's gross average is within 0.05 of his +0.131 and the net within 0.05 of his +0.002. For our bot: years 2015-17, 2018-20, 2021-23, 2024-26 shown whatever they are.
- **Known at each decision:** candle and range before entry; median range of the 20 previous days; clean/messy from 09:30-09:36. The minimum risk is known at entry.
Command: `uv run python -m scripts.cfdpaper_20261226`

## Result (repeated identically, `docs/jx_runs/cfdpaper_20261226.txt`)
**Agrees with the outside test:** paper's rule gross +0.142 (his +0.131), net of 2.5 points +0.001 (his +0.002), random direction beaten by 0.087 (his 0.124). Our bot, all mornings 2015-26: +0.148 (t 2.9) at our cost, -0.017 at a flat 2.5 points; from 2021: +0.16 to +0.20 at 2.5 points. 2015-17 is the dead stretch at both (+0.03 / -0.38). Clean mornings 2015-26 +0.392 / +0.223, but that filter was chosen on these years. A flat 2.5 points is harsh before 2020 (index at 4,500 to 9,000) and close to our cost today (2.1 points at 27,800).
Marx (QuantConnect): opening-range stop orders with a volume filter: +16.8% a year 2020-26, -4.0% a year 2015-19, largest loss 31.7%; best ten trades = 66% of profit.
