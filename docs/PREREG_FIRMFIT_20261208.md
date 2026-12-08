# PREREG FIRMFIT (2026-12-08): does a different strategy pass at a different firm? (and looser firm criteria)

**Jx (2026-12-08):**
- "The finding-more-strategies lever is exhausted; the only thing we can do is find prop firms that pass."
- "One theory is that a different strategy may pass at different firms. Test that."
- "I think we're too strict on prop firm criteria."

## What was too strict (reviewed before this test)

| Old criterion | Problem | New criterion here |
|---|---|---|
| A firm had to **beat Topstep** or the "marginal account" (#53–#56, #878) | Other firms are **extra capacity** (Lucid caps 5 accounts), not replacements | **Absolute bar**: the firm adds money on its own |
| **Coin-flip structural test** as a gate (#857 dropped DayTraders with Z: $33.7K/yr, coin flip ≈ 0) | Z at Lucid is accepted on its current-regime edge; the same edge counts elsewhere | Coin flip **reported, not a gate** |
| JUDGED ≥ $5K, HOLDOUT ≥ $3K, cash ≤ $10K | 2016–20 drags JUDGED; Jx's headline is 2024–26 | 2024–26 ≥ $3K/yr and 2021–23 ≥ $0 and cash ≤ $15K (5 accounts) |
| Old firm figures were pre-AUDITW and pre-fill-bar-fix, mostly Z only | Out of date; other strategies never tried | Every cell re-priced on the corrected engine |

**Not loosened (hard rules, CLAUDE.md):**
- Malaysia access;
- a firm's ban on bots;
- no execution path;
- a firm's ban on running a friend's or shared strategy (applies to Z and W);
- rules gate before any prop test.

## Firms and who may run what (rules gate: only products with a complete `rules_register` entry)

| Product (register entry) | Z | W | Session streams | Why |
|---|---|---|---|---|
| LucidFlex 50K | yes (Q3 risk) | yes | yes | entries "friend's strategy", "own streams #829" |
| DayTraders EOD 50K | yes | yes | yes | no same-strategy clause (#857); entry "friend's strategy" |
| Topstep 50K Consistency | no | no | yes | the friend runs Z there; W overlaps Z 70% (#884) |
| IQ Capital Flex 50K | no | no | yes | bots need source-code access (friend's code) |

**Gate caveat for DayTraders.** Its entry is "friend's strategy". The rules are the same product; only the strategy
differs. Running W or the session streams there uses the same 22 rule categories.

**Gated out for now** (no complete register entry; listed for Stage 2):
- FTMO Futures, TradeDay, Bulenox, TFD, DayTraders S2F, FFN, Earn2Trade, Finotive (commission unknown).

## Strategies (fixed list, no new search)

- **Z** at $900 and $1,300;
- **W** at $900 and $1,300;
- **session streams** (the five, anti-hedge within the set) at $900 and $1,300.

All on the corrected engine: certain-only fill bar, AUDITW C1–C5. Each figure is the **worse of on-time and 1 min late**.

## Pricing (5 accounts per firm, net after fees, FX; CrossTrade where NinjaTrader is the path)

- **Lucid:**
  - S50 pipeline (`L.plan`, recost "A", $1,200 cap);
  - −CrossTrade $588/yr.
- **DayTraders EOD 50K:**
  - `dt_rules(price)` from #857 (activity rule, $5/mo, real-time MLL), DLL $1,250, commission $1.02/contract, 5 × `M.series`;
  - at $99 (#857's reading) and $105 (Jx's checkout, PJ1);
  - −CrossTrade $588/yr;
  - judged at $105.
- **Topstep:**
  - #892's `topstep()` (TS_RULES, 5 accounts summed);
  - −API $174/yr.
- **IQ:**
  - #874's IQ soft-DLL reading with its extra commission;
  - −CrossTrade $588/yr.

## Decisions

**Choosing the strategy:**
- For each firm, the strategy (and risk) is chosen by the best **2021–23** worse-of $/yr.
- 2024–26 is then read once for that choice.
- The full matrix is printed as information.

**PASS (per firm, loosened):** chosen cell 2024–26 ≥ $3,000/yr AND 2021–23 ≥ $0 AND max cash ≤ $15,000.

**The theory "different strategies fit different firms" is SUPPORTED if** at least one passing firm's chosen strategy
differs from Lucid's chosen strategy. Otherwise NOT SUPPORTED.

**Coin flip** (1 account, VALIDATE, 200 runs, seed 1, `radar_price.flip`) is printed for each firm's chosen cell as
information.

## When each input is known

- Strategy choice uses 2021–23 only.
- Books use only signals known at each bar (certain-only replay, 1-min-late variant).
- Firm rules are from the register as of today.

## Stage 2 (only after the gate)

Register entries from official pages for FTMO Futures, TradeDay, Bulenox, DayTraders S2F, FFN. Then the same matrix and
bar. Malaysia, bots and the friend's-strategy clause are checked first.

Command: `uv run python -m scripts.firmfit_20261208 | tee docs/jx_runs/firmfit_20261208.txt`. Re-run once, identical.

## Result (2026-12-08; `docs/jx_runs/firmfit_20261208.txt`)

Choices made on 2021–23 (worse-of), 5 accounts:

| Firm | Choice | 2021–23 | 2024–26 | Max cash | Verdict | Coin flip, 1 acct (real / median) |
|---|---|---|---|---|---|---|
| Lucid | W $1,300 | $33,752 | $24,046 | $7,208 | PASS | $8,514 / $118 |
| DayTraders $105 | W $1,300 | $36,738 | −$724 | $22,806 | fail | $12,356 / −$2,692 |
| DayTraders $99 | W $1,300 | $37,250 | $63 | $20,706 | fail | $12,440 / −$2,506 |
| Topstep | Session $1,300 | $4,302 | $9,702 | $8,029 | PASS | $4,171 / $1,023 |
| IQ | Session $900 | −$11,698 | −$6,871 | $34,413 | fail | −$1,960 / −$2,517 |

**Theory "different strategies fit different firms": SUPPORTED by the rule.** Topstep passes with the session streams,
Lucid's choice is W.

The support comes from eligibility (Topstep allows only the session streams for Jx), not from economics. Where all three
strategies are allowed (Lucid, DayTraders), the strategy that wins 2021–23 is W at both, and W fails 2024–26 at DayTraders.

**Information (not choices):**
- Z at Lucid $1,300 makes $31,321 in 2024–26.
- Z at DayTraders $900 makes $7,195, but needs $36.8K cash.

Re-run identity: see the ledger row.
