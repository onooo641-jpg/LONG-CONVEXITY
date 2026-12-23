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

## Results (23 Dec, repeat identical, `docs/jx_runs/cfdverify_20261223.txt`)
```
Flex sizing 4, risk 0.625%: live loss >= 1% on 0.03% of 2990 trades; news days skipped 30%
Flex sizing 4, risk 0.750%: live loss >= 1% on 0.03% of 2990 trades; news days skipped 30%
Flex sizing 8, risk 0.625%: live loss >= 1% on 0.03% of 2990 trades; news days skipped 30%
Flex sizing 8, risk 0.750%: live loss >= 1% on 0.03% of 2990 trades; news days skipped 30%
program | risk | 24-26 +0/+1/+2 | lose (+1) | cash 50%/90% | 16-23 +0/+1/+2 | verdict
  WSFunded Ultra 100K                    2.000%/1.250% | 32,405 / 29,060 / 25,008 | 1% | 4,761/8,384 | 31,738 / 23,473 / 17,442 | PASS
  WSFunded Classic 100K                  2.000%/1.250% | 30,256 / 26,447 / 23,249 | 2% | 6,756/11,772 | 28,910 / 21,299 / 15,107 | PASS
  WSFunded Elite 100K                    2.000%/1.000% | 23,314 / 20,206 / 17,253 | 4% | 9,571/16,907 | 19,901 / 11,952 / 5,906 | PASS
  Blueberry Flex 100K $500 sizing 4      0.750%/0.750% | 13,346 / 11,795 / 10,384 | 3% | 1,000/2,000 | 9,055 / 5,739 / 3,441 | PASS
  Blueberry Flex 100K $700 sizing 4      0.750%/0.750% | 13,080 / 11,509 / 10,082 | 4% | 1,400/2,800 | 8,748 / 5,357 / 2,971 | PASS
  Blueberry Flex 100K $900 sizing 4      0.750%/0.750% | 12,815 / 11,223 / 9,781 | 5% | 1,800/3,600 | 8,441 / 4,974 / 2,501 | PASS
  Blueberry Flex 100K $500 sizing 8      0.750%/0.750% | 21,555 / 19,466 / 17,527 | 0% | 1,500/2,500 | 14,657 / 9,362 / 6,188 | PASS
  Blueberry Flex 100K $700 sizing 8      0.750%/0.750% | 21,153 / 19,029 / 17,062 | 1% | 2,100/3,500 | 14,205 / 8,799 / 5,492 | PASS
  Blueberry Flex 100K $900 sizing 8      0.750%/0.750% | 20,752 / 18,592 / 16,598 | 1% | 2,700/4,500 | 13,754 / 8,235 / 4,796 | PASS
  WSFunded Ultra 100K                    first payout: median 100 days (slow 1 in 10: 330), $5,487, 3 challenges; within 1/2/3/5: 20%/41%/60%/72%; never 0%
  WSFunded Classic 100K                  first payout: median 91 days (slow 1 in 10: 275), $6,045, 4 challenges; within 1/2/3/5: 14%/33%/46%/60%; never 0%
  WSFunded Elite 100K                    first payout: median 130 days (slow 1 in 10: 332), $7,410, 6 challenges; within 1/2/3/5: 8%/18%/26%/46%; never 0%
  Blueberry Flex 100K $700 sizing 8      first payout: median 138 days (slow 1 in 10: 425), $2,863, 1 challenges; within 1/2/3/5: 52%/75%/87%/96%; never 0%
  Blueberry Flex 100K $900 sizing 8      first payout: median 138 days (slow 1 in 10: 425), $2,863, 1 challenges; within 1/2/3/5: 52%/75%/87%/96%; never 0%
```
- **WSFunded Ultra PASS** (best of its three plans) on fully official rules: now ready, one account. Not in this engine: the bot's 60 s minimum hold and the rare news windows outside 10:00
  (the audited single-history figure, $24,509, had the hold). **Blueberry Flex PASS** at sizing 8 and at sizing 4 at every price tried; replaces the 1-Step Classic. Its price is still unread.
- Tick losses reach 1% live on 0.03% of trades. Unscheduled "market-moving events" also count as news strikes at Flex: not modelled.
- Other points settled: FXIFY All-In feed has no index commission, IP/devices free; Audacity excludes only Syria, Iran, Venezuela, North Korea by name, TECH100 $5/side, live spread 2.2;
  Blueberry Classic news = +-2 min, stop hits count (already avoided); Atlas confirms the ban on copying to another firm "even when both accounts are yours"; Hex's own page matches the priced
  rules, $260 on sale; The5ers indices 1:25, single-instrument rule stands (out); Hyper Funding's host has disabled the site (out).
- Not published anywhere by the firm: AIFO index commission; Audacity contract size; CMC country list and index commission; Venus commission, VPS rule and company name.
- FundingPips' site and help centre refused automated reading (429/403) and were left alone.
