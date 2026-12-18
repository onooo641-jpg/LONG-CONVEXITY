# PREREG CFDFWD (2026-12-18): forward paper log of the CFD opening-drive strategy

**Why:** Z has a daily forward log (forward_822) since early December; the CFD strategy had none. This closes that gap
before any demo or purchase. Paper only; nothing is sent to a broker.

**What runs:** `scripts/forward_cfd.py` via `.github/workflows/forward_cfd.yml`, weekdays 22:47 UTC. Data: Yahoo NQ=F
1-minute (last 7 days) and 5-minute (last 60 days, for the 20-day median range of sessions not covered by 1-minute bars).
Rules: OD575 plain (Finotive 1-Phase / Pro, Hola, FundingPips, FunderPro), OD575 H2 (WSFunded), OD590 H2 (Funded Squad);
stop 0.125 x median 09:30-15:55 range of the 20 previous sessions, target 8 x stop, flat at the 15:55 close.

**Decision times:** direction and entry at the close of the 09:35 / 09:50 bar; stop size from the 20 previous sessions
(known before the open); exit from later bars only. Same functions as the backtest (`cfdbest.family_setups`,
`cfdimprove.leg`).

**Check done before the first run:** on NQ 2026-10-20..28 the forward code reproduces the backtest trades 21/21 to the
point. Sessions whose median comes partly from 5-minute bars carry a median range +1.2% on average (max 4.3%) vs
1-minute; this fades out after 20 logged sessions.

**Reading (report only, fixed now):** after 60 logged sessions (~March 2027), compare per rule: share of stops (backtest
2024-26: 78%), mean R per trade (backtest 2024-26 OD575 plain +0.20 R before costs), and a t-test of forward mean R vs the
backtest mean. Forward mean R more than 2 standard errors below the backtest -> flag in NOTES_JX before buying more
accounts. No PASS is declared from this log; it only flags. The demo run (real fills) remains required.
