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

## Part A result (guard, batch 27)
Ticks 2024-26 at the chosen risks (`docs/jx_runs/cfdrescue3_b27_ticks_20261222.txt`):
- **Audacity Ability One 100K + guard: FAIL by lower-of, conditional.** $13,618/yr (cash $3,294) at sizing 8 (1:20
  leverage); **$9,295 (cash $2,196) at sizing 4 (1:10)**, just under $10K. Without the guard it was $3.4K. Passes only if
  Audacity's index leverage is 1:20 or more (unread; already on Jx's question list).
- Foxx, NextGen, Propify, XPIPS, The Prop Trade (both TPT models): still FAIL with the guard at every risk in the grid
  (best: Prop Trade TPT30 $1.6K on bars; Foxx, XPIPS and NextGen lose money).
Failed ideas: no repeat run.

## Part B Stage 0b (render r3port, official pages)
- Out: The Funded Room (bans trading the same instrument at other prop firms, "considered arbitrage"; EAs only for trade
  and risk management), AI Prop (Trustpilot profile restricted; same red flag as Alpha Forex), FundedFX and MasterFunders
  (Match-Trader, no API), Blink and Jasper (sites empty), TakeCap (only the CEO's robots named as allowed; best-day rule),
  FX2 Funding and FundedHive (EA answers not readable on the page: treated as unclear, not priced), Trader Funding Program
  (no site).
- To pricing: **Propanium Boost** (cTrader, pay after pass; EAs allowed; Malaysia allowed; no consistency; 5% target, 3%
  daily equity EOD, 10% max, 3% buffer, 4% funded daily profit cap, 90%, payouts on demand, lifetime payouts capped at
  50% of size, Smart Exit at 1.5% floating), **Paid To Trade** (Platform 5 = MT5, no port; no consistency; Malaysian
  traders on its public payout ledger; automated trading needs written permission: priced as if allowed, "risk"),
  **Prop Account white-label family** (Funded Trader Network, Gemscend, Axiqon, ATS, Investiqa, TradeForFund, Get Funded
  Pro: DXtrade/cTrader, EAs allowed except copy-trading EAs, all countries except OFAC, indices 1:10, no consistency).
  Prices from render r3price.

## Addendum (before running batch 28): Part B pricing
Paid To Trade 2-Step 80K ($659; sizing 4 and 12, lower-of), Gemscend 2-Step 100K ($660), Axiqon 2-Step 100K ($585),
ATS 1-Step 100K ($1,000), all three at sizing 4 (indices 1:10 per the white-label FAQ). Rules in the batch notes;
payout cycle of the white-label family assumed 30 days (flag). Propanium not priced: only 5K/10K Boost prices are
published, and a 10K account cannot reach $10K/yr (lifetime payouts capped at 50% of size). Same chain and verdict as Part A.

## Part B result (batch 28, ticks 2024-26: `docs/jx_runs/cfdrescue3_b28_ticks_20261222.txt`)
- Paid To Trade 2-Step 80K: FAIL. $5,497 on bars at sizing 4 (lower-of); $7,818 on ticks even at sizing 12.
- Gemscend 2-Step 100K: FAIL, $6,286 on ticks (bars passed at $11,038).
- ATS 1-Step 100K: FAIL, $4,887 on ticks (bars $13,127).
- Axiqon 2-Step 100K: FAIL on bars ($8,249).
Cause: 1:10 index leverage and 8%-or-less loss limits keep the position small; 2024-26 ticks are weaker than bars.

## Final result
**No new buyable pass.** One conditional: Audacity Ability One 100K with the consistency guard makes $13.6K/yr on ticks
($3.3K cash) if Audacity's index leverage is 1:20+, $9.3K at 1:10 (just under the bar). The leverage question is
already on Jx's list. No cTrader/DXtrade port is worth building on these results.

## Addendum L (before running batch 29): Audacity leverage answered
Jx read Audacity's Knowledge Center ("What is the available leverage?"): indices 1:100 on Ability One and Ability
Challenge, challenge and funded stages. Sizing = 0.4 × 100 = 40 (Audacity's T&C bans lot-size abuse, so the 0.4 factor).
Batch 29 re-prices Ability One + consistency guard and the Ability Challenge 2-Step at sizing 40 with the same chain
(Stage A, risk grid, ticks 2024-26; C4 on ticks). Sizing 4/8 results stay as recorded. Verification of the page (render
`r3auda`), Malaysia and the EA clauses go into the rules gate before any pass is reported as buyable; a pass is re-run once.

## Addendum L result (batch 29)
- **Audacity Ability One 100K + guard, sizing 40: PASS.** Ticks 2024-26 **$15,694/yr**, cash $4,392 (ratio 3.6), at ER 2% /
  RF 0.5%; bars 2021-23 $22,057, 2016-20 $13,604; coin flip: real at the 100th percentile (flip median $7,733); first payout
  median 106 days, 21% never paid. Repeat run (grid + ticks) identical. Rules gate: 0 unknown, 6 risks (Malaysia list,
  own-EA clause, commission, <=2-minute trade review, VPS answer, discretionary lot-size clause).
  At RF 0.5% a winning day is about 4% of size, under the 5% guard, so the EA needs no new day-cap code.
- Audacity Ability Challenge 2-Step, sizing 40: FAIL C2 (NQ 2013-15 −$505) at the grid's best cell.
- Context (not the verdict): a flat 1%/1% risk gives $2,958 on ticks; the pass depends on the 2%/0.5% split.

## Addendum M (before running): Audacity index commission
Jx found $10/lot round trip for indices on Ability One (PropFirmMatch profile, third-party; two other third-party sites say
$6; Audacity's own schedule unread). Re-run the batch 29 Stage B at the same risks (ER 2% / RF 0.5%) with
`CFDF5_COMM_USD=10` (verdict, conservative) and `CFDF5_COMM_USD=6` (context). Bar C4 on ticks ($10K, ratio 2).
Addendum M2 (before running): the engine counts a lot as $1 per index point. If Audacity's US100 lot is $10/point, $10/lot
equals $1 per $1-point lot: context run `CFDF5_COMM_USD=1` (and 2 for a $5/pt lot).

## Addendum M result (ticks 2024-26, ER 2% / RF 0.5%; files `docs/jx_runs/cfdrescue3_b29_ticks_comm*_20261222.txt`)
| Commission per $1/point lot | 2024-26 ticks | 2021-23 | 2016-20 | cash | never paid |
|---|---|---|---|---|---|
| $0 | 15,694 | 22,057 | 13,604 | 4,392 | 21% |
| $1 (= $10/lot on a $10/pt contract) | 13,923 | 19,776 | 6,119 | 4,392 | 22% |
| $2 (= $10/lot on a $5/pt contract) | 12,552 | 18,134 | −1,104 | 4,392 | 24% |
| $6 | 7,718 | 7,674 | −11,294 | 7,137 | 26% |
| **$10 (verdict)** | **−164** | 1,552 | −15,951 | 8,235 | 56% |
**Verdict: Ability One is ON HOLD.** At $10 per $1/point lot it fails (loses money). It passes only if Audacity's US100
contract is $10 per point or larger (then $10/lot is ~1 point, $13.9K/yr). The contract size decides it; read MT5 → US100 →
Specification (contract size and commission). Commission source is third-party (PropFirmMatch $10; two sites say $6).
