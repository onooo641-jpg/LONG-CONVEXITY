# PREREG ROOMSIZE (2026-12-11): size evaluation trades by the room left (target or loss limit)

**Why (lesson: evaluation fees are the biggest cost, ~26 evaluations/yr, $2,156/yr in 2024–26).** Z risks $1,300 on every
evaluation trade. Near the $3,000 target a full-size loss wastes cushion that a smaller trade would not; after a loss a
full-size trade risks ending the account. Every earlier risk test (PHASERISK, LIVERISK, #877) used one fixed size per phase;
none sized by the account's state. This is a sizing overlay (how many micros), not a change to Z's entries or exits.

**Variants (evaluation phase only; funded and live stay at $1,300).** Before each evaluation trade, with balance B, best day
D and floor F (all known from earlier closes), need N = max(3000, D / 0.40) − B (the 0.40 is the model's evaluation
consistency, so N is what must still be won to pass):
- **T50 / T150 / T300:** factor f = min(1, (N + b) / 1300), b = $50 / $150 / $300 (covers commission and slippage on a 1R win).
- **H (half room):** f = min(1, max(B − F, 0) / 2 / 1300) (keep enough room for two losses).
- **Base:** f = 1 (current).
Contracts: n = max(1, ceil(f × n_cap)) where n_cap is the contracts after the 40-micro cap; P&L, commission and open-loss
scale with n / contracts (`recycle(size_fn=...)`, a new optional hook; default None changes nothing).

**Model.** ZLEVERS R1300 pipeline (`P879.set_size(50,"base")`, LOCK_FIRST, DLL cap on open loss, Lucid commission A), one
LucidFlex 50K, worse of on-time / 1-minute-late entries, $/yr after FX and CrossTrade; SEARCH 2016–20, VALIDATE 2021–23,
HOLDOUT 2024-01..2026-10. Base must reproduce $1,325 / $2,981 / $5,794, cash $2,402, else void.

**Decisions and when inputs are known.** Enter: Z's signal (unchanged). Size: B, D, F come from closes before the trade
(EOD floor is set at the previous close; best day from closed days); the bot can read them from the account balance
(NetLiquidation − start). Exit: unchanged. No selection or merging by later outcomes.

**Decision rule.** Pick the variant with the best VALIDATE. Adopt only if its VALIDATE beats Base by ≥ $100/yr (ties or
smaller gains: no), its SEARCH ≥ Base SEARCH and its HOLDOUT ≥ Base HOLDOUT, and worst cash ≤ Base cash + $500. Also report
evaluations bought per year. Re-run once; output must be identical.
