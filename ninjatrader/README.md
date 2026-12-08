# Running the ES NY session strategy inside NinjaTrader (no CrossTrade)

**Why:** with a $500 start, CrossTrade's $49/mo is most of the cash need (#883 addendum C). Run in NinjaTrader itself,
$500 covers 64% of start months at $900 risk and 40% at $1,300, against 20–25% with CrossTrade.

**Status: DRAFT.** `SessionOrbJx.cs` ports `strategies/session_orb.py`. It has not been compiled or run yet.

**Steps (Jx, on your PC):**
1. **Install:** NinjaTrader 8 → New → NinjaScript Editor → Strategies → right-click → New Strategy, name it `SessionOrbJx`.
   Replace all the text with `SessionOrbJx.cs`, then press F5 to compile. Send me any errors.
2. **Set up a test:** on a **Sim** account, open an MES chart, 1 Minute, the front month (MES 03-27 after the roll).
   Add the strategy with the defaults.
3. **Run 2+ weeks on Sim.** Check each day's trade in the Output window against the forward log line
   `session_orb_ES_NY_15`. Entry, stop and target should match to the tick.
4. **Check the licence:** confirm in NinjaTrader that automated strategies are allowed on your Lucid connection with your
   licence type. Not verified here.
5. **Go live:** only then attach it to the Lucid account.
   - Risk: $900 for the best chance on $500, or $1,300 for more income.
   - Max contracts: 20 until the account has $1,000 profit (Lucid scaling), then 30, then 40.
