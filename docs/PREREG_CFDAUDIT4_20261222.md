# PREREG CFDAUDIT4 (2026-12-22): second outside audit of the CFD book

Trigger: Jx pasted an outside audit (22 Dec). This file is written and pushed before any re-run below.

## Claims and what was checked in the code / official pages before this file (desk check, no figures produced)
| # | Audit claim | Desk check | Status |
|---|---|---|---|
| 1 | Book cash uses the 60 s limit entry at WSFunded and Finotive Pro, but the presets are market entry | `scripts/cfdquote_20261221.py` AFTER maps both to `LB60`; `2_BOT_SETUP.md` says `InpLimitSec` 0 | **confirmed (stale)** |
| 2 | Book signals come from NQ bars, the EA trades US100's own bars | `_tick_on` adds (US100 tick R - US100 bar R) to the NQ bar trade, only when directions agree. OD575 2024-26: 726 shared days, 6 opposite directions, 1 NQ-only day, 4 US100-only days; sum R book 159.7 vs pure US100 tick 157.3 | **confirmed, small in total; year split differs** |
| 3 | FunderPro Classic: 4 minimum trading days per phase, rewards bi-weekly (first at 14 days) | funderpro.com Classic card (render cfd68/74): "Minimum Trading Days 4 4 -", "Reward Frequency Bi-Weekly"; add-ons page (cfd72): no-min-days and 7-day first reward are paid add-ons. Model: no min days, on-demand | **confirmed** |
| 4 | FunderPro $7/lot index commission not modelled | Model `COMM` has Hola only. Official article "Where to View Live Spreads & Commissions per Lot" not yet read | **open: render** |
| 5 | Finotive Pro: 3 profitable days (>=0.5%), funded 2% floating strike -> that cycle paid at 10%, 5 strikes close; 100% split after 30 days, 1% salary | Terms 7.8.3, 7.21, 7.22, 10.3-10.6 (render cfd54) confirm all; also Pro downgrade (weekly trade count/volume within +/-25%, 5% per 90 days) removes the 100%/salary perks. Finotive 1-Phase standard: 3 profitable days, same 2% funded strike | **confirmed** |
| 6 | WSFunded Ultra: 4 min days per phase, first payout after 30 days then every 15 | Only third-party PFM seen ("first payout 15 days, then 10"). Official not read | **open: render** |
| 7 | Hola 1-Step Fly: challenge consistency 50%, funded leverage 1:10, 5 lots max per order | Hola pages 429 in every earlier render; commission ($8/lot) already in the model | **open: render** |
| 8 | EA does not split orders above the broker/firm per-order maximum | `mt5/OpeningDriveScaled.mq5` clamps to `SYMBOL_VOLUME_MAX` and sends one order | **confirmed (code)**; matters only where the per-order cap binds |
| 9 | 28 May 2026 trade lost 2.9x its stop | Already in the book (tick replay, -2.90 R) | no change needed |
| 10 | FundingPips Flex rules | Official help article (cfd60): no min days, bi-weekly or on demand: matches the model | no change |

## Data, costs, windows
Unchanged from CFDBOOK (`docs/jx_runs/cfdbook_20261221.txt`): 2024-01..2026-10 US100 tick replay with the bot's quote rule,
cost x1, same 2016-23 / 2021-23 context windows; same firm engine (`scripts/cfddeep_firm_20261217.py`) with new opt-in
rule keys that default to off (existing outputs must reproduce byte-identical with the keys off: regression check).

## Exact changes (each decision's input is known at the time it is used)
A. Book entry map: WSFunded and Finotive Pro -> `A1` (market entry), as the presets. Mechanical.
B. US100-only book (`CFDUS100=1`): on 2024-26 days in the tick table each trade's R is the US100 tick R in the US100
   direction (known 09:35 from US100 bars, as the EA); worst/best open P&L from the tick path; NQ-only days carry no
   trade; US100-only days (4) are reported, not added (limitation stated). 2016-23 context stays NQ bars (no US100 ticks).
C. Rules, official pages only (a third-party page never changes a figure):
   - FunderPro Classic: eval `min_days` 4 per phase; funded `('every', 14)` from funding. Commission per lot if the
     official article states it: charged per funded trade as lots x $ per lot, with lots from the broker contract size
     stated there; if the contract size or the round-turn/per-side convention is not stated, the **worse** reading.
   - Finotive Pro and Finotive 1-Phase: eval 3 profitable days (closed day P&L >= 0.5% of size); funded strike: a trade
     whose worst open loss (tick path, incl. cost) reaches 2% of size gives a strike, that cycle's payout is paid at 10%
     instead of the split, 5 strikes close the account (same as a breach). Pro split kept at 80% (100% and salary need
     Pro status kept: context line only, not in the headline).
   - WSFunded Ultra, Hola 1-Step Fly: whatever the official pages state on min days, payout timing, consistency, funded
     leverage, per-order lot cap. Unclear or unreadable after this render -> the firm is shown on the dashboard as
     "rules not fully read" with the old figure struck as unverified (CLAUDE.md: price as if allowed, flag).
   - Hola per-order cap: if 5 lots per order is confirmed and the needed size exceeds it, the current EA cannot run
     Hola as modelled; Hola is marked "not runnable until the EA splits orders" (no figure).
D. Each firm then re-priced with its current (unchanged) strategy settings; then the six-account book re-run (cash together).

## Decision rule
The dashboard takes the corrected figures (A+B+C), whatever their direction. Any account whose 2024-26 $/yr falls by
more than 25% or below $10K is reported as a material model error. Re-run the corrected book once; identical required.
No strategy parameter is re-chosen in this test (a re-choice would need its own pre-registration).

## Result (2026-12-22; render cfd88 read after this file was pushed)
Official pages read (render `data/public/prop7_render_cfd88fp_cfd88wsf_cfd88hola.json.gz`): FunderPro help centre: indices
$7/lot on funded accounts only (per side vs round trip and contract size not stated -> $7 per side on a $1/pt lot);
Classic: no consistency rule, rewards every 14 days, $100 minimum, indices 1:30, funded 20% margin cap. WSFunded: Ultra
indices 1:20 (as modelled); FAQ collection pages did not load (474 chars), so its min days / payout timing stay
third-party (PropFirmMatch: 4 trading days eval and funded, first payout 15 days then 10). Hola: every page 429.
Finotive index commission: not in its terms; PropFirmMatch lists $0 on indices (as modelled).

2024-26 $/yr (cash alone 2021-26), `docs/jx_runs/cfdaudit4_*_20261222.txt`:
| Account | Before (21 Dec) | A entry map | A+B US100 | A+B+C official rules | context (third-party / audit claims) |
|---|---|---|---|---|---|
| WSFunded Ultra | 38,572 | 38,572 | 39,409 | **39,409** (7,406) | 24,509 (PFM payout rules) |
| Finotive 1-Phase Pro | 32,589 | 32,589 | 35,877 | **39,563** (10,054) | |
| Finotive 1-Phase | 26,561 | 26,561 | 25,124 | **23,599** (5,850) | |
| FunderPro Classic | 29,828 | 30,148 | 25,316 | **2,616** (12,397) | 6,727 at $7 round trip |
| Hola 1-Step Fly | 30,762 | 30,762 | 28,198 | **28,198** (12,427) unverified | 4,117 (1:10 funded + 50% best day) |
| FundingPips Flex | 26,836 | 26,836 | 26,243 | **26,243** (2,664) | |
| Six together | 185,148 / cash 37,833 | 185,468 / 38,747 | 180,167 / 39,694 | 159,629 / 29,787 | 120,648 |
Four accounts (WSFunded, Finotive Pro, Finotive 1-Phase, FundingPips; `cfdaudit4_book4_20261222.txt`, re-run identical):
**$128,815/yr**, cash together median 16,407, worst start 23,565; with PFM WSFunded rules $113,915.
Material model errors under the decision rule: FunderPro (out, <$10K). Hola and WSFunded flagged (rules not readable).
Finotive Pro rose because 3 profitable days delays some passes past bad stretches (path effect, not an edge); only one
2024-26 trade (28 May 2026, -2.9 R) reaches the 2% strike. Regression: default book output byte-identical to
`docs/jx_runs/cfdbook_20261221.txt`; headline A+B+C re-run identical. Note: the raw output label says "six accounts" for
the four-account subset. EA v1.28 (order splitting) compiled/regressed by the tick harness run on push; the split path
itself needs a multi-position broker (live demo): the harness broker holds one position.
EA v1.28 regression (tick harness run 50974633109): compiles 0 errors / 0 warnings; the comparison section of
`docs/jx_runs/tickharness_20261219.txt` is identical to v1.27's (run 50808795510) except the run id, and the bot-quote
comparison (`tickharness_eaquote_20261221.txt`) still reads PASS (original criteria). With no split, v1.28 trades exactly as v1.27.

## Addendum (2026-12-22, after the result): rules gate for the CFD firms
The CFD firms had never been entered in `backtest/rules_register.py` (the 22-category gate required before any prop
test since 2026-12-02). Entered now for Finotive 1-Phase Pro, Finotive 1-Phase, FundingPips 1-Step Flex and WSFunded
Ultra (`uv run python -m scripts.rule_gate`: 0 unknown for all four). New facts from pages already rendered:
- **WSFunded Ultra (official, wsfunded.com/en/faq, render cfd56a raw, 17 Dec):** 4 minimum trading days, first payout
  after 15 days then every 10, 80%, max risk per idea 50% of daily DD, SL within 2 min, inactivity 30 days. These are
  the CTX "wsf" settings, so the official WSFunded figure is the context run: **$24,509/yr** (cash 11,109). Four-account
  book with it: **$113,915/yr**, cash together median 15,087 / worst 22,166 (`cfdaudit4_book4_ctx_20261222.txt`,
  re-run identical). Adopted as the headline.
- FundingPips Master news rule: profit from trades opened/closed within 5 min of high-impact USD news, or during a
  high-impact speech (+/-5 min), may be deducted. Model zeroes winning 09:55-10:05 exits daily; FOMC 14:00/14:30 press
  conference (~8 days/yr) not modelled (risk, small).
- Finotive Pro s10.6: weekly volume within +/-25% from day 31 is broken by design (funded 1.25% vs challenge 2.0%) ->
  downgrade to standard; the model never counted the Pro perks (80% split, no salary), so no change.
- Finotive notional limit 12.5x (model caps at 10x); HFT/revenge rules not triggered (checked).
