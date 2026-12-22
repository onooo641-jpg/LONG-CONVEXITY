# PREREG CFDRESCUE (22 Dec 2026): can a different risk size rescue the CFD firms that failed?

**Why (Jx, 22 Dec):** "for the other cfd firms that didn't pass maybe we should try different methods".
What was already tried and stays closed: other exits (break-even, trailing, time stop: CFDMORE-A FAIL), entries and filters
(CFDDEEP/CFDBEST/CFDTREND FAIL), adding S&P/Dow (CFDBOOST: never won), a second trade on DAX/FTSE/Nikkei (CFDOPEN2 FAIL),
loss-based sizing (banned). Never tried on the failed firms: **risk per trade, set separately for the challenge and the
funded stage** (CFDBOOST did this only for firms that already passed). Also never priced: firms dropped at Stage 0 only for a
best-day/consistency rule. With one trade a day a smaller target can satisfy such rules, and the engine models them (`cons`).

## Part A: risk grid on every priced FAIL program
- **Programs:** every program whose latest Stage A verdict is FAIL in `docs/jx_runs/cfdfirms3_20261217.txt` or
  `docs/jx_runs/cfdfirms4_b*_20261221/2.txt` (the diagnostic batch 16d excluded), plus the Part B programs that FAIL.
- **Setting:** each program keeps its saved Stage A choice (entry rule, stop fraction f, target k) from its choice file
  (chosen on 2016-23 only). Nothing else changes: rules, leverage, costs, news handling, engine (`firm_sim2`, challenge
  frame `te` at challenge risk ER, funded frame at funded risk RF).
- **Grid:** ER in {0.5, 0.75, 1.0, 1.5, 2.0}% x RF in {0.5, 0.75, 1.0, 1.25, 1.5}% (25 cells; the program's own risk is the
  baseline). Positions are still capped by the firm's leverage, and the firm's float/day caps still breach.
- **Choice (knowable before 2024):** the cell with the best mean of the 3 worst calendar years 2016-23; ties go to the baseline.
- **Gates (unchanged from Stage A):** C1 2016-20 and 2021-23 >= 0; C2 NQ 2013-15 >= 0; C3 2024-26 > 0 at 2x cost;
  C4 2024-26 >= $10K/yr and $/yr / cash >= 2. SIMILAR = also >= $15K and ratio >= 4.
- **Context:** coin flip (200 runs, seed 1) at the chosen cell for any PASS/SIMILAR; the number of cells searched is printed.
- A rescued program is reported to Jx only after: rules status "rules read" (else flagged), Stage B ticks at the chosen
  risks (2024-26), and the 22-point rules gate. Its bot setting change (risk only) is a pre-registered setting change.

## Part B: consistency-rule firms (CFDFIRMS4 Stage A, `CFDF4_BATCH=19`, risk 1%)
From official pages (renders c4foxx, c4ngen, c4prpfy, c4xpips; 22 Dec):
- Foxx 1-Step 100K: $609, 7% target, 4% daily, 8% static, 1 day, 25% consistency (modelled in challenge and funded),
  weekly payouts, 80% (up to 90%), index leverage not published (sizing 8). Flagged (payout rules partly read).
- NextGen Funding Standard 2-Phase 100K: $529, 10% / 5%, 5% daily, 10% max (balance based), 3 days, funded best day <= 30%,
  indices 1:10 (sizing 4), payout cycle not read (14 days assumed), 80%. Flagged.
- Propify 2-Step Flex 100K: 8% / 5%, 5% daily, 10% static, 5 profitable days (>= 0.1%) per phase, funded 35% consistency,
  5 days and 3 profitable days per withdrawal, bi-weekly, 80%, max 1% risk per instrument incl. slippage (bot risk 0.8%);
  price not read ($499 assumed). Flagged.
- XPIPS 2-Step 100K: 8% / 5%, 4% daily, 10% max, 3 days, funded 20% consistency (approximated as a payout block), 5% cycle
  cap for the first 3 rewards, 30-day first cycle then 14 days, 80%, leverage 1:30 (sizing 12); price not read ($499 assumed).
  Flagged.
Not re-priced: Texaris (indices 1:5), The Proven Trader (not selling), EverFunded and Investabl bd40 (already priced: Part A).

Stages: Part B Stage A runs first (cheap), then Part A on all FAILs. No early pass.

## Results (22 Dec)
**Part B** (`docs/jx_runs/cfdfirms4_b19_20261222.txt`): all four consistency-rule firms FAIL (Foxx −$4.3K, NextGen −$0.6K,
Propify $2.2K, XPIPS −$0.7K a year 2024-26). With one trade a day, best-day rules of 20-35% leave almost nothing.

**Part A** (`docs/jx_runs/cfdrescue_20261222.txt`, 53 programs x 25 cells = 1,325 cells; baseline cell reproduces Stage A
exactly, e.g. Blueberry 37,316, FXC 8,189, Lark 11,884): 48 stay FAIL. Rescued on bars: Blueberry 1-Step Classic
(2%/1.5%, $73.9K), Hola Prime 1-Step Prime (2%/1.5%, $72.2K), Audacity Ability One (2%/1.5%, $65.1K), FundedElite 1-Step
(2%/1%, $28.7K), Lark Beta (2%/1%, $18.2K). Coin flip at the chosen cell: median $51K / $49K / $43K / $15K / $13K, real at
the 86-92nd percentile: **most of the gain from higher risk is the firm structure (a capped loss rewards bigger bets), not the
strategy.** Higher challenge risk wins almost everywhere it is allowed; that matches CFDBOOST.

**Stage B ticks** (`docs/jx_runs/cfdrescueb_us100_20261222.txt`, 2024-26): Blueberry $47.9K (cash $13.3K), Hola Prime
$46.3K ($14.5K), Audacity $40.9K ($15.4K), FundedElite $22.2K ($5.7K), Lark $20.3K ($7.2K); first payout median 49-65 days,
0% never paid. Blueberry/Hola/Audacity run at the bot setting OD575 f0.125 k8 (see the bug below).

**Rules check (official pages):** Lark Beta caps risk at **1% per trade** → the 2% cell is not allowed; at 1% it stays FAIL
($11.9K, ratio 1.9). Hola: "2% max risk per idea" (2% sits exactly at the cap; slippage would breach), EA add-on price
unknown, rules otherwise unreadable since the audit: not adoptable. Audacity: EAs allowed on MT5 if self-developed; the
priced "Ability One" 1-Step rules and Malaysia not yet read on the current site. FundedElite: has a funded per-instrument
risk cap (value not read) and a clause against switching to a "high-risk strategy" to pass a phase (a 2% challenge / 1%
funded split may fall under it). Blueberry: site pages empty in our renders. Re-render queued (rsc1).

**Pipeline bug found and fixed (important):** the US100 tick file has OD590 (09:50 entry) rows only for the H2-hold
variant; Stage B runs without H2, so every OD590 day was read as "US100 did not trade" and the program traded nothing
(−fees only). The guard now requires the non-H2 variant and otherwise uses the bot setting. **Earlier results this
changed:** FundingRock 2-Step was reported as −$607/yr, never paid; corrected Stage B $19,655/yr (list price $18,081),
cash $3,675, 15% never paid — but its official site says platforms are **TradeLocker and cTrader** (not MT5) and its T&C
ban automated systems "that provide an unfair advantage" while the homepage says "EAs allowed": it needs a bot port and
stays out. CMC Classic (reward 5/10, context variant) −$883 → $21,775. No adopted or dashboard figure used OD590 on ticks
(Funded Squad runs on bars).

**Addendum (after the first run, before re-running): firm risk caps.** The first run let every program use up to 2%.
Official max-risk rules now limit the cells (challenge max / funded max): Lark 1%/1%; Blueberry 2%/1.25% (funded 1.5% per
trade idea, live floating loss, hard breach: one step of margin); Hola Prime products 1.5%/1.5% (2% per idea); FXC 2%/1.5%;
Propify 2%/0.75%. Same choice rule within the allowed cells. Output `docs/jx_runs/cfdrescue_caps_20261222.txt`.

**Addendum 2 (before running): re-price the two remaining rescued firms on official rules** (renders rsc1/rsc2), as
`CFDF4_BATCH=20` Stage A, then the same risk grid with caps (`CFDRESCUE_BATCH=20`), then Stage B ticks.
Blueberry 1-Step Classic: 10% / 4% daily / 6% static, 3 active days >= 0.5% profit, **indices 1:10** (sizing 4), 80%,
14-day rewards, funded 1.5% per idea (cap 2% / 1.25%). Audacity Ability One: $549, 10% / 3% / 6% static, **50%
consistency on the live stage**, bi-weekly, 75%, index leverage unread (sizing 8). FundedElite 1-Step is no longer sold
(current line-up: Catalyst, Instant, Flash, Lite, Free Retry): dropped. Hola: not adoptable (rules unreadable).
Compliance found (both): **EAs only if self-built.** Blueberry: "you wrote the code yourself... not commissioned", and
disclosed to support and approved before the first trade. Audacity: "EAs that they have personally developed".
Malaysia: not on Blueberry's restricted list; Audacity's list page 404.

## Final result (22 Dec)
Capped re-run (`docs/jx_runs/cfdrescue_caps_20261222.txt`, ticks `docs/jx_runs/cfdrescueb_caps_us100_20261222.txt`):
Blueberry 2%/1% $37.1K, Hola Prime 1.5%/1.5% $37.1K, Audacity $40.9K, FundedElite $22.2K on ticks; Lark back to FAIL.
**On the official rules (addendum 2, `docs/jx_runs/cfdfirms4_b20_20261222.txt`, `docs/jx_runs/cfdrescue_b20_20261222.txt`)
both remaining firms FAIL at every allowed risk:** Blueberry 1-Step $829/yr (indices 1:10, 3 days >= 0.5%), Audacity
Ability One $3,385/yr (50% live consistency). The rescues came from stale third-party rules (17 Dec), not from risk size.
**Verdict: no CFD firm rescued.** Higher challenge risk helps only where it is allowed and the firm already nearly passes
(as CFDBOOST found for the adopted firms). Lasting outputs: the firm-cap mechanism, and the OD590 tick-data fix
(FundingRock really ~$19.7K/yr on ticks, but cTrader/TradeLocker only and conflicting EA terms: out).
