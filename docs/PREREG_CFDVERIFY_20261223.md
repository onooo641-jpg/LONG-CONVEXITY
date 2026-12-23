# CFDVERIFY (23 Dec 2026): open rule points closed on the firms' own pages, and what that lets us price

Question: Jx asked to verify the remaining CFD firms. The firms' own sites are now readable from the session (hosts approved by Jx).
Which open points are settled, and do WSFunded (commission now official) and Blueberry's newly found Flex 1-Step pass the CFD bar?

## Facts read on official pages, 23 Dec (before any run)
- WSFunded help.wsfunded.com (pages updated 14 Dec): indices $0/lot on MT5; Ultra, Classic, Elite, Prime indices 1:20 (Rapid, Flash, Power, Stellar 1:10);
  raw spread; Malaysia not in the excluded list; EAs allowed; funded news window +-4 min (NFP, FOMC, minutes, GDP, CPI, speeches, oil inventories), profit
  made in it may be deducted; one-idea risk <= 50% of daily limit (2.5%; Elite 2.5%); SL within 2 minutes.
  Ultra 10%/5%, 5% daily, 10% static. Classic 8%/5%, 5%, 8%. Elite 6%/6%, no daily, 6% static, first payout 30 days. All 4 days, then every 10 days, 80%.
- Blueberry Flex 1-Step 100K (help.blueberryfunded.com 16390472): 12% target, 12% static, 3% daily, 1% live loss per idea in both stages (first time soft,
  second closes), indices 1:10, 14-day payouts, 85%, no minimum days; news +-5 min counts even a stop-out, three strikes for life; own disclosed EA only.
  Price not readable (its checkout page refuses automated reading): priced at $500, $700, $900.

## Run (`scripts/cfdverify_20261223.py`)
- Data/engine: same as CFDFOUR (real US100 ticks, 200 resampled 3-year histories per pool, challenge closes at the target). Setting OD575 f0.125 k8.
- Known at decision time: size (20-day median range, balance) and news calendar before 09:35; stop/target/flat rules fixed at entry.
- WSFunded sizing 8; challenge risk 1/1.5/2%, funded 1/1.25%. Fees $529 / $563 / $563 (Elite price unlabelled on the page, assumed).
- Flex sizing 4 and 8; challenge and funded risk 0.5/0.625/0.75%. **No trade on red-news days** (the EA's existing mode), so scheduled news strikes cannot happen.
- Risk is chosen on 2016-23 at +1 point; 2024-26 only confirms.
- PASS bar (unchanged): at +1 point 2024-26 mean >= $10K/yr, >= 2x median cash, <= 10% losing histories, 2016-23 >= 0; and > 0 at +2.
- Flex must pass at $900 to be called price-independent. Also printed: share of trades whose live loss reaches 1%.
