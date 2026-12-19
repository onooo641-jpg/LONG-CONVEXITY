# PREREG CFDLEVER (2026-12-19): more profit levers for the 7 CFD accounts

Jx: "Find some way to improve the cfd prop firms profit by any means". The baseline is CFDFINAL
(`docs/jx_runs/cfdfinal_20261218.txt`): each account at its adopted v1.24 settings, on real fills.

Stage 0 (desk check, done before writing this):
- Nothing below changes the signal. It changes size, payout timing, a second trade, or the entry order type.
- Each firm's rules as modelled in `F3.P` (static floors, daily limits, floating caps) stay as they are.
- Not requesting a payout is always allowed: a payout is a request by the trader. So L2 needs no new rule.
- Funded risk caps:
  - Finotive (both accounts), because of the 2% funded floating-loss strike: funded risk × max(hard-stop multiple, 1.25)
    ≤ 2.0%, the same margin as CFDTICK2. That makes funded risk ≤ 1.6% at both accounts.
  - Funded Squad: funded risk ≤ 1.25%, because of its 1.5% floating cap.

## Levers (all decisions use only what is known at the time)

**L3. Challenge risk.** Risk per trade in the challenge phases ∈ {current, 2.5%, 3.0%}.
- Known at entry: the phase.

**L2. Payout threshold.** Request a payout only when the funded balance above the start is ≥ X.
- X ∈ {the firm's own minimum (current), 1%, 2%, 4%} of account size.
- Applied at the firm's review date ("every N days" firms) or at the trade exit ("on demand" firms).
- Known then: the balance.

**L1. State-based funded risk.** At each funded entry, risk = rf × m, where rf is the adopted funded risk. The inputs are
known before the trade:
- B = balance above the start (it resets to 0 at each payout);
- D = the firm's max drawdown (fraction of size);
- cushion = B + D·size (the distance to the static floor).

| Variant | Rule for m |
|---|---|
| flat | m = 1 (current) |
| press | 1 + B/(D·size), clipped to [1, 2] |
| protect | cushion/(D·size), clipped to [0.5, 1] |
| recover | 1 + max(−B, 0)/(D·size), clipped to [1, 2] |
| cushion6 | risk = cushion/6, clipped to [0.5%, 2%] (not × rf) |
| cushion8 | risk = cushion/8, clipped to [0.5%, 2%] (not × rf) |

Every variant is then subject to:
- the account's leverage cap (the position can never exceed it);
- the funded risk caps above.

The P&L, adverse move and floating loss of the day's trade scale linearly with m.

**L5. A second trade on the same account: ORB after OD.** The opening-range breakout (ORB) is CFDBEST's family: the
first 1-minute close beyond the 09:30..T−1 range, before 12:00, with f 0.15 and k 4.
- T ∈ {10:00, 10:15}.
- Risk: either the same as the OD trade ("full"), or both trades at half risk ("split").
- The ORB trade is skipped if its direction is opposite to that day's OD direction, which is known at 09:35/09:50.
- The day's adverse moves are added together (pessimistic, as CFDBOOST did for the second index).
- The ORB legs have no tick coverage, so they are priced at cost ×2 in the real-fill judgement.

**L4. Limit-order entry (ticks only).** Instead of a market order at the signal, place a limit order at the signal-time
quote, then send a market order if it is unfilled after W seconds.
- Limit price:
  - LB: bid for a buy, ask for a sell;
  - LM: the mid.
- W ∈ {30, 60} s.
- Stop and target are measured from the triggering side of the signal-time quote (as v1.24 A1). A market fallback
  re-anchors on the quote at that moment.
- The tick variants cover entry ∈ {A1 (market), LB30, LB60, LM30, LM60} × stop ∈ {intrabar, C1.25, C1.5}:
  15 replays per trade on Dukascopy US100 ticks with 1 s latency, the same way as CFDTICK2.
- A buy limit fills when the ask reaches the limit; a sell limit fills when the bid reaches it.

## Data and costs
- NQ 1-minute bars 2015-2026.
- US100 ticks 2024-26: the CFDFILLS/CFDTICK2 cache, run on GitHub.
- Bars: cost ×2 for selection. Real fills = NQ legs + tick delta with model cost, as CFDREAL/CFDTICK2. Funded Squad and
  ORB legs: bars at cost ×2.
- Fees as modelled.

## Selection and adoption, per account (kill early, never pass early)

**Bar levers.** Run in this fixed order, each conditioned on the choices before it: L3 → L2 → L1 → L5.
- Each step picks the option with the highest mean of the 3 worst calendar years 2016-23, on NQ bars at cost ×2.
  Ties go to the current option.
- The bundle of chosen options is adopted if, against CFDFINAL, all of these hold:
  1. real-fill 2024-26 $/yr ≥ 1.10x;
  2. 2016-20 $/yr (bars, cost ×2) ≥ 0;
  3. $/yr ÷ cash ≥ 0.8x.
- If the bundle fails, each single step is judged alone by the same bar. The passing step with the highest 2016-23
  worst-3 is adopted.

**L4.**
- Per rule (OD575 plain, OD590 H2) and per stop type, choose the entry with the highest mean R per trade on the
  2024 ticks.
- Adopt it at an account if both hold:
  1. its mean R on the 2025-26 ticks is greater than A1's;
  2. that account's real-fill 2024-26 $/yr, at the adopted bar settings, is ≥ 1.05x without it.

**Outputs**
- `docs/jx_runs/cfdlever_20261219.txt`
- `docs/jx_runs/cfdlever_ticks_20261219.txt`
- `data/public/cfdlever_us100.csv`
- Re-run of any adopted result; identical output required.

## Addendum A (2026-12-19, compliance; added after the first bar run, before any adoption)
The first run chose "recover" (more size after losses) at 5 accounts. Before adopting it I read the firms' own rules.
- **Finotive** Terms §7.26, "Gambling Behaviour" (official, render cfd49/50): the listed indicators include "increasing
  volume after a loss". This can lead to payout rejection and account closure.
- **FunderPro** (official support article 378021): martingale and grid are banned.
- **WSFunded** (third-party listing of its T&C): martingale is banned.
- **FundingPips** Responsible Trading Policy (official, render cfd59): "as a guideline, keep the risk on each trade idea
  within 1%". It does not close the account, but the team may reduce leverage or impose trade limits.

"recover" is therefore **removed at every account**. This only narrows the options; no other rule changes. The bar run is
repeated without it; the first run stays on file as `docs/jx_runs/cfdlever_20261219_with_recover.txt`.

The other L1 variants are allowed: they lower size after losses ("protect", "cushion") or raise it only after gains
("press").

FundingPips risk above 1% (current challenge 1.5%, candidate 2.5%) stays a flagged risk under its guideline, not a ban.

## Result (2026-12-19)

**Bar levers** (`docs/jx_runs/cfdlever_20261219.txt`, without "recover"; re-run IDENTICAL):
- Only Funded Squad passes: challenge risk 2.5%, real cost x2 2024-26 $24,533 (1.12x), 2016-20 $26,251, cash $9,541.
- Everything else fails the bar:
  - higher challenge risk (Finotive Pro 0.98x, Finotive 1.08x, FundingPips 0.98x, FunderPro 1.03x, WSFunded 0.81x);
  - payout threshold (Hola 0.99x, WSFunded 0.91x);
  - press / protect / cushion sizing (never chosen on 2016-23);
  - ORB second trade (chosen only at Funded Squad; 0.25x on real fills).
- With "recover" (first run, `docs/jx_runs/cfdlever_20261219_with_recover.txt`), adoption would have been at
  Finotive Pro 1.11x, Finotive 1.18x, FundingPips 1.16x and FunderPro 1.29x. All are excluded by Addendum A.

**L4 limit entry** (`docs/jx_runs/cfdlever_ticks_20261219.txt`, `docs/jx_runs/cfdlever_l4_20261219.txt`; re-run
IDENTICAL):

| Rule and stop | 2024 pick | 2025-26 mean R (vs market) |
|---|---|---|
| OD575 plain, intrabar | LB60 | +0.111 (vs +0.088) |
| OD575 plain, C1.5 | LB30 | +0.109 (vs +0.098) |
| OD575 hold, intrabar | LB60 | +0.114 (vs +0.093) |
| OD575 plain, C1.25 | market | |
| OD590 | market | |

| Account | Market | Limit | Change | Verdict |
|---|---|---|---|---|
| Finotive Pro | 34,321 | 39,424 | 1.15x | ADOPT |
| WSFunded | 39,735 | 42,050 | 1.06x | ADOPT |
| FunderPro | 31,282 | 32,950 | 1.05x | ADOPT |
| Hola | 30,996 | 25,428 | 0.82x | keep market |
| FundingPips | 26,104 | 26,385 | 1.01x | keep market |

**Final table** (CFDFINAL2, `docs/jx_runs/cfdfinal2_20261219.txt`, re-run IDENTICAL), real-fill 2024-26 $/yr, cash:

| Account | $/yr | Cash |
|---|---|---|
| WSFunded | 42,050 | 7,935 |
| Finotive Pro | 39,424 | 13,710 |
| Finotive | 36,040 | 5,903 |
| FunderPro | 32,950 | 6,468 |
| Hola | 30,996 | 14,569 |
| FundingPips | 26,104 | 2,664 |
| Funded Squad | 24,533 | 9,541 |

EA v1.25 adds `InpLimitSec` and `InpLimitAtMid`.
