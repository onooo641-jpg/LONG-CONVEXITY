# Welcome back: what happened on 3 Dec (one page)

## The short version
- **W is the best setting of your friend's strategy.** Three searches tested 3,000 combinations, and nothing beats it
  by a wide margin.
- **UniswapX quoter (#820): GO in the shadow test.** It made money at a 3 bps margin over 205 orders, without real
  money. A second, independent window is running now to confirm.
- Nothing is switched on. Everything waits for your decisions below.

## What finished
| Test | Result | Figures (one account, $1,300 risk, backtest) |
|---|---|---|
| #868: 1,000 combinations of his rules | **PASS: W** (target 0.5×stop, max stop 60, lookback 6, sweep 2 pts, confirm 45) | 2021–26 vs his rules at 0.75R: Lucid +65%, Topstep +119%. 2024–26, never chosen on: Lucid $15.2K, Topstep $11.7K per yr (strict fills). |
| W checks | **All passed** | 1-min-late entry, touch fills, coin flip; live engine = backtest on 60 of 60 sessions |
| #872: 1,000 more around W | FAIL | The winner collapsed when entering 1 minute late |
| #873: 1,000 more, scored under the harshest fills, bar +20% | **FAIL** | Best on the held-out years: Lucid −9%, Topstep +10% vs W |
| #820 UniswapX shadow quoter | **GO (stage 0)** | 205 orders; at 3 bps it would have won 44% of them; profit per win +6.6 bps (median +3.1); speed fine |

**Why not 50% better?** After 3,000 combinations, W sits near the top of what these rules can do. A much bigger gain
would need a new signal or more accounts. Changing the settings again won't get there.

## Decisions only you can make (at most 3)
1. **Switch the bot to W?**
   - Setting: `BRIDGE_STRATEGY=ltf_sweep#868W` with `--risk 1300`.
   - It is already in the nightly forward log as a paper variant.
   - Safest path: one account first, and watch a few weeks of forward log against the backtest.
2. **Send the support emails** in `docs/SEND_THESE_MESSAGES.md`:
   - sections 1–6: Topstep, Lucid, Finotive, IQ Capital;
   - **new section 7: Uniswap Labs**, six questions on whether an individual in Malaysia can become a quoter.
   - No money is needed for #820 until they answer (plan: `docs/PLAN_820_STAGE1_QUOTER_20261203.md`).
3. **Keep NinjaTrader and CrossTrade open** for the nightly practice run, and send me the last lines of the PC log.

## Still running on their own
- **#820b:** the second UniswapX window (150 orders or 96 h). If it fails, the quoter plan stops.
- **Nightly forward log:** W, two runners-up and an info-only #872 variant.
- **Daily radar.**
