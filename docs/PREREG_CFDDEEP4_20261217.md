# PREREG CFDDEEP4 (2026-12-17): better strategies, setup levers and more programs for the CFD prop book

Jx: "Once more, with better setup advantages and strategies and config with more firms." Follows CFDDEEP2 (20 PASS
programs, `docs/PREREG_CFDDEEP2_20261217.md`). Search gate: same payer (prop-firm fees), executable day-by-day replay.

## Part S: multi-market strategies (script `scripts/cfddeep4_20261217.py`)
- Data: Databento 1m continuous futures as CFD proxies: NQ = US100, ES = US500, YM = US30 (local, 2015-2026-10-28).
  RTY dropped (data start 2017-07; not offered at every firm). Costs (round trip, assumed CFD level): US100 1.5 pts,
  US500 0.5 pts, US30 3.0 pts; gate at 2x.
- Book: one account trades every market in the chosen set on each day it signals. Total risk per day r ∈ {0.5, 0.75,
  1}% (capped programs {0.5, 0.75}%) split equally across the markets in the set; stop = s × entry price, s ∈ {0.08,
  0.10, 0.15, 0.20, 0.30}%; target k × stop, k ∈ {2, 3, 4, 6}; flat at 12:00 or 15:55 NY. Day rows are merged across
  markets: P&L summed, MAE and MFE summed (as if every market hit its worst point at the same moment; conservative for
  loss limits and trailing floors); total notional capped at the program's leverage.
- Rules (decision inputs known at entry): OD 09:35/09:45/09:50/10:00/10:30 (sign of close at t minus 09:30 open),
  ORB15/ORB30 (first break of the opening range before 12:00), **new** ODT 09:35/09:50 (OD only when it agrees with the
  20-day trend: last RTH close vs the mean of the last 20 RTH closes, all from previous days), ODF 09:50 (fade, control,
  never selected).
- Market sets: all 7 non-empty subsets of {NQ, ES, YM}. Configs per program: 10 rules × 5 × 4 × 2 × 7 × 3 = 8,400
  (5,600 for capped programs).
- Programs: the 20 CFDDEEP2 passes with their modelled rules (Addendum A/B), unchanged.
- Selection, windows, gates: as CFDDEEP2 (chosen on mean of 2016-20 and 2021-23 with both ≥ 0; 2024-26 read once;
  PASS needs 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49%, 2x cost > 0, slippage > 0, neighbour median > 0). Slippage
  here: +0.01% of price on every stop exit (≈ 2 NQ pts today). Reported beside it: best NQ-only config, the top-20
  median, the fade control, and which market sets fill the top 50.
- Decision: Part S "improves" a program only if its chosen config is multi-market AND beats that program's CFDDEEP2
  NQ-only holdout figure; otherwise CFDDEEP2 stays.

## Part L: setup levers (on the PASS book, after Part S; script written before reading Part S output)
1. Promo fees: each PASS program re-priced at the discount price PropFirmMatch shows on 2026-12-17 (render `cfd53`),
   sensitivity only; verdicts stay on list fees.
2. Several accounts at one firm: combinations may hold up to 3 accounts of the same program (same config, so the same
   cash line times n), at most 6 accounts in total, only where the firm's allocation or account cap allows it
   (unknown cap -> max 2, flagged). Same budget selection as CFDDEEP2 (chosen on 2016-23).
3. Account size: where 50K and 200K fees are listed, the chosen config at that size (same % rules).

## Part F: more programs and firms
Challenge tables for 32 firms from PropFirmMatch (render `cfd53`, 2026-12-17). Programs at firms already cleared for own
bots and Malaysia that were not yet priced are added with the CFDDEEP2 NQ grid (and the Part S grid if Part S improves
programs); new firms go through Stage 0 (bots, Malaysia, closures) first. Fees at list price. Each is recorded in an
addendum here before it is run.

Every number from the day-by-day simulator (`scripts/cfddeep_firm_20261217.py`); re-run identical for PASS; ledger,
CANDIDATES (CFDDEEP4), NOTES_JX.

## Addendum C (written 2026-12-17 before any Part L or Part F output was read)
**Part F programs at firms already cleared for bots and Malaysia** (rules from the PropFirmMatch challenge tables in render
`cfd53`, 2026-12-17, third-party; list fee, EUR x1.10; unknown trailing lock = never locks; first-payout exceptions ignored;
leverage as the firm's existing entry). Run through the CFDDEEP2 grid, selection, gates and neighbour check unchanged
(`scripts/cfddeep4f_20261217.py`, which reuses `scripts/cfddeep2_20261217.py` the way cfddeep3 does):

| Program | Fee | Eval(s): target/daily/max | Funded: daily/max, payout, split |
|---|---|---|---|
| AquaFunded Elite 2-Step | 393 | 8%,5% / 4% / 12% static | 4/12, 14 d, 90% |
| AquaFunded Flex 1-Step | 481 | 10% / 3% / 12% static | 3/12, 14 d, 90% |
| AquaFunded Shark 2-Step | 472 | 8%,5% / 5% / 8% static | 5/8, 14 d, 90% |
| AquaFunded Shark 2-Step Pro | 279 | 10%,5% / 5% / 10% trailing equity | same trailing, 14 d, 90% |
| AquaFunded Shark 1-Step | 453 | 9% / 3% / 6% trailing equity | same, 14 d, 90% |
| AquaFunded Instant Standard | 505 | none | 3/5 trailing balance, 14 d, 90% |
| FXIFY 1-Phase | 549 | 10% / 3% / 6% trailing balance | same, 30 d, 80% |
| FXIFY 1-Phase Static | 659 | 10% / 3% / 6% static | 3/6, 10 d, 80% |
| FXIFY Lightning | 399 | 5% / 3% / 4% trailing balance | same, 14 d, 80% |
| FXIFY Pro 2-Step | 599 | 4%,8% / 4% / 8% static | 4/8, 10 d, 80% |
| FXIFY Trailing 2-Step | 549 | 10%,5% / 4% / 10% trailing balance | same, 30 d, 80% |
| FundingPips 1-Step Flex | 666 | 12% / 3% / 12% static | 3/12, 14 d, 80% |
| FundingPips 2-Step Flex | 555 | 10%,8% / 4% / 12% static | 4/12, 14 d, 80% |
| FundingPips 2-Step Pro | 466 | 6%,6% / 3% / 6% static | 3/6, 7 d, 80% |
| FundingPips Zero (instant) | 444 | none | 3/5 trailing equity, 14 d, 95% |
| FundingPips Lite 1-Step | 311 | 6% / 1% / 2% static | 1/2, daily (on demand), 80% |
| Goat Premium 2-Step | 697 | 10%,5% / 4% / 10% static | 4/10, on demand after 7 days of +0.5%, 85% |
| Goat HERO (instant) | 657 | none | 3/5 trailing equity, 14 d, 90% |
| Goat Blitz 1-Step | 658 | 3% / 3% / 5% trailing equity | same, 14 d, 80% |
| Hola Prime 1-Step Fly (+20% EA add-on) | 399 | 10% / 3% / 6% static | 3/6, on demand, 70% |
| Hola Prime 2-Step Fly (+20%) | 299 | 8%,8% / 3% / 6% static | 3/6, on demand, 80% |
| WSFunded Classic 2-Phase | 563 | 8%,5% / 5% / 8% static | 5/8, 10 d, 80% |
| WSFunded Ultra 2-Phase | 529 | 10%,5% / 5% / 10% static | 5/10, 10 d, 80% |
| WSFunded Instant Pro | 499 | none | 3/5 trailing balance, 10 d, 80% |
| BrightFunded 2-Step Bright | 525 | 8%,5% / 4% / 8% static | 4/8, 14 d, 80% |
| Tradeify FX Direct (instant) | 999 | none | 3/6 trailing balance locking at start, on demand, 20% consistency, Live rule as Classic |

Not priced: activation/pay-later programs listed at $1-$10 (WSFunded Power, FT+ Activation, FundedElite Flash, Leveraged
Turbo, AquaFunded Pay Later, Goat Promo $99, Atmos Nova $5): the second fee is not in the table. Programs with a 1%
daily limit except FundingPips Lite (one probe of the shape), and instants above $1,000, are left out.
**New firms** (Finotive, Blueberry, FundedElite, Crypto Fund Trader, Leveraged, Audacity): Stage 0 first from render
`cfd54`; any that clear get a further addendum before pricing.

**Part L implementation (fixed now):**
1. Promo: every PASS program (CFDDEEP2 book, Addendum B, and Part F passes) at its PFM discount price; EUR x1.10.
   A program with no discount shown keeps its list fee. Sensitivity only.
2. Size: for programs with 50K and/or 200K rows in `cfd53`, the chosen config at that size, with all three sizes priced at
   the PFM list price (so the comparison is like for like even where PFM's 100K list differs from the model fee).
   Reported as $/yr per $ of cash and per account slot.
3. Multi-account combinations over all PASS programs: per-program cap 3 for FTMO (EUR 400K allocation) and FundingPips
   ($300K), 2 for every other firm (flagged "cap unknown"), at most 6 accounts in total. Screening on daily P&L sums;
   the 30 best multisets per budget on 2016-23 are re-scored with the exact event-level line (`combo_line`) and the best
   exact one is reported. Budgets $5K/$10K/$15K/$20K/$30K, chosen on 2016-23 (both windows >= 0, worst dip <= budget),
   2024-26 read once.

Addendum C note (before running): the AquaFunded rows are dropped. The earlier Stage 0 (`cfddeep_firms_20261217.py`)
found AquaFunded offers Malaysia only instant accounts capped at $50K, so its challenge programs and the 100K Instant
Standard are not open to Jx.

## Results Part S (run 2026-12-17; re-run identical; `docs/jx_runs/cfddeep4_20261217.txt`)
All 20 programs pass the gates, but no program picks a multi-market config: 19 choose NQ alone, WSFunded chooses ES
alone. By the decision rule Part S improves no program and the CFDDEEP2 book stays. Multi-market sets are 0-13 of the
top 50 configs per program.
Context only (chosen after seeing data, not adopted): the stop as a % of price (NQ OD0950, stop 0.15%, k6, 1%) gives
much better 2016-20 figures than the CFDDEEP2 points stop at several firms, e.g. Funded Squad 20,318 / 31,512 / 35,324
and Monevis 20,033 / 24,393 / 33,405 $/yr (CFDDEEP2: 7,600 and 8,778 in 2016-20), and at most firms the fade control is
weaker (FundingPips 4,611, Goat 2-Step 3,446, FXIFY 1,078). A future test could pre-register the %-stop as the book.

## Addendum D (written 2026-12-17 after reading render `cfd54`, before pricing these programs)
Stage 0 of the new firms from their own pages (render `cfd54`, `data/public/prop7_render_cfd54.json.gz`):
- **Finotive Funding: clears.** Terms 7.10: bans EAs "not genuinely developed, owned, and controlled by the Trader" (own EAs
  allowed), except 2-Step Solo where all EAs are prohibited (Solo OUT). Malaysia: "Bank transfer Malaysia" is an official
  payment method; not on the restricted list page.
- **Audacity Capital:** homepage "EAs Allowed"; terms ban only third-party EAs, HFT and tick scalping (<2 min). Malaysia not
  mentioned -> priced as if allowed, flagged.
- **Crypto Fund Trader:** FAQ bans only HFT, tick-scalping, arbitrage and news EAs. Malaysia not mentioned; index CFD
  availability assumed -> priced as if allowed, flagged.
- **FundedElite:** terms ban third-party EAs/bots; own-EA answer not rendered -> priced as if allowed, flagged.
- **Blueberry Funded:** FAQ rendered empty, terms 404 -> priced as if allowed, flagged.
- **Leveraged:** no official page read (PFM only, <20 reviews) -> priced as if allowed, flagged.

Programs (PFM table rules, list fee, conventions as Addendum C, leverage 20 assumed), run through the CFDDEEP2 grid
unchanged (`scripts/cfddeep4g_20261217.py`):

| Program | Fee | Eval(s) | Funded |
|---|---|---|---|
| Finotive 1-Phase | 650 | 10% / 4% / 7.5% static | 4/7.5, 7 d, 80% |
| Finotive 1-Phase Pro | 914 | 10% / 4% / 8% static | 4/8, 7 d, 80% |
| Finotive 2-Phase | 595 | 7.5%,5% / 4.5% / 9% static | 4.5/9, 7 d, 80% |
| Finotive 2-Phase Pro | 744 | 7.5%,5% / 5% / 10% static | 5/10, 7 d, 80% |
| Audacity Ability One 1-Step | 699 | 10% / 3% / 6% static | 3/6, 14 d, 75% |
| Crypto Fund Trader 2-Phase | 660 | 8%,5% / 5% / 10% static | 5/10, 30 d, 80% |
| Crypto Fund Trader 1-Phase | 949 | 10% / 3% / 6% static | 3/6, 10 d, 80% |
| FundedElite 1-Step | 569 | 12% / 3% / 8% static | 3/8, 14 d, 80% |
| FundedElite 2-Step | 519 | 8%,5% / 5% / 8% static | 5/8, 14 d, 80% |
| Blueberry 1-Step Classic | 605 | 10% / 4% / 6% static | 4/6, 14 d, 80% |
| Blueberry Prime 2-Step | 893 | 8%,6% / 4% / 10% static | 4/10, 14 d, 80% |
| Leveraged ONE 1-Step | 188 | 6% / 3% / 6% trailing balance | same, 14 d, 80% |
| Leveraged Instant | 499 | none | 3/6 trailing equity, 14 d, 80% |

Left out: Audacity 2-Step (table row ambiguous), Finotive Instant (> $1,000), synthetic-index programs.
Passes join the Part L book (combinations), flagged ones marked in the output.

**Instant-account caveat (fixed now, applies to the verdict text):** the PFM table lists no consistency rule, payout cap or
minimum days for WSFunded Instant Pro, FundingPips Zero, Goat HERO and Leveraged Instant. Instant accounts usually have
them. Their figures are reported as "rules incomplete" until official pages are read (render `cfd55`).

## Results Part F, Addendum C (re-run identical; `docs/jx_runs/cfddeep4f_20261217.txt`)
16 of 20 PASS. Per account $/yr 2016-20 / 2021-23 / 2024-26, cash (2024-26 worst dip), fade control (ODF) 2024-26:

| Program | Config | $/yr | Cash | Buys/yr | Fade |
|---|---|---|---|---|---|
| WSFunded Instant Pro* | OD0935 S20 k6 | 31,599 / 67,498 / 56,211 | 5,049 | 35.4 | 48,380 |
| FundingPips Zero* | OD0945 S45 k3 | 21,826 / 47,995 / 40,281 | 6,174 | 28.7 | 21,626 |
| Tradeify FX Direct | OD0950 S20 k6 | 13,486 / 29,285 / 40,011 | 13,986 | 14.5 | 31,252 |
| FundingPips 1-Step Flex | OD0950 S20 k6 | 11,798 / 34,060 / 37,515 | 2,664 | 4.6 | 23,997 |
| WSFunded Ultra 2-Phase | OD0950 S20 k6 | 5,661 / 24,388 / 33,766 | 3,703 | 6.0 | 15,440 |
| Goat HERO Instant* | OD0945 S45 k3 | 17,326 / 39,100 / 31,486 | 9,395 | 28.7 | 13,154 |
| BrightFunded 2-Step | OD0950 S20 k6 | 6,073 / 28,633 / 28,329 | 4,722 | 8.1 | 11,646 |
| Hola 1-Step Fly (+20% add-on) | OD0935 S30 k6 13:30 | 8,266 / 20,584 / 26,267 | 4,298 | 11.0 | 13,427 |
| FundingPips 2-Step Flex | OD0950 S20 k6 | 5,846 / 29,838 / 25,323 | 3,330 | 5.0 | 22,123 |
| WSFunded Classic 2-Phase | OD0950 S20 k6 | 5,742 / 29,325 / 24,469 | 5,630 | 9.6 | 15,686 |
| Goat Premium 2-Step | OD0945 S30 k6 | 2,044 / 29,589 / 22,731 | 4,879 | 5.3 | 12,888 |
| FXIFY Pro 2-Step | OD0950 S20 k6 | 5,588 / 30,282 / 22,484 | 5,990 | 9.2 | 12,929 |
| FXIFY 1-Phase Static | OD0945 S30 k6 | 3,334 / 28,625 / 16,405 | 10,190 | 11.3 | 8,653 |
| FundingPips 2-Step Pro (0.75%) | OD0950 S20 k6 | 4,359 / 19,375 / 14,143 | 4,660 | 9.9 | 4,789 |
| Hola 2-Step Fly (+20%) | OD0950 S20 k6 13:30 | 6,227 / 9,692 / 12,028 | 5,382 | 15.2 | 2,151 |
| FXIFY 1-Phase | OD1100 S60 k4 | 1,631 / 4,196 / 4,101 | 6,039 | 11.0 | -4,866 |

Fail: FXIFY Lightning, FXIFY Trailing 2-Step, FundingPips Lite, Goat Blitz. *Instant with "rules incomplete" (Addendum D
caveat): no consistency rule, payout cap or minimum days modelled; ~29-35 purchases a year. The fade control earns most of
the figure again (WSFunded Instant Pro 48K of 56K): the money is the account structure, not the signal.
Combinations among these 16 only (one account each): $15K budget -> $228K/yr 2024-26 on $10.5K cash; this depends on the
three instants. The pre-registered union with all passes is Part L.

Addendum D note on Part L (before running Part L): with 49 PASS programs the full multiset enumeration (~26M books) is
too large, so the screen is a beam search per budget: start from single accounts, add one account at a time up to 6
(caps as Addendum C), keep the 3,000 best books by summed 2016-20 + 2021-23 $/yr among those with worst dip <= 1.05 x
budget, and collect every book meeting the full rule (both windows >= 0) into the top 30, which are re-scored exactly
(`combo_line`). Several programs of one firm may be combined (as in CFDDEEP2-U); the per-program caps still apply.

Addendum E (2026-12-17, after Part L run 1; mechanical fix + one added view, written before run 2):
1. Run 1's exact re-score looked only at the 30 best screened books; at $5K and $10K none of them stayed under budget on
   the exact line, so it printed "none" although single accounts fit (CFDDEEP2-U found FundingPips alone at $5K). Fix:
   the exact re-score walks down the screened list (top 3,000 kept) until it has 30 books that meet the rule exactly.
2. Added view 3d (as 3b) excluding the flagged firms (Addendum D) and the four instants with incomplete rules
   (WSFunded Instant Pro, FundingPips Zero, Goat HERO, Leveraged Instant): the "rules read" book.
Run 1 output is kept as `docs/jx_runs/cfddeep4l_run1_20261217.txt`.

## Results Part F, Addendum D (re-run identical; `docs/jx_runs/cfddeep4g_20261217.txt`)
All 13 PASS. Per account $/yr 2016-20 / 2021-23 / 2024-26, cash, fade control 2024-26:
- Finotive (cleared): 2-Phase 6,637 / 30,599 / 37,710 (cash 3,570; fade 15,784); 2-Phase Pro 7,576 / 32,630 / 32,778 (4,464);
  1-Phase 9,537 / 27,027 / 30,040 (3,900); 1-Phase Pro 9,814 / 24,629 / 7,384 (7,840).
- Flagged (priced as if allowed): FundedElite 1-Step 34,158 (cash 3,414), Crypto Fund Trader 2-Phase 30,912 (4,620; fade
  -2,555), Blueberry Prime 29,787, FundedElite 2-Step 28,375, Leveraged Instant 24,931 (rules incomplete), Blueberry 1-Step
  24,733, Leveraged ONE 21,556 (cash 1,880), Audacity Ability One 21,303, Crypto Fund Trader 1-Phase 13,170.

## Addendum F (2026-12-17, before running): Goat HERO re-priced on its official rules
Render `cfd57` (help.goatfundedtrader.com, Compare all models, Instant tab): HERO = 3% daily, 5% trailing, minimum 6
profitable days at +0.5% each, **1% maximum floating loss**, **15% consistency**, 90% split, 14-day cycle. The Addendum C
row missed the last three. Re-price with float_cap 1% (risk capped at 0.75% as for TFW), consistency 15%, 14-day cycle
with at least 6 trading days (6 profitable days approximated by 6 days; optimistic). Same grid and gates
(`scripts/cfddeep4h_20261217.py`). The Addendum C figure for Goat HERO is withdrawn; Part L figures that include it are
superseded by this re-price (it is not in the rules-read book 3d).
WSFunded Instant Pro, FundingPips Zero and Leveraged Instant stay "rules incomplete": their official instant pages did
not render (`cfd55`, `cfd56`). Goat's case shows instants carry rules the PFM table omits, so their figures are not used
in any recommendation.

## Results Part L (run 2 after Addendum E; re-run identical; `docs/jx_runs/cfddeep4l_20261217.txt`)
1. **Promo fees** (sensitivity): +3% to +30% per account in 2024-26, cash down 20-70%; biggest where the discount is deep
   (Finotive 65% off: 2-Phase 37,710 -> 40,946, cash 3,570 -> 1,250; Goat 1-Step 21,434 -> 26,923; WSFunded Rapid 17,521 -> 21,101).
2. **Account size**: 200K earns ~2x a 100K for ~2x the fee and ~2x the cash (ROI equal or a few points better); 50K is
   worse per dollar at every firm. Size is not a lever beyond "two 100Ks = one 200K".
3. **Several accounts per program** (3b vs 3a): helps at $10K-$15K (e.g. $15K: 258K vs 226K $/yr 2024-26), but those books
   are built on the rules-incomplete instants and are not used.
   **Rules-read book (3d)**, chosen on 2016-23, 2024-26 read once:

| Budget | Book | $/yr 2016-20 / 2021-23 / 2024-26 | 2024-26 cash |
|---|---|---|---|
| $5K | FundingPips 1-Step Flex + Hola 1-Step Fly | 20,064 / 54,644 / 63,782 | 3,779 |
| $10K | TFW + FundingPips 1-Step Flex x2 + Goat Premium | 38,853 / 118,504 / 121,015 | 10,619 |
| $15K | Funded Squad + TFW + FundingPips 1-Step Flex x3 + Goat Premium | 58,250 / 189,400 / 194,283 | 16,262 |
| $20K | Funded Squad + TFW + FundingPips 1-Step Flex x3 + Finotive 2-Phase Pro | 63,782 / 192,441 / 204,329 | 17,630 |
| $30K | Funded Squad x2 + Atmos Instant + FundingPips 1-Step Flex x3 | 60,570 / 206,863 / 220,359 | 19,285 |

   CFDDEEP2-U at $15K was 47,560 / - / 157,136 (cash 14,535): the rules-read book adds ~$37K/yr in 2024-26 and ~$11K/yr in
   2016-20, mostly from FundingPips 1-Step Flex (12% static max loss, 3% daily).

## Results Addendum F (`docs/jx_runs/cfddeep4h_20261217.txt`; failed, so no repeat run)
Goat HERO on official rules: chosen OD0945 S45 k2 13:30 risk 0.75% -> 6,401 / 15,848 / 645 $/yr, cash 12,483 -> **FAIL**
(was 31,486 on the PFM row). The 1% floating-loss cap and 15% consistency remove almost all of it. Consequence: every
instant priced from the PFM table alone (WSFunded Instant Pro, FundingPips Zero, Leveraged Instant) is treated as
unpriced until its official rules are read; none appears in the recommendation.

## Rule facts read after the runs (render `cfd59`, FundingPips help, official)
- Own EA: "If the EA is your own, developed by you, full automation is permitted with proof of ownership" (source code etc.).
- VPN/VPS: "Make sure your VPN/VPS is disabled to access your trading account"; IP region must stay consistent -> run the
  bot on a home PC in Malaysia, not a VPS.
- Payout cycles: Weekly 60%, Bi-Weekly 80%, On Demand 100% (on demand needs profitable days + consistency score). The
  model uses bi-weekly 80% with no consistency, which matches.
- 1 Step Flex, 2 Step Flex, 2 Step Pro and Zero get no 4th-reward fee refund (the model never assumed one).
- Not confirmed on an official page: 1 Step Flex's 12% target / 3% daily / 12% max loss (PFM table only).
