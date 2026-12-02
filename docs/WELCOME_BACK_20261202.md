# Welcome back: what happened on 2 Dec (one page)

## The short version
- **Your friend's strategy is still the best thing we have**, and today it got about twice as good in testing.
- Nothing outside prop firms works. We tested: memecoins, CFD prop firms, more futures firms, and every other strategy
  in the repo.
- Nothing is switched on yet. Everything new waits for your decisions below.

## What finished, and the results
| Test | Result | Why it matters |
|---|---|---|
| Friend's strategy, bigger size ($1,300 instead of $900 per trade) | **Passed** | Per account: Topstep $7.3K → $11.4K/yr, Lucid $6.4K → $13.0K/yr (2024–26 data the test never chose on) |
| Friend's strategy, smaller take-profit (0.75× the stop instead of 1×) | **Passed** | A further +17% Lucid / +22% Topstep, even when fills are counted strictly |
| Both together, one account | | About **$15.2K/yr at Lucid** and **$13.7K/yr at Topstep** (backtest) |
| His other rules (levels, entry, timing, stop limits), and targets 1:3 to 1:9 | Keep his originals | Variations only looked good in one period. Big targets lose money. |
| Every other strategy in the repo, on Nasdaq / S&P / Dow | **None beats his** | His edge is Nasdaq-specific |
| Is our backtest really his strategy? | **Yes, exactly** | His public repo has the same code; all 42 of his real forward-log trades match ours |
| Memecoin sniping (Pump.fun data) | Dropped | Break-even at best, depends on rare pumps, faster bots win |
| CFD prop firms (FTMO-style) | Out | Their rules lose money for our strategies |
| More futures firms (about 10 checked) | No new ones | They ban bots, block Malaysia or pay too little |
| Finotive and IQ Capital | **Possible** | Accept Malaysia, allow your own bot and NinjaTrader; only the commission is unknown |
| The Trading Pit | Out | Its site needs a VPN in Malaysia |

## Bot fixes made today
- **News:** the bot now skips trading around every big US news release, not just FOMC.
- **Startup:** if it can't connect to NinjaTrader at the start, it retries, then writes down why. The 2 Dec practice run
  failed silently, most likely for this reason.
- **New settings:** bigger size and the smaller target are ready as one-line switches, **off by default**.

## Decisions only you can make (at most 3)
1. **Send the support emails** (ready in `docs/SEND_THESE_MESSAGES.md`):
   - Topstep: mention the $1,300 size; it is closer to their "account stacking" rule.
   - Lucid.
   - Finotive and IQ Capital: just the commission per MNQ trade.
2. **Turn on the two improvements?** Size $1,300 (`--risk 1300`) and target 0.75 (`BRIDGE_TARGET_R=0.75`).
   - Both were chosen on the same 10 years of history, so start with size only and watch the forward log.
   - The target change alters your friend's rule: ask him first.
3. **Keep NinjaTrader and the CrossTrade add-on open** for the nightly practice run, and send me the last lines of
   `data\crosstrade_dryrun_20261202.log` from the PC.

## Still running on their own
- **UniswapX test (#820):** 99 of 150 orders, losing at every margin; verdict at 150.
- **Nightly practice runs and the daily radar.**
- **The 30 Nov signal check:** waits for market data after 27 Nov.
