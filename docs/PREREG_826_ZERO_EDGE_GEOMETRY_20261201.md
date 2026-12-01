# PREREG #826 (2026-12-01): which trade shape do the firms' rules pay best when trades have no edge? (descriptive)

**Why.**
- #822 and #824 showed that the target size decides whether an account passes Lucid's 40% rule.
- This study measures the firm's subsidy as a function of trade shape alone. No strategy's results are used, so the answer
  cannot be data-mined.
- It fixes the shape any future own strategy should use.

**Synthetic trades.**
- Dates and times: the friend's real filled trades 2016-01..2026-10 (2,185 trades, about 200 a year). Only the calendar is
  used.
- Outcome of each trade: a win of +k × $900 with probability 1/(1+k), otherwise −$900, so the expected gross is $0.
  Commission is the friend's actual commission per trade.
- Open-loss excursion (used only by real-time loss-limit models): losers −$900; winners −$900 × U(0,1).
- 200 runs per k, seed 1.

**Shapes.** k ∈ {0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0}.

**Products.**
- LucidFlex 50K DLL ON, with the 40% rule and with the 50% add-on (EOD);
- Topstep 50K Consistency (real-time);
- LucidDaily $85.40.

**Output.** Per product and k: median net over 2016–26, share positive, 10th percentile. No pass/fail. The best k per product
is recorded as the design rule for own strategies.

```
uv run python -m scripts.zero_edge_826_20261201 | tee docs/jx_runs/zero_edge_826_20261201.txt
```
