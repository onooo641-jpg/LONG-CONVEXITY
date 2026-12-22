# PREREG CFDFIRMS4 (2026-12-21): more CFD firms, priced like CFDFIRMS3

**Why (Jx, 2026-12-21):** "Find more firms then" / "Find even more firms too as much as possible."

**Discovery (done before this file).** Render runs of 2026-12-21 (`scripts/prop7_render.py` keys cfd81, cfd83, cfd82*):
directory pages (propfirmmap news, propfirmmatch new list, propfirmreviews, dailyforex, bestprops, yourfunding,
fundedenigma, PFM Malaysia + EA list) gave 273 firm names; about 75 were never screened in this repo. Official sites of
seven were rendered first (Texaris, Pipcy, AIFO, Moneta Funded, Funded Academy, SabioTrade, Equity Edge).

**Stage 0 desk screen, batch 1 (official pages, render file
`data/public/prop7_render_cfd82tex_cfd82pip_cfd82aifo_cfd82mon_cfd82fa_cfd82sab_cfd82ee_cfd83_cfd81.json.gz`):**

| Firm | Result | Reason (official page) |
|---|---|---|
| Texaris | out | every page 403 (not worked around) |
| Moneta Funded | out | every page 403 |
| Equity Edge | out | site returns an empty shell (no rules readable) |
| Funded Academy | out | terms 14.3: automated trading "only with prior written approval" (no support emails rule) |
| SabioTrade | waits for batch 2 | rules read (10% target, 5% daily, 6% trailing, 55% best-day rule, 1:30) but no EA policy found |
| Pipcy | waits for batch 2 | funded rules live in a separate Pipcy Account Agreement (not yet read); EA status not stated (terms 14.1.4 bans "software ... that could manipulate or abuse"); company registered 2026; funded loss rules changed 6 Dec 2026 |
| **AIFO** | **priced** | EAs allowed on 1-Step and 2-Step and their funded accounts; Malaysia not on the restricted list; static max loss; no consistency score |

AIFO rule risks (priced as if allowed, per the CLAUDE.md "unclear firm" rule; named here so they are read before money):
1. EA FAQ: "Each EA must use a unique trading strategy ... do not use ... identical or substantially similar strategies
   across different accounts." Read as: one AIFO account at a time. The same bot also runs at other firms.
2. "Account Cycling" ban (buying several evaluations in a short period and sacrificing some). The model buys one at a time
   and re-buys only after a breach.
3. "Gambling behaviour": more than 40% of margin in one instrument, or repeatedly reaching 90% of the daily loss limit.
   Sizing leverage is therefore 0.4 x the instrument leverage.
4. Leverage page: 2-Step challenge indices 1:50; "other account types" 1:10. The 2-Step page says funded leverage "up to
   1:100", so the 2-Step funded account is modelled at 1:50 x 0.4 = 20; the 1:10 reading (x 0.4 = 4) is reported as
   context.
5. Static max loss does not move up after payouts (modelled: floor stays at the start).

**Programs, batch 1** (`scripts/cfdfirms4_20261221.py`, `BATCH["1"]`):
- AIFO 2-Step 100K: fee $449 (list, no multi-buy discount), 8% then 5%, 5% daily, 10% static, 3 days per phase; funded
  5%/10% static, payout every 14 days, 80% split; sizing leverage 20.
- AIFO 1-Step 100K: fee $489, 10% target, 3% daily, 6% static, 2 days; funded same limits, every 14 days, 80%; sizing
  leverage 4.

Batch 2 (firms from the second render, `cfd84a`/`cfd84b`) is added as an addendum to this file, with its rules and
sources, **before** it is priced.

**Method: identical to CFDFIRMS3** (`docs/PREREG_CFDFIRMS3_20261217.md`), run by `scripts/cfdfirms4_20261221.py`, which
imports `scripts/cfdfirms3_20261217.py` and replaces only the program list:
- 650-setting CFDBEST grid; each program picks its setting by the best mean of its 3 worst calendar years 2016-23
  (fresh account each year), ties by the 8-year mean. 2024-26 is read once after the choice.
- Risk 1% per trade, size min(risk / stop, leverage x account / price); cost 0.0075% of price round trip; 10:00 news rule.
- Decision times as CFDFIRMS3: entry at the signal bar close (bars up to it, 20-day range known at the previous close),
  size at entry, exit by stop/target/15:55 as bars arrive, buy/pass/payout/breach by account state at each trade. No trade
  is dropped or chosen by a later outcome.

**Pass criteria (one account, $/yr after split and 1.5% FX, cash = worst dip of cumulative cash):**
- C1: 2016-20 >= 0 and 2021-23 >= 0. C2: NQ 2013-15 >= 0. C3: 2024-26 at 2x cost > 0.
- C4: 2024-26 >= $10,000/yr and ratio ($/yr / cash) >= 2.
- PASS = C1-C4. SIMILAR = PASS and 2024-26 >= $15,000/yr and ratio >= 4. Labels: "rules read" / "flagged".

**Stage B (only for SIMILAR "rules read" programs):** price on the current engine (the bot's OD575 f0.125 k8 setting,
EA v1.27 inputs, tick-quote rule as the current book), report 2024-26 $/yr and cash next to the six current accounts.
Whether it joins the book is Jx's choice (money); it is reported, not adopted, by this test.

**Re-run:** PASS programs re-run from the saved choice (`VMODE=rerun`) and must match. Fails are not re-run (Jx 2026-12-15).

**Outputs:** `docs/jx_runs/cfdfirms4_b1_20261221.txt`, choice file `docs/jx_runs/cfdfirms4_b1_choice.txt`; ledger,
CANDIDATES, NOTES_JX, dashboard and `00_JX_START_HERE/3_ALL_FIRMS_ONE_ACCOUNT.md`.

## Result, batch 1 (run 2026-12-21, after this file was pushed)

Stage A (CFDFIRMS3 executable, `docs/jx_runs/cfdfirms4_b1_20261221.txt`; re-run of the saved choice identical,
`cfdfirms4_b1_rerun_20261221.txt`):

| Program | Setting | 16-20 | 21-23 | 24-26 | cash | ratio | NQ13-15 | 2x cost | verdict |
|---|---|---|---|---|---|---|---|---|---|
| AIFO 2-Step 100K (lev 20) | OD575 f0.125 k8 | 14,485 | 28,724 | 34,853 | 1,796 | 19.4 | 15,090 | 28,471 | **SIMILAR (rules read)** |
| AIFO 1-Step 100K (lev 4) | ORB585 f0.15 k6 | 9,754 | 26,583 | 1,597 | 4,244 | 0.4 | 3,810 | 2,268 | FAIL C4 |

Context: AIFO 2-Step coin flip median 12,093 (real at the 100th percentile); losing calendar years 2 of 11 (2016 −0.3K,
2026 −3.8K to 29 Oct); neighbour cells weaker (f0.125 k6 3,563; f0.1/f0.15 near 0); at lev 4 (the "other account
types" reading) PASS at 12,944 / cash 2,245.

Stage B (current engine, `scripts/cfdfirms4b_20261221.py`, `docs/jx_runs/cfdfirms4b_b1_20261221.txt`, re-run identical):
AIFO 2-Step 100K **$27,679/yr 2024-26 on real ticks, cash $3,143** (2021-23 28,724; 2016-20 14,485 on bars). At lev 4:
$11,241, cash 898. Same engine: FunderPro 29,828 / 6,468, FundingPips 26,836 / 2,664.

**Verdict:** AIFO 2-Step is SIMILAR and the cheapest-cash new CFD account after FundingPips (8.8x $/yr per cash dollar).
Not bought until Jx decides (money). Before money, read once more on aifo.com: (1) the 2-Step funded leverage (1:50+
vs 1:10: $27.7K vs $11.2K); (2) the EA "same strategy across different accounts" line; (3) the account-cycling clause.
Payout record not checked (no third-party payout data read). AIFO 1-Step fails.

## Addendum B (2026-12-21, before any batch-2 pricing): batch-2 desk screen (third-party review pages)
Render `data/public/prop7_render_cfd84a_cfd84b.json.gz` (79 review pages; propfirmreviews.net, dailyforex, yourfunding,
fundedenigma, bestprops). The bot is MQL5, so a firm must offer MT5.
- **Out (third-party says no bots or bots need approval):** EagleTrader, Elites Funding, One Stop Prop, Axis Funded,
  Rebels Funding, FundedFast, Lionheart (live), SageFX, Tiger Funded (banned when funded), Noctorial (approved list),
  Dolvero (compliance review), TopTier Trader (approval), SabioTrade (written permission), Funded Academy (batch 1).
- **Out (no MT5):** The Concept Trading (TradeLocker), Quantum Funding (cTrader), The Nomad Trader, Upside Funding,
  MeritFunded (own terminal), TradeXProp, VeloTrade (DXtrade), Pipster (Match-Trader).
- **Out (rules not public / site dead / not sold):** Global Forex Funds, MFA Traders, Prop Nimbus, CK Capital, Get Funded
  Now (help site gone), DNA Funded (domain dead), Upcomers (challenges removed 22 Nov 2026), Pipcy (funded account
  agreement not published: 404), AquaFunded (review 404; earlier Malaysia out).
- **Official sites rendered next (batch 3a, EA allowed per reviews):** Amadeux, FundedVerse (EA banned only on funded
  Ultra/Instant), Investabl, Next Level Funded, Octofunded, Pipstone Capital, Plutus Trade, Prop Number One (payout
  complaints), SFX Funded (closure complaints), Space Funded (2-min minimum hold), NYS Markets, Quant Tekel, WeMasterTrade,
  Eightcap Challenges, FTUK, FundYourFX, Funded Trader Markets, Clickfunded, WeGetFunded, Hantec Trader, Vest Markets,
  Top Trader Prime (EAs must be declared), OspreyFX, Pip Traders Funding.
- **Batch 3b (EA status unknown):** Alpine, Capital Mint, Firewood, Forexive, Trio Funded, Prime Bullwaves, Day One Funded,
  FunderBlu, Funded by Elevate, Pinex, Papaya, Atlas Funded, Hydra, Propvator (Funded-X).
Each firm that passes Stage 0 on its official pages (MT5, EAs on funded, Malaysia, rules complete, price) is added to
`BATCH` in `scripts/cfdfirms4_20261221.py` with its sources in a later addendum before it is priced.

## Addendum C (2026-12-22, before any batch-2 pricing): official-site screen of batches 3a and 3b
Renders `data/public/prop7_render_cfd85amx_n24.json.gz` (3a, 450 pages) and `data/public/prop7_render_cfd85alp_n14.json.gz`
(3b, 302 pages). Stage 0 tests, in order: MT5 offered; our own EA allowed on funded accounts without approval; Malaysia
not restricted; rules complete; price shown.
- **Out, bots need approval or are banned:** NYS Markets (approval), FTUK (no bots), Clickfunded (verified bots only),
  Alpine Funded ("EAs that place trades by themselves" not allowed), Prime Bullwaves (pre-approved EAs only),
  PineX Capital (help article: EAs, bots and copiers not allowed on any account).
- **Out, no MT5:** SFX Funded, FundYourFX, Space Funded, Next Level Funded (Match-Trader / Platform 5 / DashTrade),
  Vest (own perps), Capital Mint (Match-Trader / Platform 5), Forexive (Platform 5 on every model), Firewood (own
  FireTrader browser platform), Day One Funded, Funded by Elevate, Papaya (DXtrade / MatchTrader / cTrader / PropX).
- **Out, site unreadable or not a firm:** Top Trader Prime (404), OspreyFX, Pip Traders Funding (403), Prop Number One,
  Trio Funded (bot-check page only), Propvator (the rendered domain is a review site, not Funded-X).
- **Out, too small or wrong model:** Pipstone (max $20K, bots only "human-like"), WeMasterTrade (copy-trading model,
  max $50K), FunderBlu (terms: "You will not use automated tools or bots"; platform not shown).
- **Still in play, rules or price incomplete (batch-4 render `cfd86*` queued 2026-12-22):** Investabl, WeGetFunded,
  FundedVerse EA 1-Step, Funded Trader Markets 2-Step Plus, Amadeux 2 Etapas, Eightcap One Phase, OctoFunded 2-Step,
  RZR (Hantec), QT Funded, Plutus.
- **Still in play, batch-5 render (`cfd87*`):** Atlas Funded (MT5, "EAs & copiers allowed" on evaluation and funded;
  Instant 50K $210 sale / $381: 3% daily, 5% EOD trailing, 20% consistency, 14-day payouts, 90%; 1-/2-Step rules not
  rendered; country list not read) and Hydra (instant only; MT5 for forex/CFD; 3% daily, 4% trailing on equity capped at
  the initial balance, best day 15/50/25% by tier, buffer 5/8/0%, 75% split; index leverage 5x; restricted list
  excludes Malaysia; EAs banned only where they copy trades; prices not rendered).
OctoFunded is priced as **flagged** (EAs run "on the platform or through the OctoFunded Robot API"; MT5 only under "other
platforms"), not "rules read". Every firm that clears Stage 0 is added to `BATCH["2"]` with sources in Addendum D before
it is priced; grid, choice rule, gates and costs are unchanged from the batch-1 rules above.

## Addendum D (2026-12-22, before pricing): batch 2 = OctoFunded 2-Step 100K (flagged)
Source: octofunded.com 2-Step table and rulebook in `data/public/prop7_render_cfd85amx_n24.json.gz`. Rules: step 1 10%,
step 2 5%, 5% daily, 10% static floor (90% of initial, never moves), 3 days per phase, no consistency; funded: first
payout after 14 days then weekly, 80%, fee refunded with the 1st payout; leverage 1:100 on every program. Fee: list
$688 (holiday sale $529 not used). Sizing leverage 20 (as AIFO 2-Step; Octo margin rule not found).
Engine limit: `('every', 7)` reviews from the first funded trade, so the first payout can come one week earlier than
the 14-day rule (slightly optimistic; stated with the result). Label **flagged**: bots run "on the platform or through
the OctoFunded Robot API" and MT5 appears only under "other platforms"; Malaysia list (Terms) not read.
Run: `CFDF4_BATCH=2 uv run python -u -m scripts.cfdfirms4_20261221 | tee docs/jx_runs/cfdfirms4_b2_20261221.txt`.
Grid, choice, gates and costs as batch 1. Remaining batch-3a/3b firms go in batch 3 (Addendum E) once their rules are read.

## Addendum E (2026-12-22, reporting only): days to first payout for Stage B programs
Jx asked for faster payouts. Stage B now also prints, with `CFDF4_FIRSTPAY=1`, the CFDFINAL2 first-payout context
(`scripts/cfdboost_20261218.first_pay`: starts every 2nd trading day 2024-01..2026-04; days to first payout median / 90%,
fees paid by then, median first payout, share never paid). Context only: no gate, choice or $/yr changes. Re-run for
batch 1 (AIFO) to fill its dashboard row.

## Addendum F (2026-12-22, before pricing): batch 3 from the batch-4 render
Render `data/public/prop7_render_cfd86ftm_cfd86amx_cfd86e8c_cfd86inv_cfd86wgf_cfd86fv_cfd86rzr_cfd86qt_cfd86plu.json.gz`.
Nine programs in `BATCH["3"]` of `scripts/cfdfirms4_20261221.py`, each with its rules, sources and every assumption in
the comment above it. Fees at list price (no sale codes); EUR at 1.15 USD. Rules the engine cannot model are named and
are optimistic for the firm: challenge-phase consistency / best-day rules (FTM Nitro 50%, Investabl Pro 40%, WGF 40%,
FundedVerse 30%) and first-payout delays longer than the cycle (Amadeux 28 d, FundedVerse 21 business days).
Floating-loss rules at 1% of the account (FTM 2-Step Plus "Shield", QT Two) are run at risk 0.8% with a 1% floating
loss counted as a lost account (pessimistic: the firms cut the split or soft-breach instead).
Label "rules read": FTM 1-Step Nitro, FTM 2-Step Plus, Investabl Ultra, FundedVerse EA 1-Step (official pages: MT5,
bots allowed on funded, Malaysia not restricted; FTM's public ledger shows $421K paid to Malaysia). Flagged: Investabl
Pro (best day not modelled), WGF (eval consistency), Amadeux (phase-2 target assumed 5%, countries unread), Eightcap
(EA rule and payout cycle unread), QT Two (EA rule unread).
**Out at this step:** RZR (every rules page 404), Plutus (bot answer did not render; MT5 entity only for some plans;
sizes/prices not readable), QT One (70%, 6% trailing, 1% floating), QT Power (rules page ambiguous: "2 steps" with
one target), WGF 1-Step (drawdown type and daily limit not shown), Investabl Instant (max $8K).
Grid, choice, gates, costs and Stage B as batch 1; Stage B also prints first-payout timing (Addendum E).
Run: `CFDF4_BATCH=3 uv run python -u -m scripts.cfdfirms4_20261221 | tee docs/jx_runs/cfdfirms4_b3_20261221.txt`.

## Addendum G (2026-12-22, after batch 3): Investabl Pro with its best-day rule
Batch 3 gave Investabl Pro 50K SIMILAR but flagged, because its 40% challenge best-day limit was not modelled. The
engine's evaluation phases already accept `cons` (best day <= share of profit at pass); `ev()` did not pass it. Batch
`3g` re-prices Investabl Pro with `cons=.4` in the challenge ("rules read"), and with `cons=.4` also on funded payouts
(the page does not state a funded best-day rule; conservative context). Same grid, choice, gates and costs; the batch-3
number without the rule is superseded. Stage B (with first-payout timing) follows only if the challenge-only version is
SIMILAR.

## Addendum H (2026-12-22, before pricing): batch 5 (Atlas Funded, Hydra)
Render `data/public/prop7_render_cfd87atl_cfd87hyd.json.gz`. The 1-Step / 2-Step / Access cards did not render (clicks
failed), so only Atlas Forex Instant is priced: `BATCH["5"]`, Instant Zero (no consistency) and Instant Standard (20%)
at the $635 list price for 100K, both flagged (which model the card shows, index leverage and the country list were
not readable). **Hydra out:** prices not shown on any rendered page; withdrawals once every 30 days after the first;
75% split; 4% trailing on equity; its own country table shows payouts in 34 countries since 2022, $282K in its top
country. Same grid, choice, gates and costs.

### Result, batch 5 (Atlas Instant; `docs/jx_runs/cfdfirms4_b5_20261221.txt`)
Atlas Instant Zero 100K at $635: $61.1K/yr 2024-26, cash 5,080, SIMILAR (flagged); coin flip median $45.0K (real at the
90th percentile): mostly the product's structure, and $635 is probably not its price (the FAQ says Instant Zero has no
consistency rule, while the $635 card shows 20%, so the card is Instant Standard). Atlas Instant Standard 100K at
$635: $30.0K/yr, cash 6,985, ratio 4.3, SIMILAR (flagged); coin flip median $13.9K (89th pct); neighbour cells weak
(f0.125 k6 9.7K, f0.2 k6 -5.9K); one losing year (2026, -6.9K).
**Not "rules read", Stage B not run.** The Atlas terms say every funded account also has a per-account trader agreement
with clauses 4.5 "Atlas Protector" (a loss limit) and 4.15 "floating loss cap", values not public; and clause 5.6:
"Sizing trades so that one loss uses about the whole Atlas Protector limit, three or more times in a payout cycle" is a
gambling-style strategy (review, payout held, account may be closed). The bot's fixed 1% stop could be exactly that.
Country list not found on any rendered page. Hydra out (prices not shown).
