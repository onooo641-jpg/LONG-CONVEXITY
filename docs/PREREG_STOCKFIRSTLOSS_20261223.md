# STOCKFIRSTLOSS: stock, options and first-loss prop firms, tested properly (Jx, 23 Dec 2026)

## Rules read first (official pages saved 16-22 Dec)
- **Options, Vanquish: OUT on eligibility.** Terms section 2: the funded programme is open to "a legal resident of the 50 United States/DC" only. Also wrong earlier: its Advanced plan does
  allow spreads and selling. No other options firm open to Malaysians found in two searches (a search gap, not proof).
- **Stocks, Trade The Pool (Flex Day):** 6% target, 4% max loss (static; the floor moves to the start balance once equity is +6%), 2% daily pause (treated as: trading stops for the day at -2%, not a
  breach), at least 10 positions, best position <= 50% of profit (both phases), 3 days of >= 0.5% per payout, payout every 14 days, 70%. Fees $545 (100K), $1,475 (200K). Buying power 1x intraday.
  All positions are closed 10 minutes before the close. Bots are banned; "a human must personally place every trade"; calculators and screening are allowed. So: hand-placed entry with stop and target.
  **Unread: country list (Malaysia), exact commission, account limit.**
- **First-loss:** the deposit takes every loss, the firm keeps a share of profit. Upper bound: own broker account (100% share).

## Test 1: Trade The Pool, by hand
TQQQ/SQQQ (NQ), UPRO/SPXU (ES), TNA/TZA (RTY): 3x funds, buy only (the inverse fund for shorts), so at most 3x index exposure; priced from futures minute bars (synthetic, fund tracking not
measured). Signal: sign(close - 09:30 open) after 5/15/30/60/120 minutes, follow or fade; entry **one minute later** (hand delay). Stop 0.1/0.15/0.25/0.35/0.5/0.75/1 x 20-day median range, target
1/2/3/5/8/20 x stop, out at 15:49. Risk per trade 0.25/0.5/0.75/1/1.5/2% (capped by 3x exposure), funded and challenge chosen separately. Cost 2 bp of index round trip (about 4 cents per $65 share: commission,
spread, slippage); stress 4 bp.
## Test 2: first-loss / own deposit of $10,000
Same setups (no hand delay; the bot's own setting reported separately) at $ risk 0.5/1/2/3/5% of the deposit, exposure cap 20x, cost 1.5 bp (stress 3). Profit above the high-water mark is
paid monthly at 50/70/80/100%. Deposit gone = a new deposit. Cash = the most money ever put in.
## Choice and pass (as CFDOTHER2)
Choice = highest min over 2016-20 and 2021-23 of $/yr x min(1, ($/yr / cash) / 2). Pass Stage 1: 2024-26 >= $10K/yr and $/yr / cash >= 2; 2016-20 and 2021-23 >= 0; stress cost > 0 in 2024-26; top-20
median 2024-26 >= $10K. Kill-only: a survivor needs real fund prices and a rules gate. Signals are known at the entry bar; payouts use only past trades.

## Results (23 Dec): 0 passes
`docs/jx_runs/stockfirstloss_20261223.txt` (1,260 setups), `docs/jx_runs/stockfirstloss_bot_20261223.txt` (the bot's exact setting, context).
- **Trade The Pool 100K:** chosen setup $6,351/yr (cash $3,116, 2.0x), but -$94 at double cost and top-20 median $2,785. Bot setting by hand: $5,383 / $1,549 / $1,330, cash $2,725, $1,399 at double
  cost. 200K: $10,820 chosen (1.1x), $9,691 bot setting (1.3x). FAIL. Close to one Lucid account on paper, but hand-placed daily, thin on cost, and country list, commission and account limit unread.
- **First-loss / own deposit $10K:** chosen setups make -$5,269 to $3,364/yr. Bot setting: 50% share $3,084, 70% $4,677, 80% $6,787, own broker (100%) $8,834. FAIL everywhere (best 0.9x). Deepest losing
  stretch 48 R in 2024-26, so 2% risk per trade can empty the deposit. A first-loss firm is always worse than the same trade in an own broker account unless its leverage is needed; this trade needs 13x at 2% risk.
- **Options (Vanquish):** out on eligibility, US residents only.
- Per-trade edge of the bot setting on futures bars: +0.10 to +0.15 R after cost, t 1.3-1.4 in each period. Positive in all three, not statistically strong in any one alone.
- Timing check: the bot enters when the 09:35 bar closes (09:36:00). Tick-replay direction equals the futures direction at 09:36:00 on 99.1% of 704 days (89.1% at 09:35:00). Earlier figures stand.
- zimtra.com and tradethepool.com did not open from the sandbox today; Zimtra's terms are unread (own deposit at risk, so covered by Test 2's upper bound).

## Addendum A (written before its run): the firms missed the first time
The first pass looked at one firm per type (Jx: "sloppy", correct). Desk list now:
| Firm / plan | Rules used (source) | Status |
|---|---|---|
| Single Session equities 100K: Iceberg, FundedRight, Dojo and other Prop Account LLC brands | $600 list; 10% target; 3% max loss trailing the closed balance, locks at start; 2.5% daily trailing from the day's high (hard); 2.5% daily profit cap in the evaluation; 3 days >= 0.5%; funded best day <= 25%; 80%; 2:1 on S&P 100 stocks; $0.02 a share a side (Iceberg/FundedRight official pages) | test |
| TradeFundrr Stocks Growth 100K | $599 ($399 on another site) + $99/month + $149 on passing; pass = 5 days >= $250 and best day <= 30% (no other target); $3,000 max loss trailing end of day, locks at start; $1,000 daily pause; payout: 5 days >= $250, >= $1,250 profit, half of profit, first three $1,000; $25,000 lifetime cap; 80%; bots banned, manual only (official via search + review sites). Malaysia is in its sign-up country list | test |
| TradeFundrr Options 25K | same, up to $25,000 of option premium | test |
| The TradeMakers Challenge Equities 50K | $350/month + $149; $3,000 target; $2,000 max loss (intraday trailing, end-of-day once funded); $1,000 daily pause; 5 days; best day <= 40%; payouts after 5 days >= $200, balance >= $52,500, max $2,000 (first 4) then $4,000; 80% (official payouts page, search) | test |
| The TradeMakers Instant Equities 50K | $1,500; $2,000 static; best day <= 20%; same payouts | test |
| Strix Options 100K | $569 + $149; 12% target, 6% end-of-day trailing; 8 days >= $200; half of profit; caps assumed 2/4/6/10K; 80%; manual only | test |
| OptionsFunding Growth 100K / Express 100K | $549 / $429 a month until funded + $149; 12% / 10% target; 6% end-of-day / 5% intraday trailing; 8 days >= $200; half of profit; caps 2/3/4.5/6K and 2/4/6/10K; 80%; manual only. Country list unread | test |
| Vanquish | US residents only | out |
| Integra Trade / T3 Global (first-loss, 30x) | non-US residents: $50,000 minimum deposit (its FAQ, via search) | out on capital |
| Zimtra | terms not readable | covered by Test 2 as an upper bound |
| TradeMakers buying power, single-stock noise | unknown | assumed in the firm's favour (3x index exposure) |
- **Stock plans** use Test 1's 1,260 setups, hand entry one minute late, 3x index exposure (Single Session: 2:1 on fast stocks taken as 3x with no single-stock noise, in the firm's favour), 2 bp (Single Session 3 bp).
- **Option plans**: buy a same-day at-the-money call or put on NQ/ES/RTY by the same signals. Price = normal model with the remaining day's expected movement (20-day realised, time-of-day profile), marked up 5%. Cost 1.5% of
  premium round trip (stress 3%). Exit at -30/-50/-100% or +50/100/200/400% of premium, else 15:49. **No real option quotes: kill-only, a pass would need real quotes.**
- Risk per trade 5/10/15/20/30/50% of the max loss, challenge and funded separately; kept buffer 25/50/100% of the max loss. Choice and pass rules unchanged.

## Addendum B (written before its run): TradeFundrr Express (no evaluation)
Stocks 100K and Options 25K at $1,499 + $99/month, funded from day one, the $1,499 returned with the first payout, all else as its Growth plan's funded rules. Same grid, choice and pass rules.

## Results, Addenda A and B (23 Dec): 0 of 11 plans pass
`docs/jx_runs/stockfirms2_20261223.txt`, checks in `docs/jx_runs/stockfirms2_check_20261223.txt`.
- Best 2024-26: TradeFundrr Stocks 100K $2,319/yr at $599 ($2,808 at $399), cash $4,228; TradeMakers Instant $1,501 on $10,500. All others lose, all three options evaluations heavily.
- Options with no price markup and a third of the cost: still fail (best Strix $2,319/yr on $12,667; the others lose; every top-20 median negative).
- Simulator check on a fair coin: 40.7% passes vs 40.0% in theory (static), 25.0% vs 25.1% (trailing, locking).
- Trade The Pool remains the best of these types ($5.4-6.4K/yr on about $3K), still under the bar.
- **Limits:** stock plans were tested on index funds, not on single-stock strategies (no single-stock minute data); option prices are modelled, not quotes; TradeFundrr, TradeMakers, Strix and OptionsFunding rules
  come partly from search summaries of their pages and review sites; Trade The Pool's Max, Swing and Edge plans are not tested (rules or prices unread); Zimtra's terms are unread.
