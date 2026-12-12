# Running strategies inside NinjaTrader (no CrossTrade)

**Why:** CrossTrade Pro costs $49/mo ($588/yr; about $470/yr billed yearly, "Pay yearly and save up to 20%",
crosstrade.io/pricing rendered 2026-12-11, `data/public/render_nt_crosstrade_cost.json.gz`). On one Lucid account that
is about 10% of Z's modelled income (2024–26: $5,794/yr after CrossTrade → $6,382/yr without). Both routes run inside
NinjaTrader on the same CQG connection, so whatever NinjaTrader licence Lucid needs is needed either way.

## LtfSweepZ.cs: the friend's strategy Z (use this one)

**Status: logic and order handling verified offline (2016–26); never yet compiled or run inside NinjaTrader.**
- `scripts/zport_parity.py`: the bar-by-bar rules (mirrored line for line in the C#) give the same orders as Z's
  generator on every day 2016–2026 (`docs/jx_runs/zport_parity.txt`).
- `scripts/zport_cs_check.py`: the C# file itself, compiled with mono against stand-ins for NinjaTrader's classes
  (`check/`), fed the 1-minute bars: same orders as Z + the Python bot's tick rounding and sizing (time, side, contracts, entry,
  stop, target), none extra: 748/748 in 2024–26, 2,744/2,744 in 2016–26 (`docs/jx_runs/zport_cs_check*.txt`).
- `scripts/zport_nt_emulate.py` (2026-12-12): the C# run as State.Realtime against a stand-in for NinjaTrader's order
  handling (fills, stop/target bracket, 15:30 cancel, 16:00 flat, session close), trade by trade against the research
  book at $1,300, 2016–26: 2,174 trades identical, 549 both unfilled, and 21 explained differences that are the
  backtest's, not the port's (19 time exits one bar apart: the bots flatten at 16:00:00, the backtest at the 16:00
  bar's close; 1 fill in the 15:30 bar that the bots cancel; 1 holiday early close). Unexplained: 0
  (`docs/jx_runs/zport_nt_emulate.txt`, re-run identical).
- Fixes from that check (2026-12-12): (1) skip the entry when the market is already through the limit (the backtest
  never takes these; they lost $30.5K over 2016–23 at $1,300); (2) Day orders and a cancel at the session's last bar,
  so on a holiday early close an unfilled entry cannot rest through the halt and fill at the 18:00 reopen;
  (3) exit-on-session-close as a safety net (flattens before a holiday early close); (4) the 15:30 cancel also cancels
  the unfilled rest of a part fill; (5) time-zone conversion that cannot throw on a Local/Utc time stamp.
- Not covered offline: whether it compiles against the real NinjaTrader DLLs, NinjaTrader's own bar time stamps and
  fill engine, the data connection, restarts. Only running it inside NinjaTrader covers those.

**If you cannot run a Sim period:** a Lucid evaluation is itself simulated money, so it can be the test: compile
(step 1), run it on the first evaluation for 2+ weeks, and send me the Output window (`Z SENT` / `Z skipped` lines)
or the account's trade list; I compare each day with forward_822. Worst case is one evaluation fee ($80).

**Steps (Jx, on your PC):**
1. **Install:** NinjaTrader 8 → New → NinjaScript Editor → Strategies → right-click → New Strategy, name it `LtfSweepZ`.
   Replace all the text with `LtfSweepZ.cs`, press F5 to compile. Send me any errors.
2. **Chart:** MNQ front month, 1 Minute, Trading Hours **CME US Index Futures ETH** (24 hours: the 15-minute pools use
   overnight bars), Days to load 3 or more. Add the strategy with the defaults ($1,300 risk, 40 max).
3. **Sim first, 2+ weeks, next to the Python bot.** Each day compare the Output window line `Z SENT: ...` with the bot's
   journal / forward_822 `ltf_sweep` row: time, side, contracts, entry, stop and target must match to the tick.
4. **Lucid account:** evaluation: `Lucid funded ladder` off, Max contracts 40. Funded: ladder on and `Account start
   balance` 50000 (it reads the balance and uses 20/30/40 micros at < $1,000 / < $2,000 / above).
5. **Then** switch the Lucid account from the Python bot to this strategy and cancel CrossTrade. Run one or the other,
   never both on the same account.

**Rules of use:** start it before 09:30 ET and leave it running all session; it sends at most one order a day. If
NinjaTrader restarts mid-session it rebuilds the day from history and will not send a second order, but it does not
re-attach to an order already working: check the account's orders by hand after any restart. The Python bot's extras
(payout alert, journal, news blackout, restart recovery) are not in this file.

## SessionOrbJx.cs: Jx's ES NY session stream (draft)

Ports `strategies/session_orb.py`. Compiles against the stand-ins; trades not checked against the generator yet.
Same Sim-first steps, on an MES chart (MES front month), defaults = ES NY 15m.
