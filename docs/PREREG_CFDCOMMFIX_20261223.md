# CFDCOMMFIX: commission in the challenge phase too, and commission sensitivity for the ready-to-buy firms (23 Dec 2026)

**Bug.** `cfdlever.frames_lever` charges commission on the funded frame only. That matches Hola and FunderPro (funded accounts
only, on their own pages). CFDFIRMS5 / CFDRESCUE3 reused it for AIFO, Venus, CMC and Audacity, whose pages do not say the
challenge is free. All "$X/lot" figures for those four are therefore optimistic. $0 figures are unaffected.

**Also.** The $0 index commission of Finotive (both plans) and WSFunded is third-party (PropFirmMatch), not official as Jx was
told. FundingPips is official ($0, challenge and Master, help article 34501697434385).

**Fix (mechanical).** `CFDCOMM_EVAL=1` charges the same $/lot on the challenge frame. Default off: the Hola / FunderPro
figures must reproduce. `CFDBOOK_COMM=<usd>` applies a commission to every account in a CFDBOOK run.

**Runs.** Round trip $2, 5, 8, 10 per $1-per-point lot, both phases, at each firm's adopted settings and risk (nothing re-chosen):
CFDBOOK for Finotive Pro, Finotive 1-Phase, WSFunded (official rules, CTX wsf), FundingPips; Stage B for AIFO (batch 1), Venus
(6), CMC (18), Audacity Ability One (29), FXIFY (22), Blueberry (23). Regression: $0 must equal the published figures.

**Reading.** Bar unchanged: ticks 2024-26 >= $10K/yr and $/yr / cash >= 2. The commission is known only after the contract
spec is read, so the output is a table and a break-even, not a new pass. Each firm's contract size scales it: $c/lot on a
$k-per-point lot equals $c/k here.
