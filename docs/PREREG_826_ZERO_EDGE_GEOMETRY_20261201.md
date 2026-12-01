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

## Result (2026-12-01; re-run identical; `docs/jx_runs/zero_edge_826_20261201.txt`)
| Product | Best k | Median, 2016–26 (per year) | Share positive | k = 1.0 | k = 2.0 |
|---|---|---|---|---|---|
| LucidFlex 50K, 40% rule | **1.25** | $29,423 ($2,717) | 100% | $23,184 | $14,934 |
| LucidFlex 50K, 50% add-on | **1.5** | $31,768 ($2,933) | 100% | $23,184 | $24,164 |
| Topstep 50K Consistency | **1.5–2.0** | $29,649 ($2,738) | 98–100% | $20,415 | $29,649 |
| LucidDaily $85.40 | **1.5** | $32,314 ($2,984) | 100% | $19,334 | $26,193 |

**Reading:**
- With ~200 trades a year, the firms' rules pay **about $2.1–3.0K per account per year to trades with no edge at all**, if
  the target is 1.25–1.5× the stop.
- Small targets (0.5R) and big ones (3R) lose most of it. That is why #822's 2R setups failed Lucid's 40% rule.
- **Design rule for any own strategy:**
  - Lucid: 1.25R (40% rule), or 1.5R with the add-on.
  - Topstep: 1.5–2R.
  - Frequency near 200 trades a year.
- A strategy with a real edge adds to this; the friend's NQ model makes about $3.7K/yr per LucidFlex account.

## #827 (forward-only, registered 2026-12-01 before any forward data)
- The 5 own setups with a **1.25R** target are added to the daily forward log next to #825's 1.0R. The shape was chosen by
  #826 (the firm's rules), not by any setup's history.
- Judged as #825: from 2026-12-02 on, at the first check after 40 forward trades per setup. Pass needs mean net per trade > $0
  and a net-positive LucidFlex (40% rule) recycle path, for ≥ 3 setups.

## Addendum A (2026-12-01, before running): trade frequency
- At each product's best k (LucidFlex 40% rule 1.25; LucidDaily 1.5; Topstep 1.75 = the middle of its 1.5–2.0 plateau), thin
  the friend's trade dates at random (seed 1) to about 50, 100 and 150 trades a year, plus all ~200.
- Same zero-edge outcomes, 200 runs. Descriptive; no pass/fail.

### Addendum A result (re-run identical; `docs/jx_runs/zero_edge_826b_20261201.txt`)
| Trades a year | LucidFlex 40%, k 1.25 | LucidDaily, k 1.5 | Topstep Consistency, k 1.75 |
|---|---|---|---|
| 51 | $532 (92%) | $547 (86%) | $378 (76%) |
| 101 | $1,170 (98%) | $1,445 (94%) | $1,260 (94%) |
| 151 | $1,923 (100%) | $2,069 (99%) | $2,243 (100%) |
| 202 | $2,717 (100%) | $2,984 (100%) | $2,882 (100%) |

(Per account per year; the share of runs positive in brackets.)

**Reading:**
- At the right shape, the firms pay roughly **$13–15 per zero-edge trade**, almost in proportion to frequency.
- A one-trade-a-day strategy (up to ~250 trades a year) is the ceiling: about $3.3–3.7K per account per year.
- Low-frequency setups (turtle_soup, 57 a year) cannot earn much from the structure, however good their shape.

## Addendum B (2026-12-01, before running): commission per trade
- **Found:** the own setups use 5–7 pt stops, so $900 of risk needs 65–87 micros and $80–110 of commission a trade. The friend's
  ~17 pt stops need ~26 micros and ~$32 a trade (median, cached trades).
- **Test:** at each product's best k, the zero-edge study with a flat commission per trade of $15, $30, $50, $80 and $110,
  replacing the friend's. 200 runs, seed 1. Descriptive.

### Addendum B result (re-run identical; `docs/jx_runs/zero_edge_826c_20261201.txt`)
| Commission per trade | LucidFlex 40%, k 1.25 | LucidDaily, k 1.5 | Topstep, k 1.75 |
|---|---|---|---|
| $15 | $3,441 | $3,689 | $3,666 |
| $30 | $2,839 | $3,224 | $3,043 |
| $50 | $2,264 | $2,239 | $2,499 |
| $80 | $1,627 | $1,537 | $1,610 |
| $110 | $58 | $50 | $509 |

(Per account per year.)

**Reading: commission decides whether the subsidy exists.**
- The own setups pay $80–110 a trade (5–7 pt stops, 65–87 micros), which is the second reason #822 and #824 failed. The first
  was their shape.
- **Design rule:** stop ≥ ~20 NQ points (≤ ~22 micros at $900 risk, ≤ ~$28 commission a trade). Target 1.25R (Lucid) or 1.75R
  (Topstep). One trade a day.

## Addendum C (2026-12-01, before running): risk per trade
- Zero-edge trades on the friend's dates.
- Risk per trade ∈ {$500, $700, $900, $1,100}. Commission scales with contracts: $30 a trade at $900, so $30 × risk / 900.
- Shapes: LucidFlex 40% rule at k 1.25, and Topstep Consistency at k 1.75.
- At $1,100 and k 1.25 a winning day is $1,375, 46% of the $3,000 target, so the 40% rule bites. That is part of what is
  measured.
- 200 runs, seed 1. Descriptive. It informs the risk setting of any future own strategy; #829's streams stay at $900.

### Addendum C result (re-run identical; `docs/jx_runs/zero_edge_826d_20261201.txt`)
| Risk per trade | LucidFlex 40%, k 1.25 | Topstep, k 1.75 |
|---|---|---|
| $500 | $600/yr (86%) | $756/yr (88%) |
| $700 | $1,332 (98%) | $1,774 (96%) |
| **$900** | **$2,839 (100%)** | $3,043 (100%) |
| $1,100 | $2,681 (100%) | **$3,332** (100%) |

**Reading:**
- Small risk loses most of the subsidy: evaluations pass slowly and monthly costs pile up.
- $900 (45% of the $2,000 loss limit) is about the best at Lucid. Above that, the 40% rule starts to bite.
- At Topstep $1,100 is slightly better. #829's streams and the friend's strategy stay at $900.
