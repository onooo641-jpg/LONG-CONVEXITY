# CFDPAPER (26 Dec 2026): the published rule and a public re-test on our data (diagnostic, no settings change)

Jx: what happened in the public re-tests? Sources read in full: mql5.com/en/blogs/post/776235 (T. Krueger, 25 Sep 2026) and quantconnect.com discussion 21814 (L. Marx).
- **Data:** our NQ 1-minute bars, Jan 2015 - Jun 2026 (their period), plus 28 Oct 2026 for our bot.
- **Paper's rule:** direction of the 09:30-09:34 candle, enter 09:35 open, stop at the other side of that candle, target 10 x risk, out 15:55 (theirs: session close). Gross; then 2.5 points a round trip on trades with risk of at least 5 points, as Krueger did.
- **Our bot:** same data, cost 0.0075% of price (ours) and 2.5 points (theirs); all mornings and clean mornings.
- **Reading, fixed now:** our data and code agree with the outside test if the paper's gross average is within 0.05 of his +0.131 and the net within 0.05 of his +0.002. For our bot: years 2015-17, 2018-20, 2021-23, 2024-26 shown whatever they are.
- **Known at each decision:** candle and range before entry; median range of the 20 previous days; clean/messy from 09:30-09:36. The minimum risk is known at entry.
Command: `uv run python -m scripts.cfdpaper_20261226`
