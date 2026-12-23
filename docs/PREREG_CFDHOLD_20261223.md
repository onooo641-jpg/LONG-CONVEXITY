# CFDHOLD: 10:30 entry and holding up to 3 days, on the passing CFD firms (23 Dec 2026)

Lead from the CFDOTHER2 control. Stage 1 (kill only, 1-minute bars, same basis for all variants):
- Variants, no tuning: entry 09:35 (**A = current bot**) or 10:30 New York; flat 15:55 the same day or held up to 3 calendar days. Direction = sign(close at entry - 09:30 open),
  known at the entry bar's close. Stop 0.125 x median cash-session range of the prior 20 days, target 8 x stop, as the bot. One position at a time (a held trade blocks new entries).
- Firms and risk (challenge/funded, as the bot's presets or the pricing used on the dashboard): Finotive 1-Phase Pro 2.0/1.25%, Finotive 1-Phase 1.0/1.0%, Venus 1.0/1.0%, FXIFY Pay Later 200K 0.75/0.50% (no weekend holds: flat Friday 15:55),
  CMC Direct 1.0/1.0%. FundingPips is left out: its funded accounts are closed every evening.
- Costs: 2 points round trip per 25,000 (0.75 bp a side), plus 3 bp of notional per day held (swap). Rolls back-adjusted; a gap through the stop fills at the open.
- Overnight daily-loss rule modelled at its strictest: loss inside a UTC day is measured from the higher of balance and open equity at the start of that day.
- Finotive: 3 profitable days (>= 0.5%) needed to pass.
**Survives** only if the same variant beats A in $/yr in both 2016-20 and 2021-23, and in 2024-26, at 4 of the 5 firms or more. Otherwise dropped. A survivor goes to ticks and a fresh overnight-rules
read before any setting changes. 2024-26 was partly seen in the control, so it cannot prove a pass.

## Result (23 Dec): all three variants DROPPED, no setting changes
`docs/jx_runs/cfdhold_20261223.txt`. None beats the bot in all three periods at any of the 5 firms (needed 4). 10:30 same day is better in 2024-26 at 4 of 5 firms (Finotive Pro 47,132 vs 36,441,
Finotive 42,412 vs 32,723, Venus 61,590 vs 51,443, CMC 47,506 vs 34,116; FXIFY 22,001 vs 29,879) but worse in 2021-23 and 2016-20 at all 5; its mean net R in 2016-20 is negative (-0.037).
Holding up to 3 days loses money at Finotive Pro in every period. The CFDOTHER2 lead is closed. Figures are from a simple 1-minute engine: comparison only, not quotable.
