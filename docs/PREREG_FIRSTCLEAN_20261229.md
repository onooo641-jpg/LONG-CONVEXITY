# FIRSTCLEAN (29 Dec 2026): clean challenge mornings until the first payout, at the other $10K firms

**Question:** FundingPips' owner choice C (docs/PREREG_FPCHANCE_20261228.md) at the ten other $10K accounts: does it raise the chance of a payout with money for two tries?
- **Rule:** until the first payout has been requested, a challenge trades only when cleanness is at least 0.5 (known 09:35 New York, before the entry); every other rule, size and firm rule unchanged. After it, today's plan.
- **Data:** the engine's trades and rules (`firms_rules_20261225`, COSTLIM=1), 57% edge, 2016-23 and 2024-26, slow payouts, seeds 2031-2034 (400 histories per cell).
- **Two tries:** stop for good once the money put in, net of payouts, exceeds two fees. **Long run:** every failed account bought again.
- **Offered as a choice at a firm only if, in both periods:** chance at least 5 points higher; typical day at most 20 later; average money after a year with two tries not lower; long-run profit at most 3% lower. Slower by design, so never adopted without Jx.
- **Command:** `COSTLIM=1 uv run python -u -m scripts.firstclean_20261229`. Repeat run only for passes.
