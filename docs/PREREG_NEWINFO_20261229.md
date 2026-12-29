# NEWINFO (29 Dec 2026): does information the trade never used tell good mornings from bad ones?

Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too."
TWOTRIES showed that any size rule can add only +1.5% to +8% at plan C, so more can only come from a better trade. All eleven accounts take the same trade: one better filter helps all of them.
**Never used so far** (grep of all CFD registrations: no VIX, implied volatility, option expiry, overnight high/low): everything tested before came from the index's own price, range and volume.

**Trade:** unchanged (signal 09:35 close, entry 09:36 open, stop 0.125 x 20-day median range, target 8 stops, flat 15:55, cost 0.0075%), NQ 1-minute bars 2010-2026, result in stops. Clean = opening move at least half of its range.
**Reason to expect something:** index moves run further in one direction when option dealers are short gamma (Baltussen, Da, Lammers, Martens 2021); that goes with high and inverted implied volatility.

| | Fact (good side written first) | Known |
|---|---|---|
| O1 | VIX / VIX3M above its own median of the last 250 days | previous close |
| O2 | implied daily move (VXN / root 252 x last close) / 20-day median range, above its 250-day median | previous close |
| O3 | VIX9D / VIX above its 250-day median | previous close |
| O4 | VIX above its 250-day median | previous close |
| O5 | yesterday's VIX change points the trade's way (VIX up = sell, VIX down = buy) | previous close |
| L1 | the 09:35 close is beyond the high (buy) / low (sell) since 18:00 last evening | 09:36 |
| L2 | the 09:35 close is beyond yesterday's cash-session high (buy) / low (sell) | 09:36 |
| L3 | yesterday's cash-session range was the smallest of the last 7 days | previous close |
| C1 | not in the week of the monthly option expiry (Monday to third Friday) | calendar |
| C2 | not a Fed decision day | calendar |
| C3 | the morning of the US jobs report (first Friday; if a holiday, not used) | calendar |

**Uses, 22 tests:** (a) clean mornings: good side minus bad side; (b) messy mornings on the good side: own average (a new source of trades).
**Two more, O2 as the stop:** stop x (O2 / its 250-day median) to the power 0.5 and 1, target 8 of the new stops; result per trade minus the present trade on the same days.

**Stage 1, 2016-23 (kill only):** (a), stop: t at least 2.0, above 0 in 2016-19 and in 2020-23. (b): average at least +0.20, t at least 2.0, both halves above 0.
**Stage 2, 2010-15 and 2024-26 (never looked at with these facts):** above 0 in each, pooled t at least 1.65. (b) also pooled average at least +0.20. With 24 tests about 0.03 false passes are expected through both stages.
**Stage 3 (survivors, at most two):** all eleven $10K accounts on the corrected engine (COSTLIM=1), fresh histories, both markets, slow and quick, edges 57% / full / bad: `cfdfair.worse()` empty and profit +3% in every 57% cell; for plan C also the $154 budget (chance, day, first year not worse). Then bot code or a morning file and an MT5 replay.
**Second round, if its data can be had:** the dealers' gamma itself (SqueezeMetrics' free daily file, 2011 on): below its 250-day median, and below zero, same uses and bars. Registered now so that the first round's result can't shape it.

Search gate: G1 grep above; G2-G5, G8 unchanged accounts; G6 data in the repo to 20 Nov 2026 (`data/public/batch9_cboe.json`, `vxn_vxncls.csv`); G7 all facts known at 09:36.
Command: `uv run python -u -m scripts.newinfo_20261229 s1 | s2` -> `docs/jx_runs/newinfo_20261229.txt`

## Result, first round (29 Dec 2026): FAIL, all 24
- **Stage 1:** one pass, C2 (clean mornings on Fed decision days -0.47 stops on 49 trades, other clean days +0.40; t 3.0, both halves). Everything else out.
- **Stage 2:** C2 fails: in 2024-26 Fed days were better, not worse (+1.20 on 20 trades). (The Fed dates in the repo start in 2016, so 2010-15 could not be checked; the 2024-26 sign alone fails it.)
- O2 (implied against real range) is good in the untouched years (+0.42, t 1.9) but was -0.10 in stage 1: out, no second look. A stop scaled by implied volatility is worse (t -2.1).
- The volatility gauges stand in for the dealers' gamma, so the second round (the gamma itself) now has a low chance; it stays registered, not run.
