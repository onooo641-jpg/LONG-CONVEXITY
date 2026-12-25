# CFDHOUSE (25 Dec 2026): after a firm has paid you, run its challenges bigger too

Jx: more profit, less capital, not just FundingPips. CFDAHEAD sized up only the funded account. CFDAHEAD2 showed (2016-23, seeds 81-82) that a bigger **challenge** size is worth far more at FTMO and AIFO, blocked only by bad-case own cash. Here nothing changes until the firm's own payouts have covered it.

- **Rule:** exactly today's settings until payouts received minus all fees paid at that firm reach N challenge fees. From then on challenge size x mc and funded size x mf (risk and size cap). One-way. Known in time: money already moved.
- **Arms:** N = 2, 4, 8; mc = 1, 1.5, 2; mf = 1, 1.5, 2 (not 1/1): 24.
- **Accounts and highest allowed size cap / risk:** FTMO Swing 9x / **1.0%** (its page recommends 1% or less; leverage 1:15), BrightFunded 12x / 2%, Venus 20x / 2%, AIFO 20x / 2%, CMC Direct 20x / 2%, Audacity 12x / 2%. Left out: Finotive (no challenge room under 12.5x), Blueberry Prime and WSFunded (part B: no gain), Blueberry Flex and FXIFY (1% limits), FundingPips (done).
- **FTMO $10K is compared with its present settings file** (challenge 1.0%, funded 0.75%, 6x, 3% pause: CFDSPEED5), not the older one. FTMO $100K with the published 0.75% / 0.75%, 6x. All others: published settings, $10K and $100K.
- **Stage 1 (2016-23, seeds 91, 92), chosen per account and size:** highest profit among arms that pass every CFDAHEAD check on this data except the edge checks; none with +10%: stop.
- **Stage 2 (seeds 93-98):** the CFDAHEAD checks in both markets, unchanged (profit +10%; days, typical and bad-case own cash, first-year typical not worse; red at most +1 point; full edge up; half edge not lower; bad-stops stress not lower).
- Data and costs as CFDAHEAD. The idea was found on seeds 81-82 of the same price history; fresh shuffles do not remove that, so 2024-26 is the more independent check.
- Twelve cells: a pass by a hair is weak evidence.

## Addendum A (written after stage 1 of the first run): two-way switch
Stage 1 showed gains of 22-150% but own cash above today's at FTMO, BrightFunded, AIFO $10K, CMC and Audacity: after the switch a bad run can use up the lead while the size stays big. Fix, chosen for its logic and tested on fresh shuffles:
- **Rule:** bigger sizes only while payouts minus fees at that firm are at least N challenge fees; the moment they fall below, today's sizes again. It is a cut after losses, never an increase.
- Arms: N = 2, 4, 8, 12; challenge/funded multipliers (1.5, 1), (1.5, 1.5), (2, 1), (2, 2) (FTMO only the first two: its 1% limit makes 2 the same as 1.5). Accounts: the nine without a pass (Venus excluded).
- Stage 1: seeds 101, 102 (2016-23); stage 2: seeds 103-108. Checks unchanged.
- This is the third look at this family on the same price history. A pass by a hair counts for little.

## Addendum B (before running): bigger challenge size from day one at the two one-phase accounts not yet tried
CFDPLUS tried this at Venus and others, CFDAHEAD2 at the two-step firms; never at CMC Direct and Audacity. It could also speed up the first payout.
- Challenge x1.5 or x2 from the first day, funded unchanged. Accounts: CMC Direct $10K, $25K, $50K, $100K; Audacity $10K, $100K.
- Stage 1: seeds 111, 112 (2016-23), stage 2: seeds 113-118. Checks and choice unchanged.

## Results
- **First run (one-way):** CMC Direct $100K, challenge x2 once 2 fees ahead: **PASS** (+83% / +96%). Venus (+156% / +166%) FAIL by $3 of bad-case cash in 2016-23; AIFO $100K (+46% / +48%) FAIL by $217. Rest stopped at stage 1.
- **Addendum A (two-way):** CMC Direct $100K, N=2, challenge x2, funded x1: **PASS** ($23,781 -> $43,061, $23,514 -> $46,749), repeated identically. FTMO $10K +21% / +20% FAIL on first-year typical only (-$9 / -$42). FTMO $100K +24% / +23% FAIL on typical cash 2024-26. AIFO $100K +105% / +120% FAIL by $129; AIFO $10K +59% / +68% FAIL by $1-18 and 1.1-1.2 points of red share. BrightFunded, Audacity stopped. CMC $10K FAIL.
- **Addendum B (from day one):** all FAIL on bad-case cash (CMC $25K x1.5: +62% / +46%).
- **Commission (information):** CMC $100K with the two-way rule: 0 / 2 / 5 / 8 points a round trip = $42.7K / $38.1K / $31.7K / $25.7K (2016-23), $46.7K / $38.9K / $29.7K / $24.0K (2024-26). One lot assumed $1 a point.
- Many cells were judged in this family. The CMC effect is large and passed in two separate stage-2 runs; the near misses are not adopted and the bar is not moved.
