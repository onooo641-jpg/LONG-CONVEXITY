# PREREG SAMEFIRM (2026-12-29): is another $10K programme at the same firm better than the one we picked?

**Question (Jx: "find ways to improve profit, shorten payout time and reduce capital for plan C and all other 10K accounts, without doing the opposite").** At every passing firm one programme was picked, most of them at $100K, before clean mornings, the corrected costs and the $10K size limits were in. The other programmes of the same firms were never priced at $10K with today's simulator. Same firm, one account, same bot: no new firm, copying or hedging question.

## Candidates (rules from the firms' own pages, read 29 Dec, unless marked)
| Now | Candidate | Fee | Challenge | Funded | Index leverage, size limit used |
|---|---|---|---|---|---|
| FundingPips 1-Step Flex ($77) | 2 Step Standard, 3% daily | $59 (third party) | 8% then 5%, 3% daily, 10% fixed, no minimum days | 3% / 10%, every 14 days 80%, fee back with the 4th payout, resets 12 / 10 / 7% off | 1:20 challenge, funded as now |
| same | 2 Step Standard, 5% daily | $72 (third party) | same, 5% daily, 3 days a phase | 5% / 10%, same | same |
| FTMO 2-Step Swing | 2-Step **Standard type** | $98, same price | same targets and limits | same, but no order may fill within 2 minutes of a Fed decision or Fed minutes: the bot does not trade on those about 16 days when funded | **1:50** (official blog) against 1:15: up to 20x instead of 6x / 10x |
| same | 1-Step | $87 | 10%, 3% daily, 10% below the best end-of-day balance, best day at most half of the profit | same, 90%, no fee back | 20x |
| CMC Direct ($149) | Classic | $99 | 8% then 5%, 5% daily, 10% fixed, 3 days a phase | 5% / 10%, 80%, fee back at the pass | 20x as now |
| Audacity Ability One | Ability Challenge 2-Step | $79 | 10% (7.5% daily, 15%), then 5% (5%, 10%), 4 days each | 5% / 10%, no best-day rule, 75% (85% over 10%), fee back with the first payout | 20x as now |
| AIFO 2-Step | 1-Step | $89 | 10%, 3% / 6%, 2 days | 3% / 6%, 80% | 1:10: 6.7x |
| WSFunded Ultra | 2-Step 8% + 5% | $87 | 5% / 8%, 4 days each | same | 1:20: 8x or 13.3x |
| same | 1-Step | $95 | 10%, 4% / 6%, 4 days | same, first after 30 days | 1:10: 6.7x |
| same | 6% + 6% | $109 | no daily limit, 6% | same | 1:20: 8x or 13.3x |
| Finotive 1-Phase | 2-Step | $100 (third party) | 7.5% then 5%, 4.5% / 9%, 2 profitable days each | same | 1:40 |
| Blueberry Prime | 1-Step | $75 (third party) | 10%, 4% / 6%, no news days | same, 3 profitable days, at most 1.5% per trade | 1:10: 8x as now |
| FXIFY Pay Later | 1-Phase Static | $109 (third party, December) | 10%, 3% / 6%, 5 days | same, 10 days and 3 profitable days, fee back | 1:10: 6.7x |
| same | 1-Phase | $89 | 10%, 3% / 6% trailing on balance | same, first on demand, then 30 days, fee back | 6.7x |
| same | 2-Step Trailing | $89 | 10% then 5%, 4% / 10% trailing | same | 6.7x |
Out at the desk: FundingPips Labs (only $100K), Zero (live 5% trailing, 7 profitable days, failed before), 2 Step Pro / Flex (failed 24 and 27 Dec), BrightFunded 1-Step Daily (loses money), FXIFY 2-Phase Static (25% best-day rule), FXIFY Pro (day profit and payouts capped), all instant accounts.

**Also priced here**
- **Finotive's own size limit at $10K** is 30x (terms, table by size); we use 12x, which is the $100K limit. Tested: 20x with nothing else changed.
- **Fees given back that our figures leave out:** Finotive (terms 8.5, 14.2): the challenge fee comes back if the funded account is in profit on day 30 after funding, without a payout. Strict reading used: balance above the start on that day.
  BrightFunded (article 13367202): after 10% growth on the funded account and its payout, the next account starts with 15% of the challenge profit ($195 on $10K), paid out with the next payout at 80%; it must be asked for. Counted separately.
- **FTMO's change of 17 December** (Swing bought in "selected countries": second target 6%, daily limit 3%): shown as a conservative case for the present account.

## Rule and decision times
Bot unchanged: one US100 trade a day, direction and clean / messy known at 09:35, size from the balance before the entry and fees paid / money received so far; Fed days from the published calendar; day-30 and bonus dates from the account's own dates. No trade is dropped by a later outcome.

## Simulator
`scripts/samefirm_20261229.py` on the simulator behind the tables (COSTLIM=1). **Check before any result:** with today's programmes and every new feature off, identical to the tables' simulator (0 differences in at least 400 histories); a FundingPips 1-Step Flex written in the general simulator against FundingPips' own simulator (profit within 3%).

## Stages
**1 (kill only), 2016-23, slow calendar, 200 histories, seed 2201:** 48 random settings (seed 1): challenge risk 1.0 / 1.4 / 1.8 / 2.4%, messy mornings x0 / 0.5 / 1, second phase x0.7 / 1, funded risk before the first payout 0.7 / 1.0 / 1.4 / 1.8%, after 1.0 / 1.4 / 1.8 / 2.4% (inside each firm's per-trade limits: Finotive 1.65%, Blueberry 1.25%), clean mornings when funded always / after the first payout / never, pause 3 / 5% / none, request the firm's minimum or 2%. Then all one-step changes of the best two on seeds 2202-2203.
Killed if the best setting earns less than 0.9x today's account a year. FundingPips candidates: killed if, with the $154 limit, both the chance of a payout and the first-year money are below plan C.
**2, the same search depth as today's accounts have (2016-23, seeds 2211-2214):** challenge risk by balance band, once 4 or 8 fees ahead x1.25 / 1.5, size limit. Choice: most profit a year among settings that are not worse than today's account in first-money day, own cash (middle, bad case, average) and first-year money.
**3, fresh histories (seeds 2221-2226), both markets, slow and quick calendar:** PASS if in all four cells nothing is worse by the usual check (`worse()`: days, slow case, own cash, bad case, average cash, first year, losing first years), profit a year not lower, and on average at least one of: profit +5%, own cash -10%, first money 5 days earlier. With the full and the bad edge profit not below -1%.
A pass is repeated identically, gets the per-trade limit audit and the rules gate, a second reading of the firm's rules page, and settings files. One search per candidate, no second grid.

Refunds: counted if the checks pass; they need no settings.

## Amendment 1 (29 Dec, before any candidate was simulated): three mistakes found by the check against FundingPips' own simulator
1. **The pause was written the wrong way round in the simulator for the ten other accounts.** It paused while a payout was *not yet possible* (too few trading days, best day too big) and traded on while one was waiting. The bot (`InpPausePct`) does it differently: at or above the level it never trades until the money is taken out. With the settings files of today that would freeze the bot at **WSFunded** (4 trading days needed) and **Audacity** (best day at most half), for good; at Finotive it costs 0 to 5%. Nobody has bought these accounts yet.
   Measured on 400 histories a cell (2016-23 slow, quick, 2024-26 slow, quick), against the table's figure: no pause: Finotive 0.0 / 0.0 / 0.0 / 0.0%, WSFunded -0.1 / +2.7 / -3.8 / -4.3%, Audacity +6.0 / +1.2 / +1.1 / +0.8%. A pause that waits only once everything but the date is met adds about 1% to that and would need a change in the bot: not worth it.
   **Fix: the three settings files lose their pause (`InpPausePct` 0) and these three accounts are priced without one, here and in the tables.** Candidates: the pause works as in the bot; a pause is only tried where the firm has no day or best-day condition.
2. FundingPips' simulator cancelled 10 winning trades near news in the challenge as well; the firm allows news trading there. Fixed (`NEWS_EVAL`).
3. FundingPips' simulator let a paused bot trade once more on the pay day. Fixed (`PAY_DAY`): the payout is asked for first.
After the fixes the general simulator and FundingPips' own, written separately, give identical results for the same account.

## Stage 1 result (`docs/jx_runs/samefirm_stage1_20261229.txt`, 2016-23, slow)
Killed: FundingPips 2 Step Standard 3% and 5% (chance of a payout at most 68%, plan C 72%; first-year money at most $2,448, plan C $2,736-3,082), AIFO 1-Step (-54%), WSFunded 1-Step (-26%) and 6+6 (-49%), Blueberry 1-Step (-42%), FXIFY 1-Phase (-75%) and 2-Step Trailing (-75%).
Go on: FTMO Standard (+145%), CMC Classic (+88%), Audacity 2-Step (+21%, first money day 130 -> 64, own cash 395 -> 237, nothing worse), FTMO 1-Step (+27%), FXIFY 1-Phase Static (+22%), WSFunded 8+5 (+16%), Finotive 2-Step (-5%). Except at Audacity the best settings use more own cash or a few days more than today's account.

## Amendment 2 (29 Dec, after stage 1, before stage 2)
1. **Settings-file replay (`scripts/files_replay_20261229.py`):** every decision taken from the .set files the way the bot reads them. Identical money at Blueberry Prime, Blueberry Flex, FXIFY, FTMO. Different: the three pause accounts (amendment 1); **AIFO, BrightFunded, Audacity**: the pages say a later account starts with the after-first-payout file, the simulator started it at the smaller first risk; the simulator now follows the files (`cf2`). **FundingPips**: the funded file's size limit is 15x, the simulator used 15.84x (only binding in calm years): the simulator now uses 15x.
2. **Stage 2 is split at the first payout**, because own cash and days depend on what happens before it and the yearly profit on what comes after: until the first payout: challenge risk 1.0 / 1.4 / 1.8 / 2.4%, messy mornings x0 / 0.5 / 1, second phase x0.7 / 1, funded risk 0.7 / 1.0 / 1.4 / 1.8% on clean mornings only or on all; afterwards: challenge 1.4 / 1.8 / 2.4%, messy x0.5 / 1, funded 1.0 / 1.4 / 1.8 / 2.4% on clean mornings, once 4 fees ahead x1.25 / 1.5 or 8 fees ahead x1.5. Every one of these is a settings file the bot can already load. Balance bands and other size limits are not searched.
   Order: the first part on seed 2211, its best 12 on 2212-2213; the second part on 2214; the best of both together on all four. Sorted by how far own cash and days are above today's, then by money. Choice = most profit a year with nothing worse; if there is none, the candidate is reported but cannot pass.
   Stage 3 stays as registered (fresh seeds, nothing worse in all four cells).

## Amendment 3 (29 Dec, after stage 2 of Audacity, FTMO Standard and CMC Classic, before any of the following is run)
**Stage 2 so far (2016-23, 800 histories):** Audacity 2-Step has a choice with nothing worse (+34% a year, first money day 133 -> 77, own cash 395 -> 237) and goes to stage 3. FTMO Standard (+150%, day 115 -> 81) needs more own cash (196 / 784 -> 294 / 1,440); CMC Classic (+99%, own cash 447 / 1,714 -> 297 / 1,188) pays 8 days later. Under the registered rule both fail.
**Their disadvantages arise before the first payout, their gain mostly after it.** One follow-up, the only one: **"today first": until the first payout exactly today's account, settings and size limits; the other programme or size only afterwards.**
| Arm | Until the first payout | After it |
|---|---|---|
| H1 FTMO | Standard type bought from the start (same price and limits), today's settings files and size limits (6x / 10x), no trade on Fed decision and minutes days when funded | Standard type at up to 20x |
| H2 CMC | Direct $149, today's settings | when that account fails, later accounts are Classic $99 |
| H3 WSFunded | Ultra, today's settings | later accounts: 2-Step 8% + 5% at up to 13.3x |
| H4 FXIFY | Pay Later, today's settings | later accounts: 1-Phase Static |
| H5 Finotive | 1-Phase, today's settings (12x) | the same account at up to 20x |
Known at each decision: whether a payout has been received; the programme is chosen when the next account is bought.
**Search:** the second-part grid of amendment 2 (challenge 1.4 / 1.8 / 2.4%, messy mornings x0.5 / 1, funded 1.0 / 1.4 / 1.8 / 2.4% on clean mornings, x1.25 / 1.5 once 4 fees ahead or x1.5 once 8 fees ahead; Finotive funded at most 1.65%) on seed 2214, the best six on seeds 2211-2214, 2016-23, slow. Choice: most profit a year with nothing worse.
**Decision:** stage 3 as registered: fresh seeds 2221-2226, both markets, slow and quick, nothing worse in all four cells, profit not lower anywhere and +5% on average; full and bad edge not below -1%. Check first: with the second part equal to today's settings the result equals today's account except for the Fed days.

## Amendment 4 (29 Dec, before any stage 3)
1. Audacity's commission ($10 a lot = 1 point) was missing in stages 1 and 2 on both sides; added, stage 2 repeated (+40%, first money day 141 -> 77, own cash 474 -> 237, nothing worse).
2. The choice there risks 3.6% on a trade once 8 fees ahead. **No trade may risk more than 2.4%, steps included,** the biggest size in any file so far (discretionary bans on "excessive risk" at Audacity and "overleveraging" at FTMO). Stage 2 of Audacity is repeated with that limit; for the follow-up arms the limit applies to the choice as well. This only takes settings away.

## Stage 2 (all seven, 2016-23, 800 histories; `samefirm_stage2_20261229.txt`, Audacity with its commission `samefirm_stage2_audacity_20261229.txt`)
Choice with nothing worse: Audacity 2-Step. None: FTMO Standard (+153%, more own cash), CMC Classic (+99%, 8 days later), WSFunded 8+5 (+22%, more own cash), FXIFY 1-Phase Static (+27%, more own cash), FTMO 1-Step (+30%, more cash, later), Finotive 2-Step (-4%).
Follow-up arms (`samefirm_todayfirst_20261229.txt`): choice with nothing worse at H1 FTMO, H2 CMC, H5 Finotive; none at H3 WSFunded and H4 FXIFY.

## Stage 3 (fresh histories, 1,200 a cell; `samefirm_stage3_20261229.txt`)
| | Profit a year (lowest cell) | Own cash | First money | Verdict |
|---|---|---|---|---|
| **Audacity 2-Step** (2.4% challenge every morning, funded 1.8% clean until the first payout, then 2.4%) | **+40% (+32%)** | **-33%** | **56 days sooner** | **PASS**; full edge +22% at least, bad edge +41% at least, nothing worse in any of 12 cells |
| **H2 CMC** (Direct as today until the first payout; then funded 2.4% clean, and later accounts are Classic at 2.4%) | **+96% (+91%)** | same or lower | same | **PASS**; full edge +83% at least, bad edge +88% at least, nothing worse in any of 12 cells |
| H1 FTMO (Standard type, 20x after the first payout) | +26% (+10%) | average cash 1-6% more | 2024-26: 2 to 4 days later | FAIL |
| H5 Finotive (20x after the first payout) | +11% (+9%) | bad case up to 8% more | same | FAIL |
Closed. No second grid.

## Table (written before it is run)
`scripts/firms10k_20261229.py table`: all eleven $10K accounts on the histories of the present table (seeds 311-314, FundingPips 871-876), with everything decided today: pause and later-account risk as in the settings files (amendments 1, 2), FundingPips' three simulator fixes and plan C (clean mornings until the first payout ever) with an open budget, free growth where FREEGROW counts it, Audacity 2-Step and CMC Direct-then-Classic.
`budget`: chance, day and size of the first payout when only $79, $149, $154, $158 or $298 is available at the two new plans against plan C; information, no search.
`audit`: planned loss, open loss and position size per trade at the two new plans.
`extras`: Finotive's day-30 refund, BrightFunded's reward, FTMO Swing with 6% / 3% (counted separately).

**Added 29 Dec, before the run (Jx: "Funding pips still the best?"):** `same`: all eleven $10K accounts with the same $158 at most (Jx prepares $154; four dollars more give the $79 accounts their second try), present settings, slow calendars, the histories of `budget` (seeds 2231-2234). Chance, day and size of the first payout, first-year money. Information, no search, no setting changes.

## Put into use (29 Dec)
- `00_JX_START_HERE/presets/audacity2step10k_*.set` (Audacity 2-Step). `scripts/files_replay_20261229.py`: every $10K settings file against the simulator behind the table, 100 histories an account: **0 differences at all ten accounts that use files** (`docs/jx_runs/files_replay_20261229.txt`, now also a test: `tests/test_files_replay.py`; it fails when a file's risk is changed by 0.1).
- CMC bot (`00_JX_START_HERE/cmc_pc/bot.py`): 2.4% on clean mornings after the first payout; Classic: 2.4% on every morning in both phases (8%, then 5% from the balance that phase 2 starts with, three trading days in each), 1.0% funded until the first payout, then 2.4% on clean mornings. The Trader API shows no phase, so the bot keeps it itself: after 8% it waits two evenings (CMC confirms a pass within two business days), then measures phase 2 from that evening's balance. Replay through the real bot, all weekdays 2016-26: Direct 1,526 trades and Classic 1,987 trades, one difference in each (16 March 2020, market halt, no 09:35 candle: no trade is right). `docs/jx_runs/cmcbot_replay_20261229.txt`.

## Amendment 5 (29 Dec, written before the run): prices nobody tuned on, Nasdaq 2013-15
Why: on 22 December Audacity's 2-Step at $100K (1% risk rules of that time, every morning also when funded) lost money on NQ 2013-15. The rules above do not contain those years, so both passes and plan C are now run on them: `scripts/samefirm1315_20261229.py`, builder of PLAN1015 (checked on 2016-23 first, at most 10% away from the table), 57% edge, slow calendars, 800 histories.
Reading: the pass stands or falls with stage 3 as registered. If a new plan **loses money** on 2013-15, it is shown only as a choice. If it earns less than the firm's old plan there, the pages say so.

**Result (800 histories each, builder check -0.3% to +3.3%: ok; `docs/jx_runs/samefirm1315_20261229.txt`):** both new plans make money on 2013-15 and more than the old ones.

| Nasdaq 2013-15 | Old plan, a year | New plan, a year | First money day | Own cash typical / bad | Below zero after a year |
|---|---|---|---|---|---|
| Audacity (Ability One -> 2-Step) | $2,688 | **$3,378 (+26%)** | 182 -> 107 | 711 / 2,518 -> 395 / 1,738 | 31% -> 19% |
| CMC (Direct -> Direct, later Classic) | $1,903 | **$3,504 (+84%)** | 46 -> 46 | 596 / 2,304 -> 596 / 1,982 | 22% -> 18% |
| FundingPips (every morning -> plan C) | $2,916 | $2,821 (-3%) | 73 -> 98 | 145 / 583 -> 145 / 511 | 5% -> 8%; with $154: payout 59% -> **66%** |

The 2-Step's loss of 22 December came from the old rules (no clean mornings when funded, old size limits), not from the programme.
