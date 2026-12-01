# Welcome back (work done 2026-12-01 while Jx was away)

## 1. Do these first (only Jx can)
1. **Send the support questions** in `docs/SUPPORT_QUESTIONS_20261201.md` to Topstep, Lucid and DayTraders, in writing. Keep the
   replies.
   - Why: Topstep's current rules ban "coordinated trading ... trade the same or opposite strategy simultaneously" with other
     people. If you and your friend both run the bot at Topstep, that wording fits.
   - Until the replies come: **only one of you runs the bot at Topstep, and nobody shares the other's payouts.**
2. **Phone alerts for the bot (5 minutes):**
   - Install the free **ntfy** app on your phone.
   - Make a random topic and subscribe to it in the app.
   - On the trading PC, run: `setx BRIDGE_NTFY_TOPIC <topic>`
   - Steps are in `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`, section "Phone alerts".
3. **Before buying any evaluation,** check `data/radar/prop_promos.md`, which lists today's discounts on the firms' own pages.
   - Topstep gives **20% off a first purchase** with an affiliate code (its own help page).
   - The 25%-off code ran 25–30 Nov and has ended.

## 2. Good news
- **The live bot is much safer.** Each item below has a test (`uv run pytest -q`, all pass).
  1. **Restart mid-day:** a restart no longer sends the day's entry a second time. Before, a crash and restart after the
     entry meant two positions and double the risk.
  2. **Unknown position at start:** if the account holds a position the bot can't explain, it sends no new entries that day
     and alerts you.
  3. **Unexpected errors:** the bot no longer dies on an unexpected error. It records the error and carries on. After 10 in a
     row it cancels resting orders, alerts you and stops.
  4. **Order timeouts:** after one, the bot checks the account before retrying, so a timed-out order can't be doubled.
  5. **Topstep connection:** it logs in again when the session token expires and retries read-only calls after network
     blips. It never repeats an order or a flatten after a timeout.
  6. **Phone alerts** for orders, errors, stale data, a failed flatten, and the bot starting.
- **Promo watch:** the daily radar now records every discount on Topstep, Lucid, DayTraders and The Trading Pit pages, with
  first-seen dates.
  - Sale buying added $2–6K per firm in the backtest.
  - The Trading Pit qualifies only at ≥ 50% off, so this is how we'd catch it.

## 3. Honest results
- **Prop search 4:** no new prop firm can take the friend's bot.
  - Five firms (Tradeify, Blueberry, Finotive, Goat and IQ Capital) ban a strategy you got from someone else.
  - Traders Launch has no usable platform.
  - Bulenox and BluSky are unresolved; their bot answers don't load. One support question each settles them.
- **Topstep "account stacking" risk:** its rules ban repeatedly hitting the loss limit and switching to a new account. The
  recycle plan does that about 14 times a year, so Topstep could read it that way. That's question 2 for Topstep support.
- **Near-miss re-test scan:** 51 earlier ideas that failed with a positive effect. None is worth re-running: the ones with a
  real payer earn 8–28% a year, and the rest are already in forward tests.
- **#814 / #810 (US going-private deals, with delisted prices from Tiingo):** RESULT_814_810
- **UniswapX shadow quoter (#820), first session:** RESULT_820

## 4. Running by itself
- Daily: radar (now including promos), #529 executor dry run, #804b odd-lot forward log (first deal: SEER, Dutch tender
  $2.05–2.35).
- CrossTrade practice dry run on your PC each trading day. It now counts the new failure events as errors.
- Scheduled checks: NF40 Lighter verdict (2 Dec), UniswapX 48-hour verdict, reconcile 30 Nov after the 2 Dec data.
