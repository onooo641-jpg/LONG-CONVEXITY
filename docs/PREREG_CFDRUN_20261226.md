# CFDRUN (26 Dec 2026): let the winner run to the pass level, FundingPips $10K

Jx: "Find a way to speed up payout time" (one $10K account, no more cash, no less profit).
- **Where the days go (cfdrelay engine, slow official times):** no failure = day 35 (challenge, up to 4 working days to open, 14 days, up to 5 working days to pay). Typical 50-56 because accounts fail first. Desk check: payout arrival (3 + 2 working days) is already what the firm's page says for every method; the opening wait too. Weekly 60%, Labs, Lite, 2-Step Pro, early close, bigger challenge trades and a second trade are tested or shut out by their limits.
- **Idea.** At 1.7% risk a full 8x win gives about 13.55%. After one lost trade the account needs about 13.8%, so the best possible win stops just short and another winner is needed. New, not tested before: CFDCLEAN2 and CFDPHASE changed the target of every trade; here the target moves only in the challenge and only on a day when 8 stops cannot pass.
- **Rule.** Challenge, 8 stops not enough: when price reaches 8 stops the trade stays open, the stop moves to (8 - y) stops, and it closes at the pass level, at that stop, or at 15:55. Only if the pass level is at most c stops away; otherwise the normal 8. c = 10, 12, any; y = 1, 2, 3. Challenge risk 1.7% (now), 1.75%, 1.8%, each with and without the run (at 1.75% one win passes after one loss). 29 arms.
- **Known in time:** balance, stop size and pass level before the entry; the stop move at the tick that touches 8 stops.
- **Costs:** as the plan (57% edge, 1 point worse, 0.0075%, cost in the loss limits). The raised stop fills 9% of a stop worse, or at the gap. In a bar that touches both, the stop counts first. The winners' haircut scales the extra distance too.
- **Stage 0, 2015-26 trades (kill only):** trades that reached 8 stops: share that adds 0.5 / 1 / 2 / 4 stops before giving back y. No kill unless fewer than 50% add 0.5 with y = 2.
- **Stage 1 (2016-23 only, slow, seeds 1411-1412):** candidate = `worse()` empty, profit not lower, mean first-payout day (capped at 365) at least 2 days lower. The best by days, ties by profit, goes on; at most one.
- **Stage 2 (seeds 1421-1424, both markets, slow and quick):** `worse()` empty, profit not lower, mean day at least 2 lower in all four; profit not lower by more than 1% at the full and the bad edge. Repeat identically, then bot code and MT5 replay before use.
- One look at FundingPips. Other $10K firms only if it passes here.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdrun_20261226 s0 | s1 | s2`

**Stage 0:** 173 / 59 trades reached 8 stops; with y = 2, 76% / 73% add half a stop (fair odds 80%): goes on. With the rule off the program equals the plan to the cent on 80 histories.
**Stage 1: FAIL, PICK none.** Closest: 1.7%, run to any level, y = 3: profit +0.3%, 2.0 days sooner, but losing first years 2.2% against 1.5% (400 histories). Risk 1.75% / 1.8%: 1 to 7 days sooner, but bad-case and mean cash higher and profit 0.2% to 2.6% lower. Closed; no second look.
**Description only (`fp_calendar_20261226`):** first evening Monday to Friday: typical day 53-55 / 48-50 at the slowest official times, 44-47 / 41-46 at quick times; no pattern. One working day each for processing and arrival changes little against quick (43 / 45).
