# LASTTRY (30 Dec 2026): what to do if both FundingPips tries fail: a third try for $5

**Question (Jx: more profit, faster payout, no more own cash in the first year).** In plan C both tries fail before a payout in 28 to 31 of 100 cases (2016-23) and 12 to 14 (2024-26). Until now the plan then says "stop, decide later". FXIFY's Pay Later $10K costs $5 to start and $79 only after passing (its own page). $77 + $68 + $5 with the 2.5% card fee is $153.8, still inside Jx's $154. The $81 after a pass is on top, but then a passed account is already there.
**New?** Tested before: FXIFY first, then FundingPips (NEXTTRY); FundingPips, then FXIFY instead of the second try (MIRROR B: less money); a third try at FundingPips for $68 (FP93: +8 / +5% money, $222 at most). Not tested: FXIFY after two failed tries.
**Description for a decision Jx may have to make later; no setting changes, nothing to buy now.**

**Rule and what is known when.** FundingPips by plan C. At the second failure without a payout asked for (known that minute) the next evening's trade goes to a new FXIFY challenge with its present sizes. One try there. If it passes, the $79 is paid. If it pays out, the account goes on with its present plan from its own payouts. One account at a time throughout.
**Arms:** 0 plan C, stop after two; 1 FXIFY for $5, one try; 2 the same, but up to three $5 tries; 3 a third FundingPips try (reset price, $222 at most).
**Data and costs:** as the first-year table: the bot's US100 trades, 57% edge, slowest official times, card fee, $10 + 2% per payout, 2,000 histories per market, fresh seeds 2911-2914.
**Shown:** first-year average and middle, paid by day 90, 180 and within a year, below zero, own cash on average and at most, how often the $79 becomes due.
**Check:** arm 0 built with the new code must equal plan C from the old code in every history.
**Reading rule, set now:** arm 1 becomes the advice for "both failed" if in both markets first-year average and share paid within a year are at least 1% / 2 points above arm 0. It is compared with arm 3 per dollar of own cash. It stays Jx's choice.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lasttry_20261230` -> `docs/jx_runs/lasttry_20261230.txt`

## First run and amendment (30 Dec, written before the second run)
**Mistake of mine in arm 3:** a reset account can't be reset again, so the third FundingPips try costs the full $77 and up to $231.3 is needed, not $218. With my limit the third try was almost never bought, which showed as an odd +0.2%. Corrected and run again on the same histories. Also corrected: if one of the two tries failed after passing (reset $72 instead of $68), the $5 try brings the total to $157, not $154.
**Arms 1 and 2 are not touched by this.** Arm 1 meets the reading rule (+2.9 / +1.6% money, +7.5 / +4.5 points). Arm 2 is clearly better in the share paid (+14.7 / +9.3 points, +5.6 / +2.6% money), but the reading rule didn't cover it, so it gets its own check on fresh histories:
**Stage 2, arm 2 (up to three $5 tries), plan C:** seeds 2921-2928, 4,000 histories per cell, 2016-23 and 2024-26, slow and quick. It becomes the advice for "both tries failed" if in all four cells first-year average is at least +1% and share paid within a year at least +5 points above "stop"; with bad stops the first-year average must not be lower by more than 1%. Full edge is shown. More than $16 on top of the two tries may only be needed after a pass (true by construction, printed).
**The ten others:** first try there, second at FundingPips (the present advice), then the same three $5 tries; seeds 2931-2934, 2,000 histories, both markets, slow. Same two limits. FXIFY itself first: the third step is FXIFY again.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lasttry_20261230` (corrected), `... scripts.lasttry_20261230 s2`, `... scripts.lasttry_20261230 ten`
