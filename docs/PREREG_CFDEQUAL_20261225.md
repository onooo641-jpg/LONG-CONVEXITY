# CFDEQUAL: the same size standard and the same search depth for all $10K accounts, 25 Dec 2026

**Why (Jx: "they still aren't to the same degree").** True. FundingPips' funded positions may use two-thirds of the margin (CFDTIER) and its challenge the full 1:20. The others still carry a cap of 40% of the margin, taken from AIFO's own gambling rule. At a cap of 8x the account, a "2%" trade really risks about 1.1% (the stop is 0.14% of the index on a typical day). So CFDFAIR moved risk settings that mostly did nothing.

**One standard: at most two-thirds of the margin, and under every written limit.** Highest size, times the account: FTMO Swing 10 (1:15), WSFunded 13.3 (1:20; its limit of 70 lots per $100K would be 23x), BrightFunded 13.3 (1:20), Finotive 12 (its 12.5x notional limit), Audacity 20 (1:100), FXIFY 6.7 (1:10). Unchanged: AIFO 20 (its own 40% rule), CMC 20 (its 50% per market rule is far off), Blueberry 8 (1:10, already 80%).
**Highest risk:** challenge as in CFDSTATE (2.4%; CMC 2%; FXIFY 1.5%; Flex 0.75%). Funded 2.5%, but Finotive 1.65% (2% strike), Audacity 2.4%, FXIFY 0.75% (1% a day including floating), Flex 0.75%.
**Risk to state with any pass:** FTMO, BrightFunded and FXIFY ban "overleveraging" without giving a number, as FundingPips does. Same treatment as there: two-thirds of margin, never full.

**Search, joint, relative to today:** size cap challenge / funded (today's or the standard); challenge risk x.6 to x1.3; no or half size on messy challenge mornings; x.7 below the start; funded risk before the first payout x.6 to x1.5; after it x.6 to x1.5; pause today's / 2 / 3 / 5% / none; smallest request today's / 2 / 3%; clean mornings from day one or after the first payout; bigger once 4, 8 or 16 fees ahead (x1.25 or x1.5); ask for the payout on a due day without a trade.
Stage 1a (2016-23, slow, seeds 1201-1202): 220 random arms per account (random seed 2), then two rounds in which each of the best five is changed one setting at a time. "Best" = most profit with typical days and mean own cash not above today's. The top eight go on.
Stage 1b (seeds 1203-1210): "not worse" as fixed in CFDFAIR, and profit +3% or mean own cash -5% with profit not lower. Highest profit is picked.
Stage 2 (seeds 1211-1222, both markets, slow and quick, 57%): "not worse" in every cell, profit higher in every cell and +3% on average (or the own-cash route of CFDFAIR); full and bad edge not below -1%. WSFunded also under the strict reading of its rules (four days of 0.5% per phase and per payout): profit and days not worse than today's setting under the same reading. PASS = all. Repeated identically before use. Final.
**FundingPips, for information:** its challenge capped at two-thirds of the margin too (13.3x), same seeds.

## Result, stage 2
PASS: Finotive (+13% to +17%, less own cash), FTMO (+14% to +25%). FAIL: WSFunded (+21% to +30%, but up to 1.4 points more losing first years), Audacity (+45% to +65%, but up to 8% more mean own cash and one fee more typical cash at quick times), FXIFY (+52% to +75% with 10% to 29% less cash, but 7 to 9 days later in 2016-23), Blueberry Flex (worse in 2024-26). No arm: AIFO, Blueberry Prime, BrightFunded.
**FundingPips at 13.3x in the challenge:** -0.8% / -0.3% profit, 1 to 2 days later: its lead does not come from the bigger size.

## Addendum (written before running): one safer second try for FXIFY and WSFunded
This is a second look and is reported as such. The pick took the highest profit and sat at the edge of the limits. New pick, from the stage 1b output only (2016-23): among its arms with a profit gain of at least 3%, those with typical days, slow case, typical, bad-case and mean own cash not above today's, first year not below, and losing first years at least 0.3 points fewer; the highest profit of these. Audacity has no such arm and stays failed.
Test: seeds 1231-1246 (16 instead of 12), stage 2 rules unchanged, WSFunded with its strict reading. No third try.

**Result of the addendum:** FXIFY PASS (+49% to +70%, mean own cash -20% to -33%, 4 to 9 days faster). WSFunded FAIL (+20% to +30%, but up to 1.3 points more losing first years and 2 days later in one cell). No third try.
**Correction before adoption (written before running):** the search used CFDSTATE's looser cap for FXIFY, so its pick has 1.95% challenge risk, above the 1.5% written here. It is only adopted at 1.5% (all else the same), if that passes the stage 2 rules on seeds 1231-1246. Finotive is also run without its last step (1.5% to 1.65% once 8 fees ahead, a file for about +0.1%); if that passes, this simpler version is adopted.

**Correction result:** FXIFY at 1.5% PASS (+49% to +70%); Finotive without the last step PASS (+13% to +19%, mean own cash -10% to -15%). Adopted with FTMO in `firms_rules_20261225.setup(equal=True)` (checked identical to the tested arms) and the files. s2 and s3 repeated identically.

**CMC (found afterwards):** its stage 1a output file was lost in a push during the run, so stages 1b and 2 had left it out. Run again unchanged and taken through the same stages (`b_cmc`, `s2_cmc`).
**CMC result:** no arm in stage 1b (+12% to +16% profit, but 1.3 points more losing first years, or a first year 2% to 5% lower). Stage 2 not run.
