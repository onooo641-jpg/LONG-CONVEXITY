# PREREG CFDDEEP (2026-12-17): CFD prop firms in depth — more firms, and the best config per firm

Why (Jx, 2026-12-17): "Find more cfd and do in depth like the futures prop firms ... find better setups and configs
because we used 900 initially for futures then found that 1300 was better; maybe the same for CFD, just another number."
So far: The Funded Way (TFW) Rapid PRO 100K passes with one config (opening drive at 10:00, 60-pt stop, 4:1 target,
0.9% risk, flat 15:55: 2024-26 $6,812/yr at list $1,133; `docs/jx_runs/tfw_rules_20261216.txt`); OFP Classic/Plus pass
on paper (`docs/PREREG_CFDNEW_20261216.md`, payout-denial record flagged). The strategy loses money on own capital; the
profit is the firm's rule structure (static/locked floor + on-demand payouts). Searched configs so far were few.

## Stage 0 — firm screen (~45 firms, official pages first)
Groups A–D (FTMO, The5ers, FundingPips, E8, FXIFY, Funding Traders, Maven, Instant Funding, Hola Prime, Atlas,
BrightFunded, AquaFunded, Finotive, FunderPro, CTI, Lark, Fintokei, Funded Trading Plus, FTUK, Blueberry, Ment, QT
Funded, Seacrest, PipFarm, Nordic Funder, ThinkCapital, Fundora, Bespoke, Monevis, Smart Prop Trader, For Traders, Wall
Street Funded, DNA Funded, Top Tier Trader, Funded Squad, ATFunded, Pip Funding, Alpha Capital, Goat, FundedNext, plus
up to 5 new 2025-26 instant firms found by search). Raw notes: `docs/jx_runs/cfddeep_stage0_group{A..D}.md`.
OUT if: Malaysia restricted (official list), own EA banned on the funded account, no index CFD, or only a 3rd-party
source for the rule shape (rule shape must be official). Risk flags kept, priced "as if allowed" per CLAUDE.md:
EA pre-approval, "gambling"/max-risk clauses, payout-denial record (PropFirmMatch warnings).

## Stage 1 — price each IN program on its own rules (one config, kill-only)
Simulator: `scripts/cfddeep_20261217.py` `firm_sim` (independent, no recycle()). Phases: evaluation (target, daily,
max loss; fee paid at purchase; activation fee if any) → funded (floor type: static from start / trailing equity peak /
trailing that locks at start or +x%; daily loss; consistency = best day ≤ c × total profit at request; min days; payout
on demand with N qualifying days or every D days; min payout; first-payouts cap; split; what the floor does after a
payout). Breach checked on the trade's MAE (pessimistic: MFE raises a trailing floor before MAE is checked). Firm caps
on risk per trade / floating loss are enforced as account loss. Fee refunds not modelled (favourable).
Trades: NQ 1-minute bars as US100, cost 1.5 pts per round trip (2x check), leverage cap per firm, one trade per day.
Stage-1 config (fixed, not tuned): opening drive at 10:00, S=60, k=4, flat 15:55, risk = min(0.9%, firm cap).
KILL if 2016-23 and 2024-26 are both ≤ 0 at the list fee (loose: a real option survives noise). Survivors go to Stage 2.

## Stage 2 — config search per program (the "900 → 1,300" step)
Grid (all decisions knowable at the time they are made):
- Entry rule: OD(t) opening drive (sign of close at t minus the 09:30 open), t ∈ {09:45, 10:00, 10:30, 11:00};
  PD prior-day direction (sign of prior RTH close − open) at 09:45; ODF (fade of OD at 10:00, symmetric control).
  Direction and entry known at the entry bar's close; prior-day input known at the prior close.
- Stop S ∈ {20, 30, 45, 60, 90, 120} pts; target k·S, k ∈ {1, 2, 3, 4, 6}; flat at 12:00 or 15:55 NY.
- Risk per trade: {0.25, 0.5, 0.75, 0.9}% where the firm caps risk at 1%; else {0.5, 0.75, 1, 1.5, 2, 3}% below the
  daily limit. Size set at entry from risk and S, capped by leverage.
- Payout taken the first moment the rules allow (state known at that close).
Windows: 2016-20, 2021-23 (selection), 2024-26 (read once). Fee judged at list price; live code price reported.
Selection: the cell with the highest mean of the 2016-20 and 2021-23 $/yr, with both ≥ 0 (ODF excluded from the choice;
it is a control). 2024-26 then read once for that cell.
PASS (per account): 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49% (2024-26 $/yr ÷ cash; cash = worst dip of cumulative
cash flow), 2x cost 2024-26 > 0, and the median 2024-26 $/yr of the cell's grid neighbours (±1 step in S, k, risk) > 0.
Also reported (context, not a gate): selection haircut (median 2024-26 of the top-20 cells by 2016-23), the in-sample
best 2024-26 cell (ceiling only), the 2024-26 change vs the current TFW config, and the ODF control.
Executable replay: the simulator walks trades in time order and sees only closed information at each decision.
Re-run identical for any PASS. Ledger rows, CANDIDATES row CFDDEEP, NOTES_JX line.
Not modelled: slippage beyond the cost (2x row), spread widening at news, firm discretion (flagged per firm), fee refunds.

## Addendum A (2026-12-17, before any result was reported): first Stage-2 run VOID
`rows()` took the first bar with minutes ≥ 570 / ≥ entry minute, which is the **18:00 NY evening-session open** (evening
bars have minutes ≥ 1080), so every "opening drive" entered at 18:00 and was held to 15:55 next day; and "ODF1000"
matched the "OD" branch first, so the control was identical to OD. Fixed mechanically (RTH bars only: 570 ≤ m < 1080;
ODF tested before OD). Void output kept: `docs/jx_runs/cfddeep_20261217_void.txt`. Grid, selection and gates unchanged.
The same bug is in `scripts/tfw_rules_20261216.py` (TFWPRICE Addendum B): see the erratum there.

## Result (Stage 2, TFW and OFP) — `docs/jx_runs/cfddeep_20261217.txt` (re-run identical)
Per account, judged fee, chosen on 2016-23, 2024-26 read once:
| Program | Chosen cell | 16-20 | 21-23 | 24-26 | cash | ROI | 2x cost 24-26 | neighbours | verdict |
|---|---|---|---|---|---|---|---|---|---|
| TFW Rapid PRO 100K, list $1,133 | OD 09:45, S 30, k 3, flat 15:55, 0.9% | 9,847 | 23,064 | 20,338 | 5,665 | 359% | 14,925 | 13,373 | PASS |
| (same, code $679) | | 13,691 | 29,031 | 26,668 | 3,395 | 786% | 22,205 | | |
| TFW Rapid PRO 50K, list $733 | same | 5,060 | 15,919 | 14,248 | 3,665 | 389% | 11,218 | 8,863 | PASS |
| OFP Classic 100K, $335 | OD 09:45, S 20, k 6, 2% | 28,357 | 89,618 | 50,595 | 3,015 | 1678% | 36,714 | 37,569 | PASS |
| OFP Plus 100K, $670 | OD 10:00, S 20, k 6, 2% | 84,476 | 130,398 | 101,189 | 8,710 | 1162% | 80,605 | 81,202 | PASS |
The real 09:45-10:00 opening drive has a small edge on own capital (TFW cell +$4.6K/yr on 100K at 0.9%; the ODF fade
control loses: TFW −$1.3K / +$14.3K / −$2.9K), unlike the CFDNEW strategies. ODF > 0 at OFP Plus (+$80K in 2024-26)
shows how much of OFP's number is structure alone.

## Robustness on the executable book (context) — `docs/jx_runs/cfddeep_robust_20261217.txt` (re-run identical)
- **TFW at 0.9% is fragile:** +2 pts slippage on stop exits pushes every stopped trade past TFW's 1% floating-loss cap →
  account lost each time (−$203K/yr). At **0.75%** (S 30, k 3): 24-26 $19,605 (no slip), $13,855 (+2 pts), $6,907 (+5
  pts) at list; 50K $11,685 / $8,704 / $4,177. **Live setting if Jx goes ahead: 0.75%, not 0.9%.**
- TFW 100K by year (0.9%): 2016 −2.8K, 2017 +2.3K, 2018 +18.0K, 2019 +10.8K, 2020 +13.7K, 2021 +18.1K, 2022 +37.4K,
  2023 +8.0K, 2024 +33.2K, 2025 +22.9K, 2026 (to Oct) +3.5K. ~14 accounts bought and ~9 rewards a year in 2024-26.
- OFP Classic is lumpy (1 payout a year, 6 accounts bought; years from −3.4K to +107K). OFP Plus buys ~35 accounts a
  year for ~10 payouts: the "gambling" pattern OFP is reported to deny payouts for (PropFirmMatch). Both stay flagged.

## Addendum B (2026-12-17, before Stage 1/2 on the new firms): Stage 0 outcome and the programs priced
Stage 0 notes: `docs/jx_runs/cfddeep_stage0_group{A,B,C,D}.md` (4 researchers; firm sites were not reachable from the
sandbox, so "official" mostly means an official-page search extract or an earlier repo render; fees often 3P).
OUT: Funding Traders, Maven, For Traders, Top Tier/TX3, Alpha Capital (EAs banned); FundedNext (Malaysia restricted,
manual ≥ $50K); Fintokei (no new Malaysian purchases); AquaFunded challenges (Malaysia); ThinkCapital non-instant
(Malaysia); WSFunded/DNA/Monevis/FXIFY instant (EAs banned); Seacrest, Smart Prop Trader, Bespoke, ATFunded (closed);
Pip Funding (not found). Unresolved: Hola Prime (pages 429). Not priced (no fee known): BrightFunded 2-Step Bright, The
Trading Pit, Instant Funding, QT Funded, Nordic Funder/TradeXProp, Fundora, DNA, Finotive, FTUK, Blueberry (needs email).
Priced: 24 programs coded in `scripts/cfddeep_firms_20261217.py` (`FIRMS`, with the source note per program), using the
generic simulator `scripts/cfddeep_firm_20261217.py` (self-test: reproduces `tfw_price.sim` and `cfdnew_indep.indep`
exactly). Approximations fixed in advance: EUR fees x 1.10; trailing "balance/EOD" floors move on closed balance only,
"equity" floors pessimistically on MFE; "no lock found" = never locks; payout caps remove the excess (conservative);
daily-profit caps, minimum hold, news windows, time limits and fee refunds beyond those coded are not modelled.
Stage 1 config, KILL rule, Stage 2 grid, selection and PASS bar as above. A PASS on a 3P fee or rule needs an official
render before money.

## Addendum C (2026-12-17, after the Stage 2 firm run, before this variant was run): discretion-safe variant
The Stage 2 firm passes (`docs/jx_runs/cfddeep_firms_20261217.txt`) mostly use 2-3% risk with 6:1 targets and buy 15-35
accounts a year: the all-or-nothing pattern several firms deny payouts for (E8 "all-or-nothing" clause, CTI "one-sided
bets", OFP "gambling"). Added as a separate, stricter variant (it can only remove passes; the Stage 2 verdicts stand
as recorded): same grid, selection and PASS bar, but risk ≤ 1% per trade (grid {0.5, 0.75, 1}% where no cap applies),
plus for the chosen cell the 2024-26 $/yr with +2 pts slippage on every stop exit (context). Output:
`docs/jx_runs/cfddeep_firms_safe_20261217.txt`. Recommendation to Jx uses this variant.

## Result: firms (Stage 1/2 and Addendum C) — `docs/jx_runs/cfddeep_firms_20261217.txt`, `..._safe_20261217.txt` (re-runs identical)
Stage 1: 23 of 24 programs survive the kill check (FT+ 1-Step Express KILL). Stage 2 (risk up to 3%): 18 PASS, but
mostly with 2-3% risk, 6:1 targets and 15-35 accounts bought a year (lottery pattern). **Addendum C (risk ≤ 1%, the
variant used for advice), per account, list fee, 2024-26 $/yr (cash; +2 pts stop slippage):**
| Program | 24-26 $/yr | cash | +2 pts slip | 16-20 / 21-23 | main flag |
|---|---|---|---|---|---|
| ThinkCapital Bolt 100K ($899) | 29,078 | 11,687 | 23,167 | 4,164 / 29,461 | own EA on Bolt's platform unconfirmed |
| Monevis 1-Step 100K (~$385 3P) | 25,706 | 3,850 | 26,282 | 6,614 / 29,564 | 11 PFM warnings, rebranding (Zentro) |
| E8 Pro 100K ($568) | 22,184 | 2,840 | 12,849 | 17,285 / 29,397 | "all-or-nothing" clause; one strategy per user |
| FTMO 1-Step 100K (EUR 499) | 21,695 | 7,137 | 20,137 | 1,727 / 25,895 | EOD trailing lock at start assumed; 2-min news window |
| Ment 1-Step Static 100K (~$975 3P) | 20,763 | 2,925 | 18,052 | 775 / 12,881 | young firm; fee/target conflicting |
| TFW Rapid PRO 100K ($1,133) | 20,338 (0.9%) / 19,605 (0.75%) | 5,665 | −203K at 0.9% / 13,855 at 0.75% | 9,847 / 23,064 | 1% floating cap: run 0.75% |
| Goat 1-Step 100K (~$678) | 17,615 | 6,780 | 18,282 | 4,451 / 23,826 | VPS/VPN banned; denial reputation |
| WSFunded Rapid 100K (~$559 3P) | 17,521 | 7,898 | 16,937 | 3,846 / 29,347 | payout timing 3P/conflicting |
| The5ers High Stakes 100K ($545 3P) | 14,318 | 2,180 | 13,084 | 2,045 / 13,184 | written EA pre-approval |
| Funded Squad 1-Step Lite ($729 3P) | 11,061 | 5,832 | 3,974 | 9,818 / 26,598 | target assumed 10% |
| FunderPro Classic ($539 3P) | 8,583 | 3,773 | 2,394 | 7,009 / 18,131 | 2026 denial wave (3P) |
| CTI 1-Step ($449) | 4,545 | 5,837 | 4,998 | 60 / 5,073 | "one-sided bets" clause |
| BrightFunded 1-Step Daily (EUR 497) | 4,381 | 6,459 | 1,451 | 2,264 / 9,539 | — |
Fail at ≤ 1%: FTMO 2-Step, FundingPips 2-Step, E8 One, CTI 2-Step, FXIFY, Goat 2-Step, Lark, PipFarm, Atlas Instant,
AquaFunded. OFP (CFDDEEP Stage 2) is not in the ≤ 1% table; it stays flagged for payout denials.
All passes share one signal (NQ/US100 opening drive), so losing streaks hit every account together; cash needs add up.
Before money on any program: official render of its fee and rules (most fees here are 3P or search extracts), and the
bot/strategy clauses read in full.
