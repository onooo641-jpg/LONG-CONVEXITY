# FIRSTCLEAN (29 Dec 2026): clean challenge mornings until the first payout, at the other $10K firms

**Question:** FundingPips' owner choice C (docs/PREREG_FPCHANCE_20261228.md) at the ten other $10K accounts: does it raise the chance of a payout with money for two tries?
- **Rule:** until the first payout has been requested, a challenge trades only when cleanness is at least 0.5 (known 09:35 New York, before the entry); every other rule, size and firm rule unchanged. After it, today's plan.
- **Data:** the engine's trades and rules (`firms_rules_20261225`, COSTLIM=1), 57% edge, 2016-23 and 2024-26, slow payouts, seeds 2031-2034 (400 histories per cell).
- **Two tries:** stop for good once the money put in, net of payouts, exceeds two fees. **Long run:** every failed account bought again.
- **Offered as a choice at a firm only if, in both periods:** chance at least 5 points higher; typical day at most 20 later; average money after a year with two tries not lower; long-run profit at most 3% lower. Slower by design, so never adopted without Jx.
- **Command:** `COSTLIM=1 uv run python -u -m scripts.firstclean_20261229`. Repeat run only for passes.

## Result (29 Dec 2026)
**PASS as a choice: Finotive 1-Phase** (chance 53.1 -> 59.8% / 57.1 -> 67.9%, day 30 -> 39 / 32 -> 44, year 1 +11% / +17%, long run -1.0% / -1.5%) **and Audacity Ability One** (28.1 -> 35.4% / 35.4 -> 45.2%, day 71 -> 79 / 80 -> 92, year 1 +25% / +23%, long run -2.2% / -1.4%).
Fail: WSFunded, FTMO, BrightFunded (chance +9 to +23 points but 16 to 31 days slower), Blueberry Flex (47 to 63 days slower), Blueberry Prime (+4.8 / +4.9 points, under 5), AIFO and CMC (their challenge sizes already skip or shrink messy mornings: +0 to +5). **FXIFY Pay Later is not measured:** the two-tries budget uses its $5 entry fee, not the fee paid after passing. Repeat identical: `docs/jx_runs/firstclean_20261229.txt`. No files made; make them when Jx buys there.
