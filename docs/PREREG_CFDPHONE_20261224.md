# CFDPHONE (24 Dec 2026): the same trade placed by hand from a phone, no PC

Jx: find a way to run FundingPips without the PC on. VPN and VPS are banned there, so nothing hosted elsewhere is tested. Manual trading from the MT5 phone app needs no server and no bot.

- **Rules read (official, 1 Step Flex page):** challenge: overnight and weekend holding allowed. Funded: trades are closed automatically 21:45-22:00 UTC in winter (20:45-21:00 in summer), "will not result in an account breach". Indices pay swap overnight.
- **By hand:** after the 09:30-09:35 New York candle closes, buy if it is up, sell if down, L minutes late; stop and target set at once from the fill (same distances as the bot).
  - **SLEEP:** nothing more that night. Challenge: closed by hand at 07:05 Malaysia time (Friday's trade on Monday 07:05). Funded: the firm's automatic close (price at 16:45 New York).
  - **ALARM:** closed by hand at 15:55 New York. **MIDNIGHT:** closed by hand at 00:00 Malaysia time.
- **Costs:** 0.0075% as before, 1 point worse fills on every trade, 2 more points on exits after 16:00, swap 0.02% of price a night, three times on Friday (assumed; read the real rate in the trial). Stop-outs get the slip seen on ticks. Winners scaled by the factor that gives the bot 66% of its edge; the same factor in every arm.
- **Data:** NQ 1-minute bars for every arm, also the bot's, 2016-23 and 2024-26; FundingPips $10K, 2% limit, $77, 200 histories.
- **Rule, fixed now:** main arm SLEEP with L = 2. It is offered to Jx if, in both markets, it keeps at least 80% of the bot's profit a year **and** a payout within $750 of fees in at least 95% of histories. L = 1 and 3, ALARM and MIDNIGHT are reported, not chosen between.
- Known in time: direction and stop distance at 09:35; exits are clock times, stops and targets are orders at the broker.

## Result (24 Dec): FAIL
- SLEEP, 2 minutes late: 829 / 1,414 a year against the bot's 1,809 / 1,682 (46% / 84%), payout within $750 89% / 97.5%. 1 minute late keeps 84% / 99% but only 94.5% within $750 in 2016-23; 3 min 61 / 81%, 5 min 81 / 86%; the jumps between minutes show how noisy this is. ALARM 53 / 85%, MIDNIGHT 31 / 61%.
- Not chosen after the fact: the 1- and 5-minute arms are not offered. Jx is also asleep at that hour.
- Instead: `00_JX_START_HERE/auto_pc` (Windows wake timer, no trading logic), tested by `.github/workflows/auto_pc.yml`. The wake-up itself can only be tested on Jx's PC.
