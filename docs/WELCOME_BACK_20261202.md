# Welcome back (work done 2026-12-01 while Jx was away)

## 1. Honest headline
- **The big idea of the day failed after I caught my own modelling error.**
  - **#822** (the repo's own strategies, one per Lucid account) first passed at $12.8K/yr.
  - Re-reading Lucid's current rules, I found the model was missing LucidFlex's **40% evaluation consistency rule**: no single
    day may be more than 40% of the evaluation profit.
  - Corrected, #822 **fails**: $4.5K/yr, or $10.8K/yr with a paid add-on, worse per dollar than the friend's strategy.
  - All the withdrawn figures are marked in the ledger.
- **Your friend's strategy is unaffected:** its winning days never pass 40%. LucidDaily was already modelled correctly.
- **The plan that's still backed by the numbers:** the friend's strategy on Topstep and Lucid.
  - Plan E: about $60K/yr in the 2021–26 backtest with $11K cash on hand.
  - Only if **both firms' support say yes**, and the friend doesn't run the same strategy at those firms.
  - Otherwise, today's plan: 1 Topstep account, about $6K/yr.
- **Fallback if Lucid says no to the friend's strategy:** own strategies with Lucid's paid 50% add-on would still net about
  $10.8K/yr in the backtest (holdout $6.3K/yr) on about $3.3K cash. The add-on's price is not published. This is a FAIL as
  registered, so it's information only.
- **#823** (own strategies at DayTraders, up to 20 accounts): FAIL. Its rules don't pay random trades.

## 2. Do these first (only you can)
1. **Send the support questions** in `docs/SUPPORT_QUESTIONS_20261201.md`, in writing. They decide everything above.
   - Topstep's current rules ban "coordinated trading ... trade the same strategy simultaneously" with other people. **Until
     answered: only one of you two runs the friend's bot at Topstep, and nobody shares payouts.**
   - Lucid: may you run a strategy someone else wrote, on your own account?
2. **Phone alerts (5 minutes):** install the free **ntfy** app, then `setx BRIDGE_NTFY_TOPIC <random topic>` on the trading
   PC. See `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.
3. **Before buying anything,** check `data/radar/prop_promos.md` (updated daily). Topstep gives 20% off a first purchase with
   an affiliate code.

## 3. Done and still valid
- **Bot safety:**
  - A restart can no longer double an entry.
  - An unknown open position blocks new entries.
  - The bot survives unexpected errors.
  - A timed-out order is never re-sent blindly.
  - Topstep re-login and safe retries.
  - Phone alerts.
  - All tested.
- **Forward log on Actions, every weekday:** the live engine runs on real NQ data (`data/forward/own822_log.csv`). On 30 Nov it
  saw the same friend's signal as your PC's practice run.
- **Promo watch:** in the daily radar.
- **Rule watch:** the radar now checks the exact Lucid, Topstep and DayTraders rule pages our figures depend on.
- **Prop search 4:** no new firm can take the friend's bot.
- **#814 / #810** (US going-private deals, on delisted prices): KILL / FAIL.
- **Near-miss scan:** 51 old ideas; none worth re-running.
- **Topstep Perps** (crypto, planned): price it the day it launches.

## 4. Still running
- **UniswapX shadow quoter (#820):** first session data around 15:40 UTC. Result: RESULT_820
- **NF40 Lighter verdict:** 2 Dec.
- **Forward logs:** #822 (daily) and #804b (SEER tender).
