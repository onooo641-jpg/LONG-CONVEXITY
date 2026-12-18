# PREREG CFDTICK2 2026-12-18: fixes suggested by the real-tick data

Written before any run. Jx asked to improve the CFD firms based on the real-tick findings.

## What the tick data showed (CFDFILLS)
- About 60% of the per-trade loss on ticks: trades the bar model held to the close that were stopped on ticks. Each
  costs about 5R.
- About 23%: stop fills beyond the stop.
- Cause found in the EA (`mt5/OpeningDriveScaled.mq5` lines 556-559): SL and TP are set from the FILL price (the ask
  for a buy, the bid for a sell), but the SL is triggered by the other side (the bid for a buy). On live quotes the stop
  is therefore S minus one spread from the triggering price, about 4% of S tighter than the backtest, which uses one
  price (bid bars).

## Variants, replayed on the same Dukascopy US100 ticks as CFDFILLS
- All variants: EA-style fills, 1 s latency, 2024-01..2026-10, trades OD575 plain, OD575 H2 and OD590 H2.
- **A0 (current):** SL = fill - d*S, TP = fill + d*k*S.
- **A1 (anchor on the trigger side, mechanical fix):**
  - SL = Q - d*S and TP = Q + d*k*S, where Q is the quote that triggers the exits: the bid for a buy, the ask for a sell.
  - The fill is still at the ask / bid, so the spread is paid once at entry, as in the backtest's cost model.
- **C1.25 / C1.5 / C2 (close-based stop, strategy-exit change):**
  - Anchoring as in A1.
  - Soft stop at S, acted on only when a 1-minute bar of the triggering quote closes beyond it: exit at market at the
    first tick 1 s after that minute ends.
  - Server-side hard stop at H×S. Target as in A1.

## Pricing
Same engine as CFDREAL: current settings, real-fill basis. On each NQ leg of the current rule, add
(tick pts of the variant - US100 bar-model pts) / S × S_NQ. For A0 this reproduces CFDREAL exactly.

## Decisions and the time their inputs are known
- **Anchoring:** known at entry, from the quote at send.
- **Soft stop:** decided at each 1-minute close.
- **Hard stop / target:** resting orders placed at entry.
- **Settings:** chosen before each account starts.

## Decision rules
1. **A1 is a mechanical fix:** it makes the live stop distance equal the backtest's. Adopt it per account if its
   2024-26 real-fill $/yr ≥ A0's. No 2016-23 selection, because on one-price bars A1 equals the model.
2. **C variants are an exit change:**
   - Per account, choose among {intrabar stop, C1.25, C1.5, C2} by the highest mean of the 3 worst calendar years
     2016-23 on NQ bars at cost x2. A close-based stop is scored at the 1-minute close, the hard stop intrabar.
   - Only H that fit the firm's floating-loss rules at its funded risk are allowed:
     - Funded Squad: 1.5% floating loss at 1% risk, so H ≤ 1.4, i.e. C1.25 only.
     - Finotive Pro: 2% strike at 1.25% risk, so H ≤ 1.6.
     - The others: all.
   - Adopt the chosen C variant only if, on ticks 2024-26, it is:
     - ≥ 1.10x the step-1 baseline in real-fill $/yr;
     - 2016-20 not negative (bars, cost x2);
     - $/yr ÷ cash ≥ 0.8x the baseline's.

## Outputs
- `data/public/cfdtick2_us100.csv`
- `docs/jx_runs/cfdtick2_ticks_20261218.txt`
- `docs/jx_runs/cfdtick2_20261218.txt`, from `uv run python -u -m scripts.cfdtick2_20261218 --price`

Tick hours are reused from the CFDFILLS Actions cache.

## Result (2026-12-18, run after the push above)

Tick summary (`docs/jx_runs/cfdtick2_ticks_20261218.txt`, R per trade on US100 ticks 2024-26): OD575 plain A0 +0.205,
A1 +0.206, C1.25 +0.205, C1.5 +0.213, C2 +0.222; OD590 H2 A0 +0.091, A1 +0.101, C1.25 +0.081, C1.5 +0.089, C2 +0.080.
A1 saves 5-7 stop-then-close trades but pays the full spread on every trade, so per trade it is about flat; the firm-level
gain rests on a handful of trades.

Pricing (`docs/jx_runs/cfdtick2_20261218.txt`, re-run IDENTICAL), real-fill $/yr 2024-26, A0 → A1, then step 2:

| Account | A0 | A1 | Step 2 |
|---|---|---|---|
| Finotive 1-Phase Pro | 31,204 | 34,321 | intrabar kept |
| Finotive 1-Phase | 26,021 | 30,061 | **C1.25 adopted: 36,040 (1.20x), cash 5,903, 2016-20 bars x2 14,085** |
| Hola 1-Step Fly | 26,771 | 30,996 (cash 14,569) | intrabar kept |
| FundingPips 1-Step Flex | 22,028 | 26,104 | intrabar kept |
| FunderPro Classic | 25,556 | 26,274 | **C1.5 adopted: 31,282 (1.19x), cash 6,468, 2016-20 bars x2 11,722** |
| WSFunded Ultra | 33,984 | 39,735 (cash 8,464) | C2 chosen, 1.00x: not adopted |
| Funded Squad 1-Step Lite | 21,829 | 21,829 (no tick coverage) | intrabar kept |

Verdict: A1 adopted on all accounts (mechanical). Close-based stop adopted at Finotive 1-Phase (H 1.25) and FunderPro
(H 1.5). Implemented in `mt5/OpeningDriveScaled.mq5` v1.24 (`InpAnchorTrigger`, `InpSoftStopH`).
