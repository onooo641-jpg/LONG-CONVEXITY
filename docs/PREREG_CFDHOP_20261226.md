# CFDHOP (26 Dec 2026): one account at a time, started at FundingPips, replaced from payouts by a bigger one at ANOTHER firm

**New question, not a third look at CFDSTEP.** CFDSTEP replaced a failed $10K by a bigger account of the same firm. At FundingPips that costs $255 / $353 / $666 for $25K / $50K / $100K and lowers the first year by 6-12%. AIFO asks $169 / $259 / $449, Blueberry Prime $206 / $406 / $812, WSFunded $189 / $299 / $529, Finotive $250 / $450 / $650. Never more than one account alive, so nothing can be opposite or copied.

**Rule.** Start: FundingPips $10K, as planned. When the account fails: buy the largest of the second firm's $25K / $50K / $100K whose price p leaves at least M x p of payouts minus fees (known, arrived money only); otherwise FundingPips $10K again. M = 4 or 8.
Second firm: AIFO, Finotive, Blueberry Prime, WSFunded (the four with the best growth in CFDSTEP that sell to Malaysia; CMC needs more than twice the own cash). 8 arms.
**Compared with:** FundingPips $10K always; shown next to it: FundingPips growing (M 8).

- **Stage 1 (2016-23, slow, seeds 441-442, COSTLIM=1).** An arm stays if `cfdfair.worse()` against always-$10K is empty and profit is at least +25%.
- **Stage 2 (seeds 443-446), at most the two best:** both markets, slow and quick, `worse()` empty and profit at least +25% in all four; profit not lower at the bad edge. Also shown: year 2, bad-case fall, share of histories ending below always-$10K, and commission stresses at AIFO ($5 and $10 a lot round trip; not published, being checked in the free trial).
- A pass says the plan is better on paper; the second firm's own open points stay (AIFO: commission; Finotive: payout complaints; WSFunded: payout caps as modelled).
Command: `COSTLIM=1 uv run python -u -m scripts.cfdhop_20261226 check | s1 | s2 "firm:M,..."`

## Results
Stage 1 (`cfdhop_s1`): only AIFO with M = 4 is not worse and kept. Stage 2 (`cfdhop_s2`, repeated identically): **FAIL by the strict rule** on one of four cells (slow 2016-23: own cash $149 to $164, year 1 $3,772 to $3,598); the other three are not worse; profit x4.4 to x5.0 in all; higher at the full and bad edge. Commission (`cfdhop_com`): $5 a lot $15,516 / $18,424, $10 a lot $10,273 / $11,401, first year then 5% to 48% lower.
Offered to Jx as an OPTION.
## Information run (written before running): the same plan from every starting firm
Start with each firm's own $10K, then AIFO by the same rule (M = 4), slow, both markets, seeds 443-446. Nothing is chosen from it.
