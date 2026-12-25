# CFDMAX: the ceiling of funded sizing after the first payout, $10K accounts, 25 Dec 2026

**Question (Jx: more profit with less capital, one $10K account, no later first payout).** After the first payout the size of the funded trades changes neither the first payout date nor (almost) the own cash. So far it was one flat risk plus a pause. How much more could the best possible policy earn, choosing the risk from the balance, the days left to the payout date and whether the morning is clean?

**Stage 0 (desk, exact chain, fitted on 2016-23 only):** average profit per year of today's flat rule and of the unrestricted best policy, same chain, same trade sample (57% edge plus 1 point worse), same costs, size limits and risk caps as CFDFUND; payouts whenever due and above the smallest request; a lost account costs today's average fees and mornings to get funded again. KILL per account if the best policy earns less than 10% more than today's rule.
**Stage 1** (only accounts above that): a simple version of the best policy (at most three balance bands x two day bands x clean/messy, never more risk after a loss except leaving the pause) in the full simulator, 2016-23, slow, seeds 1021-1024: profit at least +5%, nothing worse as in CFDSTATE.
**Stage 2:** seeds 1025-1036, both markets, slow and quick, 57%; full and bad edge not below -1%; nothing worse in any cell and profit at least +3% in every cell = PASS. No follow-up on a failure.

**Stage 0 result:** best possible policy +31% FundingPips, +13% WSFunded, +11% Blueberry Flex, +21% Blueberry Prime, +5% Finotive (KILL), +11% BrightFunded, +36% FTMO, +39% AIFO, +53% CMC. The best policy is simple: clean mornings only, one bigger flat size, little or no pause; the day of the cycle hardly matters.

**Amendment 1 (written before stage 1; it narrows the policy family to that shape):** a bigger funded size and another pause apply only while the payouts received exceed all fees paid by at least G challenge fees at that moment (falls back when a loss takes it below, so never bigger after a loss). Arms: size x1.25 / 1.5 / 1.75 / 2 / 2.5 of today's size after the first payout (capped as in CFDFUND; FundingPips 1.4 / 1.5 / 1.62%), pause today's / 6% / none, G = 2 / 4 / 8 / 12. An older test of bigger size after 8 to 20 fees (before the clean-morning rule) failed on own cash and on under 10% gain; the baseline has changed since. Added accounts for completeness: Audacity and FXIFY (not in the chain).
**Stage 1a** (seeds 1021-1022): the six arms with the most profit among those with typical and 95% own cash, typical days not worse. **Stage 1b** (seeds 1023-1028): profit at least +5% and nothing worse; pick the highest profit. Stage 2 uses seeds 1029-1040, rule as above.

**Stage 1 result: no account passed.** AIFO +37 to +39%, CMC +35 to +38%, FXIFY +8%, FTMO +7% missed by single dollars or tenths of a percent on own cash, year 1 or red; FundingPips (+3.4%), WSFunded, Blueberry Prime (+4%), Audacity stay under +5%; BrightFunded and Blueberry Flex nothing.

**Amendment 2 (a follow-up after seeing stage 1, disclosed as such; the only one).** The misses come from histories that fall back after the switch. Later switch: G = 16 / 24 / 32 fees, size x1.5 / x2 / cap, no pause; AIFO, CMC, FTMO, FXIFY. **Stage 1c:** fresh seeds 1041-1048, 2016-23, slow, same rule (nothing worse, profit at least +5%), highest profit. **Stage 2:** fresh seeds 1049-1060, all cells, the strict rule above unchanged (nothing worse in any cell, profit at least +3% in every 57% cell). Whatever stage 2 says is final.

**Stage 1c picks:** AIFO 16 fees x1.5; CMC 32 fees x2.5; FTMO 24 fees x2; FXIFY none.

**Stage 2: FAIL at all three (final).** AIFO +18 to +23% in all twelve cells, same days, losing years and bad case, but one cell had typical own cash 218 -> 222 and year 1 2,892 -> 2,876: near miss, not adopted, kept as an option for when AIFO can be used. CMC +19% in 2016-23 but only +1.4 to +2.5% in 2024-26. FTMO +5% in 2016-23, -1% in 2024-26.

**25 Dec, later:** Jx accepted the AIFO setting despite the failed strict rule ("Let the AIFO pass"). Used in the tables and in `aifo10k_funded_once_1264_ahead`; the formal result stays FAIL.
