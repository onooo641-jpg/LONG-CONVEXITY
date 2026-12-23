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
