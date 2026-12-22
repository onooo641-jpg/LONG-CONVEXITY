# PREREG CFDRESCUE3 (22 Dec 2026): make failed CFD firms work (Jx: "by any means")

Allowed levers only: bot settings via this pre-registration, and pricing firms whose platform needs a port. No rule
evasion: firms that ban bots, ban Malaysia, are unreadable/blocked, or are closed stay out.

## Part A: consistency guard (day-profit cap)
Idea: firms with a best-day / consistency share c failed because the strategy makes most of its profit on a few big
days. A guard in the bot closes the day's trade once the day's gain reaches a cap fixed in advance, so no day can exceed
the firm's share when the target or payout level is reached.
- **Rule (fixed before running):** in every phase that has a consistency share c, day cap = c × T, where T = that
  phase's profit target (evaluation) or, in the funded stage, the last evaluation target. Phases without a consistency
  rule are uncapped. Modelled with the engine's `day_cap` (a day's gain above the cap is dropped; conservative, since a
  real guard that closes at the cap keeps the cap even if price later falls back).
- **Inputs knowable at decision time:** the cap is a fixed % of starting size set before the account starts; the bot
  sees its own day P&L in real time.
- **Programs:** Foxx 1-Step (25%, both stages), NextGen Standard 2-Phase (30% funded), Propify 2-Step Flex (35% funded),
  XPIPS 2-Step (20% funded), Audacity Ability One (50% live), The Prop Trade PayFlex Edge (TPT 30% and stricter 15%,
  lower-of). Rules exactly as in batches 19, 20 and 26 (flags kept: Foxx/NextGen payout rules partly read, Propify/XPIPS
  price assumed).
- **Pricing chain unchanged:** CFDFIRMS4 Stage A (batch 27), CFDRESCUE risk grid with the same firm caps and choice
  rule, Stage B ticks 2024-26. **Verdict figure = ticks 2024-26** against C4 ($10K/yr and $/yr ÷ cash >= 2), plus C1-C3
  on bars. Coin flip context. A pass needs the rules gate (22 categories, 0 unknown), a repeat run, and an EA guard input
  (mechanical) before money.

## Part B: firms that need a bot port (cTrader / TradeLocker / DXtrade / Match-Trader)
FundedHive (cTrader, pay after pass), The Funded Room (TradeLocker), Propanium (cTrader), and the 18 parked firms from
round 4/5 (ATS Capital Partners, Gemscend, TakeCap, AI Prop, Axiqon, Blink, FNC, FundedBull, FundedFX, Funded Trader
Network, FX2 Funding, Get Funded Pro, Investiqa, Jasper, Master Funders, Paid To Trade, TradeForFund, Trader Funding
Program). Stage 0b on official pages (EAs/bots allowed on that platform with an API or EA host, Malaysia, US100,
rules readable). Survivors priced with the same chain, flagged "needs port". A port is built only for a pass.
- Audacity Ability One's index leverage is unread: priced at sizing 8 (as batch 20) and sizing 4; verdict = lower-of.
