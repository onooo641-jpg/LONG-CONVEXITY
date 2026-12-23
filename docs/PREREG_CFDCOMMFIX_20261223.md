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

## Result (`docs/jx_runs/cfdcommfix_*_20261223.txt`; $1 level added for Audacity's $10/lot on a $10/pt contract)
$0 with the new switch on reproduces every published figure exactly. $/yr 2024-26 ticks (cash) [2016-20 $/yr]:

| Firm | $2 | $5 | $8 | $10 |
|---|---|---|---|---|
| Venus | 40,402 (1,350) [18,625] | 26,183 (2,250) [988] | 17,497 (2,700) [−3,188] | 13,341 (3,000) [−7,814] |
| Finotive Pro | 25,173 (14,624) [−1,105] | 16,246 (13,710) [−15,450] | 5,645 (17,776) | −6,766 (39,302) |
| Finotive 1-Phase | 20,935 (7,150) [3,218] | 12,661 (5,200) [−9,765] | 10,304 (8,450) | 6,273 (12,350) |
| WSFunded | 21,849 (10,051) [−422] | 12,104 (12,529) [−12,891] | 2,272 (24,334) | 1,313 (26,450) |
| FundingPips | 21,452 (3,330) [8,273] | 15,887 (3,996) [−5,289] | 7,484 (5,328) | 3,932 (7,326) |
| CMC Direct | 20,943 (5,490) [9,194] | 9,021 (7,686) [−7,442] | 8,430 (8,178) | 7,052 (7,686) |
| AIFO | 17,292 (4,490) [1,681] | 9,565 (4,866) [−4,378] | 4,724 (8,531) | 4,611 (6,225) |
| Audacity One | 12,491 (4,392) [−2,969] | 7,835 (8,235) | 60 (10,980) | −1,606 (13,176) |
| FXIFY PNPL lev4 buf2 | 9,260 (2,875) | 6,203 (2,311) | 5,086 (2,341) | 479 (4,048) |
| Blueberry | 9,303 (4,840) | 4,038 (6,050) | −366 (12,705) | −831 (12,100) |

Audacity at $1: 13,923 (4,392) [2,539]. Superseded: Venus $8 26,384 -> 17,497; AIFO $8 8,432 -> 4,724; CMC $8 14,268 -> 8,430;
Audacity $10 −164 -> −1,606, $6 7,718 (funded-only) not re-run.
**Consequence:** FundingPips is the only CFD firm with an official $0 index commission. Finotive (both) and WSFunded move from
"ready" to "read the US100 spec first": gate status commission -> risk. Finotive Pro misses the 2x cash bar at $2/lot.

## Official commission pages (renders r3comm, r3ind_r3wsq_r3cmcg, 23 Dec)
- **Finotive** (finotivefunding.com/trading-symbols, Indices tab): US100.spot 0% on Challenge, Instant and Pro; spread shown 0.56 and
  1.27 points. Status back to ok: both Finotive figures stand.
- **Audacity** (audacity.capital/symbols/): TECH100 $5 per lot per side = $10 round trip; spread shown 2.4 points. Contract size unread.
- **Blueberry** (help article 9715159): $7/lot on FX and gold only. Its EA article bans EAs built for you by anyone else and needs prior consent.
- **FXIFY** checkout: "All-In (Commission Free)" feed or raw spreads + commission; Malaysia is in its country list. Spread unread.
- **WSFunded** FAQ answer did not open; its homepage publishes a public MT5 demo login. **CMC** needs an email code. **AIFO**: trial only.
