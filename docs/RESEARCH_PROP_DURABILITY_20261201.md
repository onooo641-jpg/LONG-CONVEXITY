# Why the prop edge has lasted, and what could end it (research, 2026-12-01)

Jx asked why prop recycling, unlike every market edge we tested, has not decayed. All figures below are third-party estimates
unless marked; firms rarely publish audited data.

## 1. The business model pays for our edge
- **Fees are the revenue:** 85–95% of evaluations fail, and evaluation fees are 60–85% of revenue for most firms. Profit splits
  are secondary.
  - Sources: [proptradingvibes](https://proptradingvibes.com/blog/how-do-prop-firms-make-money),
    [propfirmbridge](https://propfirmbridge.com/education/how-much-prop-firms-earn-from-challenge-fees-2026).
- **Pass and payout rates are low:** about 14% pass an evaluation across 300K+ accounts at 10 firms; about 7% of evaluation
  buyers ever get paid.
  - Sources: [chartwhisperer](https://chartwhisperer.ca/prop-firm-statistics),
    [propfirmbacktester](https://www.propfirmbacktester.com/prop-firm-statistics),
    [propfirmbeacon](https://propfirmbeacon.com/statistics).
- **Topstep 2025** (its own disclosure, as reported by third parties):
  - 16.8% of Combines passed;
  - about 33% of funded traders paid;
  - 0.71% of Express Funded traders reached Live.
  - Sources: [pipback](https://pipback.com/firms/topstep/payouts),
    [rswebsols](https://www.rswebsols.com/?p=142805).
- **Why our edge survives competition:** it is not a market inefficiency that other traders can arbitrage away. It is a
  **pricing choice** the firm makes on purpose.
  - The firm caps the trader's loss at the fee and pays a share of upside, because most buyers lose the fee.
  - Our coin-flip test shows that even random trades get paid under these rules. The firm still profits overall, because the
    typical customer trades worse than a coin flip after costs, or quits.
  - **More "competition" (more traders doing this) is more fee revenue for the firm,** not less edge for us, as long as we stay
    a small share of its book.

## 2. What could end it (risks, roughly in order of likelihood)
1. **Rule changes.** Firms tighten rules when payout costs rise: consistency rules, minimum holds, lower splits, payout caps.
   - FundingTicks added a one-minute minimum hold and cut splits in Dec 2025, then wound down in Jan 2026
     ([tradeinformer](https://tradeinformer.com/broker-news/fundingpips-shuts-futures-prop-firm-fundingticks)).
   - **Topstep's 2026 changes** (payout paths from Feb 2026, a 40% largest-day rule on the Consistency path, an optional
     daily loss limit) are already in our model, verified on official pages 2026-11-22. Third-party guides disagree on some
     figures, so the radar's prop-page watch must keep re-checking.
2. **Firm failure or payout denial.**
   - About 80–100 prop firms closed between Feb 2024 and end-2025
     ([thepropfirmguide](https://thepropfirmguide.com/prop-firms-that-shut-down/)).
   - The Funded Trader paused with denied payouts.
   - FundedSeat (futures) closed in Sep 2026 over "platform limitations"
     ([financemagnates](https://www.financemagnates.com/forex/brokers/futures-prop-firm-fundedseat-closes-due-to-limitations-from-big-trading-platforms/)).
3. **Regulation.**
   - The CFTC froze MyForexFunds in 2023 but was later sanctioned and the case dismissed
     ([earnforex](https://www.earnforex.com/guides/my-forex-funds-the-cftc-case-that-backfired/)).
   - Industry press reports a CFTC consultation (Aug 2026) on challenge-based firms. **Unverified against a CFTC source.**
   - Some firms (Topstep, Apex) reportedly register voluntarily
     ([nexusfi](https://nexusfi.com/a/prop-firms/cftc-registration-prop-firms)).
4. **Being flagged as a bot or "edge farmer".** Firms can restrict accounts whose behaviour looks like payout harvesting. Our
   strategy is a real directional strategy run by the friend's bot, with bots allowed via the API (Topstep official page). This
   risk is low but not zero.
5. **Call-up to Live.** About 0.7% of XFA traders reach Live, where the API cannot trade. Analysed in
   `docs/PREREG_TOPSTEP_CALLUP_20261129.md`: manageable on the official wording.

## 3. What this means for Jx
- The edge lasts as long as the firm's own economics need cheap evaluations with capped losses. That is likely to persist,
  because it is the industry's revenue model.
- **Spread across firms** (Topstep, Lucid, DayTraders) so that one firm's rule change or failure does not end the income.
- **Take payouts promptly:** money left at a firm is exposed to firm risk.
- **Keep the radar's prop-page watch on.** A rule change is the most likely way the edge weakens. Any change triggers a
  re-price with `backtest/recycle.py` before the next evaluation is bought.

## 4. Added 2026-12-01: two rule risks found in Topstep's current official pages
- **Coordinated trading** (Prohibited Conduct page): "performing trades in concert with others (including unconnected accounts or
  third parties) to ... trade the same or opposite strategy simultaneously" is prohibited.
  - If Jx and the friend both run the bot at Topstep, that wording fits literally.
  - Fix: at most one of them runs it at Topstep, and nobody shares payouts.
- **Account stacking** (Prohibited Trading Strategies page): "Repeatedly trading aggressively, hitting the Maximum Loss Limit
  (MLL) in one account, then switching to another account and repeating."
  - The recycle model restarts about 14 evaluations a year, at $900 risk per trade against a $2,000 MLL.
  - Topstep could read that as stacking. It cannot be engineered away without changing parameters, so ask Topstep in writing.
- Details and other firms: `docs/PREREG_PROPSEARCH4_20261201.md`.
