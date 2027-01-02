# CFD bot: what it does, settings per account, and the steps before money

Bot: `mt5/OpeningDriveScaled.mq5` (MetaTrader 5, **v1.39 (31 Dec): never trades an account that doesn't fit its size setting, and stays out if you placed a trade by hand**; **v1.38 (27 Dec): the PC notices payouts, resets and new accounts by itself**; **v1.37 (26 Dec): two accounts can share the evenings**; **v1.35 (25 Dec): challenge size by balance (FTMO $10K)**; **v1.34 (25 Dec): starts the payout clock on a messy first morning, also after every payout**; **v1.32 (25 Dec): skips messy mornings on funded accounts**; **v1.31 (25 Dec): waits out news minutes on funded accounts**; **v1.30 (24 Dec): can pause once a payout is safe**; **v1.29 (23 Dec): closes the challenge at the target**; **v1.28 (22 Dec, second outside audit): an order above the per-order lot cap is split into several orders with the same stop/target (v1.27 silently cut it to the cap); new input `InpMaxLotsPerOrder` (0 = broker maximum; set it to a firm's own per-order cap where one exists)**; **v1.27: the 60 s hold now lasts a full 60 s (v1.26 could end it up to 1 s early, found by the tick harness)**; **v1.26: safer order handling after an outside review (every trade call checked against the server's answer and retried; correct magic number and link state after a restart; margin check fails closed; spread re-checked after the link wait)**; v1.25: optional limit-order entry (CFDLEVER); v1.24: stop/target measured from the triggering side and optional close-based stop (CFDTICK2), early-close file for US holiday/half-day sessions, OD + ORB modes, never-opposite link, first-minute hold, challenge/funded risk, leverage cap, news-window day skip, US- or EU-DST server clock). Compiles with MetaTrader's own compiler: 0 errors, 0 warnings
(`docs/jx_runs/mt5_compile.txt`). Rule tested in `docs/PREREG_CFDSCALE_20261217.md` (PASS) and re-priced on official firm
rules in `docs/PREREG_CFDVERIFY_20261217.md` Addendum B.


## Set up the bot (FundingPips $10K, start here)
You need a **Windows PC**. The phone app can't run bots. FundingPips bans VPS and VPN, so it has to be your own PC.

**Once:**
1. Start the free trial on fundingpips.com: **2 Step Standard, MT5, $10K**. (The 1 Step plan you will buy isn't offered as a trial. Prices and spreads are the same.)
2. Download [**OpeningDriveBot.zip**](OpeningDriveBot.zip), right-click it, **Extract All**.
3. Double-click **START**. If Windows warns you: **More info > Run anyway**.

START installs MT5 if it isn't there (press **Finish**; press **Cancel** when MT5 asks to open an account, until the black window says "Logged in? Press Enter"), asks you to log in once (tick **Save password**), and does the rest. Wait for the green **DONE**.

**After that it runs by itself (new, 27 Dec).** Every evening before the trade the PC checks the account and changes the settings on its own:

| What happened | What the PC does alone | What only you can do |
|---|---|---|
| New account bought, or passed | Loads the right settings (bought account: clean mornings only until your first payout, then every morning) | Log in to it once in MT5, tick **Save password**. After a pass also, **the same day**: FundingPips' ID check, sign the agreement they email you, then click **Set Reward Cycle: Bi-Weekly 80%** (without that click the account can't trade) |
| Account reset | Back to challenge settings | Press Reset and pay |
| Payout | Tells you the day to ask (new, 30 Dec), counts it, changes the risk | Press the payout button |
| Failed, second try failed, one year over, new holiday calendar | Tells you what to do next | Decide and pay |

If you forget something, nothing breaks: it keeps trading with the old settings, or waits, and keeps telling you. **If something looks wrong, double-click START.**

**FundingPips steps that save days (30 Dec):**
- **Right after buying, do the ID check:** FundingPips dashboard > **Settings > Account Verification**, a few minutes. Then it's done before you pass.
- **After you pass, the same day:** sign the agreement they email you. As soon as the account shows **New**, click **Set Reward Cycle** and take **Bi-Weekly 80%**. You can't change it later, and without this click the account can't trade.
- **Log in to the funded account in MT5 the same day,** before 10pm if you can. The bot's first trade that evening starts the 14 days until your first payout.
- **Ask for every payout on the day the PC tells you** (dashboard: **Rewards > Request Reward**, all of it). One day late each time costs about 2% of the first year, a week 9% to 13%.
- **How to get paid:** in **USDT through Hata** to your bank, any amount from $100. Open the two Hata accounts [before the first payout](#get-paid-prepare-this-before-the-first-payout-30-dec). Bank transfer works only from $500. A request can't be changed afterwards.
- **Before you ask for a payout:** no open trade, and at least 15 minutes after the last one closed.

### Once, at a weekend: new version, phone messages, Windows (10 minutes, 31 Dec)
Best during the free trial, so that everything is tested before you pay.
1. **New version:** download [OpeningDriveBot.zip](OpeningDriveBot.zip), extract it, double-click START, wait for DONE. It needs no login and no answers. (If it asks you to log in, FundingPips' server is offline: close the window and try again on Monday afternoon.)
2. **Phone:** MetaTrader 5 app > **Messages** (in Settings or the side menu). Your **MetaQuotes ID** (MQID) is at the bottom on iPhone, or behind **MQID** at the top on Android. Allow notifications for the app.
3. **MT5 on the PC:** Tools > Options > **Notifications**. Tick **Enable Push Notifications**, type the ID, press **Test**, then OK.
4. (Take a photo of the Windows page before and after the change in this step and in step 5, for the record.) **Windows Update:** Settings > Windows Update > Advanced options > **Active hours** > **Manually**, 6pm to 6am. Then Windows doesn't restart by itself in the evening. (Windows 10: Settings > Update & Security. [Microsoft's page](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/keep-your-pc-up-to-date-with-active-hours))
5. **Sign-in:** Settings > Accounts > Sign-in options: turn on **Use my sign-in info to automatically finish setting up after an update**. Then Windows logs you in again after such a restart. ([Microsoft's page](https://support.microsoft.com/en-gb/windows/automatically-finish-setting-up-a-pc-after-an-update-or-restart-a0dadce5-dca1-1c4d-ce14-a0f480f3265e))
6. **Phone alarm** at 10:20pm, Monday to Friday: did the "Ready" message come?

**From then on, every evening (one hour earlier in US summer time):**
- **About 10:15pm: "Ready. Trade at 10:36pm."** The PC is awake, MT5 is connected, the bot is running.
- **Nothing by 10:20pm?** Turn the PC on, log in to Windows, double-click START. That saves the evening until 10:33pm. Can't reach the PC? [Place the trade on your phone](#pc-cant-run-tonight-place-the-trade-on-your-phone-optional-31-dec).
- **After the trade:** the result and the balance, or why there was no trade. A winner usually closes at about 4:56am, so put the MT5 app on silent at night.
- **When you have to do something** (passed, payout day, failed): one message, and again every 3 days. The same line is in `BOT STATUS.txt` on the desktop.

1 missed evening in 10 costs about 10% of the first year's money and about 4 days until the first payout.

**Every evening:** leave MT5 open and put the PC to **sleep, not shut down**, plugged in, a laptop's lid open.

**Shorter trial: done, passed on 28 Dec (3 clean trades are enough).** How it worked: [CheckPastPrices.zip](CheckPastPrices.zip): unpack, double-click CHECK between 6am and 9pm, wait for DONE (5 to 30 minutes), send Claude `PAST_PRICES.txt` from the desktop. It reads FundingPips' past prices, never trades, and starts the bot again. If it passes, 3 clean trades replace 5 to 10.

**When you buy: download [OpeningDriveBot.zip](OpeningDriveBot.zip) again**, extract it, log in to the new account in MT5, and double-click START in the new folder. **Do this before 10pm or after 10:45pm.** START then loads the challenge settings.

**After the first winning trade** (your decision, 30 Dec), or when the trial ends without one: send Claude `FOR_CLAUDE.txt` from your desktop. It updates itself every night.

**What you still do yourself:** buy, reset, verify your ID, log in to MT5, and press the payout button. Never type a password anywhere except in MT5 and on FundingPips' own site.

**What happens at night:** the PC wakes at 10:12pm Malaysia time (9:12pm in US summer time), Monday to Friday, checks that the bot is running and restarts it if not. From the new ZIP on there is a second wake-up at 10:22pm if the first one failed. The bot trades at 10:36pm. The PC sleeps about 3 minutes after the trade closes: about 2 hours on an average night, until about 5am on about 1 night in 8. If you are using the PC, it stays on.
- `BOT STATUS.txt` on the desktop says in one line what to do: nothing, target reached, payout day, or a problem.
- `night_log.txt` in the bot's folder shows each night, with PROBLEM or WARNING if something was wrong.
- If the PC or MT5 was restarted: log in to Windows. The bot comes back at the next wake-up, or right away if you double-click START (new, 29 Dec: also while a trade is open).
- If the trial isn't $10K, START adjusts the size by itself.
- **Tested (26 Dec)** on a Windows server with a real MT5: installing MT5, trial, bought account, reset, passed, two payouts, a restart. Always the right settings and exactly one bot. The logins were simulated. The same steps without anybody at the PC: tested 27 Dec. The new messages (what to click after you pass, the day to ask for a payout): tested 30 Dec. Clean mornings only until the first payout, and the switch back: tested 29 Dec, all checks passed. **The new evening messages, START shortly before the trade, and the bot staying out with a wrong account size or a trade placed by hand: tested 31 Dec, all checks passed.** A real FundingPips trial login: worked on 27 Dec (in MT5 search for **FundingPips**, take **FundingPips Corp**, existing account, server **FundingPips-Trial**). **Not tested:** a real trade there, how FundingPips books a payout, a real phone message, and whether your PC wakes up (START offers that test the first time).

## Get paid: prepare this before the first payout (30 Dec)

**When you pay the fee (31 Dec):** look up your card's fee for paying in dollars. My figures use 2.5%. GXBank's debit card is listed with 1.2% or none, a Wise card with about 0.43% for the exchange, both from comparison sites, so check in the app. That saves about $1 to $2 on each $77, at every firm. Use a card you already have; a new Wise card costs money, which eats the saving.
About half of the first payouts are under $500. FundingPips sends those only in crypto or to a card. **The crypto way to your bank is now confirmed: Hata,** licensed in Malaysia. It costs about $7 to $10 on a $500 payout, plus what FundingPips takes off (it doesn't publish that). My tables count $20.

**Once, while the challenge runs:**
1. Open **[Hata Malaysia](https://hata.io/)** in your own name, do the ID check and add your bank account.
2. Then sign up for **[Hata Global](https://hata.io/en/gb/hata-global/)** and finish its check too. You need both: only Global takes USDT, only Malaysia pays ringgit.

**Every payout:**
1. Hata, switched to **Global**: Wallet > USDT > **Receive** > **Ethereum (ERC20)**. Copy the address fresh every time.
2. FundingPips: **Rewards > Request Reward**, choose crypto, **USDT on ERC20**, paste the address. **On any other network the money is lost.**
3. When it has arrived: sell **USDT for XRP** with the instant button.
4. Send the XRP to your own Hata Malaysia account (**Internal Transfer**, or **Send to my own account**).
5. Switch to **Malaysia**, sell the XRP for ringgit, withdraw to your bank.

Do steps 3 to 5 in one go, because XRP's price moves. Hata may email you a form asking who sent the money: fill it in, it's required. It can also check a transfer before it credits it.

**Other ways:**
- **Card,** if the request page offers it to you: the easiest, but up to 3 working days slower. I couldn't confirm Malaysia.
- **Bank,** from $500.
- **None of them works?** Tell me. I make a settings file that waits for $625 of profit (your 80% is $500). It brings the same money on average, but the first payout comes 8 to 13 days later, and 4 to 6 in 100 fewer accounts reach one within a year.

## See the trade on TradingView (optional, 29 Dec)
**New (1 Jan): it warns you after a close call.** The chart uses OANDA's prices, your account uses FundingPips'. On 31 December the chart showed a win, but FundingPips' price had just touched the stop. Now the script adds "came close to the stop: check MT5" when the price got within 15% of the stop. On past days that was 8 of 52 trades that weren't stopped. Paste it again if you want the warning.

**New version (31 Dec): paste it again.** On 30 Dec the old one drew the stop 87 points away, the bot's was about 58 to 60, so it still showed an open trade. The cause: it was made for the NDQ chart, and on NAS100USD it counted the whole day and night instead of only market hours. The new one counts market hours only. On 224 past days it had the same entry and direction every time, and its stop was within 6% of the bot's. Checked on Jx's phone on 31 Dec: it runs, and shows the 30 Dec trade as SELL 27836, stop 27896 (60 points), stopped. If the app still shows an old version, remove "Bot trade" from the chart and add it again. Only MT5 shows the real trade.


The script draws the trade every evening at 10:36pm: a grey line at the entry, a red line at the stop, a label with the prices, and how far the stop is. The green target line appears once the trade is halfway there. It never places a trade.

1. Open tradingview.com in a browser (on a phone: Chrome with **Desktop site** ticked), log in and open the chart **OANDA:NAS100USD**, 1 minute. (Not NDQ: that index starts each day with old prices, so the first six minutes can look different from what the bot sees.)
2. Tap the circle with 9 dots at the bottom right, then **Pine Editor**. Delete what is there and paste all of [`TRADINGVIEW_SCRIPT.txt`](TRADINGVIEW_SCRIPT.txt).
3. Tap **Save**, then **Add to chart**. Never tap **Publish script**.

Leave "Clean mornings only" off during the free trial. Turn it on for the paid account until the first payout. Its stop can be a few points off the bot's, so MT5 has the final say. Checked: same entry, direction and kind of ending as the backtest on 224 of 224 days.

### PC can't run tonight? Place the trade on your phone (optional, 31 Dec)
For the paid $10K account, when the PC is off or you can't reach it. **Paste the script above again first (once): its label now shows the lots.**
1. Before 10:30pm: open the script's chart in TradingView, and MT5 on the phone, logged in to the same account. No trade may be open there. Leave the PC off until 10:45pm.
2. At 10:36pm the blue label says, for example, `SELL 26338  lots 0.09  stop 26415 (77 points)  target 25720 (618 points)`. "No trade today": do nothing.
3. MT5: tap **NDX100 > New Order**, type the lots. For a SELL: Stop Loss = the price you see **plus** the stop points, Take Profit = the price **minus** the target points. For a BUY the other way round. Then tap **Sell** or **Buy**.
4. **After 10:39pm leave it.** 1 to 3 minutes late, a clean-morning trade still kept 58% to 81% of the bot's result. 15 minutes late it was only 17% in a market like 2024-26 ([tested](4_WHAT_FAILED.md)).
5. Still open when you wake up? Close it. (On the funded account FundingPips closes it itself between 5:45 and 6am. [Its page](https://help.fundingpips.com/hc/en-us/articles/34504137479441-News-Trading-Weekend-Holding) says that is no breach.)

The lots are for 1.4% of $10K ($140). After the first payout, set **Dollars at risk** in the script's settings to 110, and to 155 once payouts are $308 more than all fees. At $140 they were 0.09 to 0.27 on every day of the past year, so if you see more than 0.30 (0.33 at $155), something is wrong: don't trade. Several devices in the same city and different internet connections [are allowed](https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards).

## By hand (only if START doesn't work)
**1. Open the trial and MT5**
1. Start the free trial on fundingpips.com. Choose **2 Step Standard**, **MT5** and **$10K**. It lasts 14 days. The 1 Step plan you will buy isn't offered as a trial, but the prices and spreads are the same.
2. Install MT5 with FundingPips' own download link if they give one, otherwise from metatrader5.com.
3. In MT5: **File > Login to Trade Account**. Use the login, password and server from FundingPips.

**2. Put the files in place**
1. Get the files: [bot](../mt5/OpeningDriveScaled.mq5), [half-days file](../mt5/early_close_2026_27.csv), [settings for your $154 budget](presets/fundingpips10k_challenge_budget154.set). On each page, press the download button.
2. In MT5: **File > Open Data Folder**, then open `MQL5`.
3. Copy `OpeningDriveScaled.mq5` into `Experts` and `early_close_2026_27.csv` into `Files`.

**3. Build the bot**
1. In MT5 press **F4** (MetaEditor opens). Under `Experts`, double-click `OpeningDriveScaled`.
2. Press **F7**. The bottom line must say **0 errors**. Close MetaEditor.

**4. Switch it on**
1. In MT5: **Ctrl+M**, right-click, **Show All**, find the Nasdaq 100 (US100 or NDX100), right-click it, **Chart Window**. Set the chart to **M1**.
2. **Ctrl+N**, open **Expert Advisors**, drag `OpeningDriveScaled` onto the chart. If it isn't there, right-click the list and press **Refresh**.
3. **Common** tab: tick **Allow Algo Trading**.
4. **Inputs** tab: **Load**, choose `fundingpips10k_challenge_budget154.set`. If the trial isn't $10K, change `InpAccountSize` to the trial's size, otherwise the bot thinks it has already passed and never trades. Press **OK**.
5. Turn on **Algo Trading** in the top toolbar (green).

**5. Check it**
- The bot's name is in the top right corner of the chart.
- **File > Open Data Folder > MQL5 > Files > `opening_drive_journal.csv`** has a `start` line that says `challenge`, `risk 1.40` and `server offset 120 min` (180 in US summer time).
- The **Experts** tab at the bottom shows no red errors.

## Other $10K accounts: which file, when (29 Dec)
Only if you buy there. **If the first account there fails before a payout, make the next one FundingPips' $10K (new, 30 Dec),** set up as at the top of this page: more money and less own cash than a second try at the same firm at all ten, and a better chance at nine ([table](1_DASHBOARD.md#new-on-30-december-your-first-year)). Tell me before you buy it, so I count the lost fee. **Audacity (30 Dec):** 1.4% instead of 1.8% on the funded account until the first payout is a little better (+0.8% in the first year). CMC and AIFO have a [choice](1_DASHBOARD.md#new-on-30-december-your-first-year). I make those files when you start there.

**Download the files again from [`presets/`](presets/), several changed on 29 December.** Load the next file on a day with no open trade. Once an account at that firm has paid you, every later account there uses the "after the first payout" file from its first funded day.

| Account | Challenge | Phase 2 | Funded, until the first payout | After the first payout |
|---|---|---|---|---|
| **Audacity Ability Challenge 2-Step** ($79, new) | `audacity2step10k_challenge` (2.4%) | `audacity2step10k_challenge_phase2` (2.4%) | `audacity2step10k_funded` (1.8%) | `audacity2step10k_funded_after_first_payout` (2.4%) |
| **AIFO 2-Step** | `aifo10k_challenge` (up to 2.4%) | `aifo10k_challenge_phase2` | `aifo10k_funded` (1.125%) | `aifo10k_funded_after_first_payout` (1.5%); `aifo10k_funded_once_1264_ahead` (2.25%) while payouts are $1,264 or more above all fees |
| **Finotive 1-Phase** | `finotive10k_challenge` (2.4%) | - | `finotive10k_funded` (1%) | `finotive10k_funded_after_first_payout` (1.5%) |
| **Blueberry Prime** | `blueberry_prime10k_challenge` (2.4%) | `blueberry_prime10k_challenge_phase2` (2.4%) | `blueberry_prime10k_funded` (0.94%, every morning) | `blueberry_prime10k_funded_after_first_payout` (2.34%) |
| **Blueberry Flex** | `blueberry_flex10k_challenge` (0.75%; **changed 30 Dec, download it again:** a winner now runs until the challenge is passed or the day ends) | - | `blueberry_flex10k_funded` (0.75%, every morning) | same file |
| **WSFunded Ultra** | `wsfunded10k_challenge` (2.4%) | `wsfunded10k_challenge_phase2` (2.4%) | `wsfunded10k_funded` (1.875%) | same file |
| **FTMO 2-Step Swing** (buy **£10,000**, not $10,000) | `ftmo10k_challenge` (up to 2.4%) | `ftmo10k_challenge_phase2` | `ftmo10k_funded_until_first_payout` (0.84%, closes at +3%, then waits) | `ftmo10k_funded_after_first_payout` (0.9%); `ftmo10k_funded_once_392_ahead` (1.125%) while payouts are $392 or more above all fees |
| **BrightFunded Bright** (its own $10K files, new) | `brightfunded10k_challenge` (1.95%) | `brightfunded10k_challenge_phase2` (1.95%) | `brightfunded10k_funded` (1.41%) | `brightfunded10k_funded_after_first_payout` (1.875%) |
| **FXIFY Pay Later** | `fxify10k_challenge` (1.5%) | - | `fxify10k_funded` (0.5%) | `fxify10k_funded_after_first_payout` (0.75%) |
| **CMC** | its own bot, [see below](#cmc-its-own-bot-27-dec) | | | |

Funded files trade clean mornings only, except where the table says every morning.

### Stronger accounts, only from money the firm already paid you (29 Dec)
Four firms sell or allow a stronger version. Buying it first costs more own cash, so wait: **when an account ends** and that firm has paid you clearly more than all fees you paid it, buy the next one like this. Until then nothing changes.

| Firm | When your payouts are ahead of its fees by | Next account | Files |
|---|---|---|---|
| **FTMO** | $882 | Same €89 challenge, again **£10,000**, but type **Standard** instead of Swing | `ftmo_standard10k_challenge`, `ftmo_standard10k_challenge_phase2`, `ftmo_standard10k_funded` |
| **CMC** | $1,203 | Classic $10K with both extras ticked: **Reward Split Boost** and **No Minimum Trading Days** ($134, comes back when you pass) | Its bot asks about it in START |
| **Finotive** | $1,870 | The same account, bigger size limit | `finotive20x10k_challenge`, `finotive20x10k_funded` |
| **Blueberry Flex** | $1,904 | **Prime** $112 instead of Flex | The Blueberry Prime files |

**Your choice (29 Dec): next account at CMC.** Once your payouts are **$668 more than all fees** and an account ends, CMC's Classic $10K with both extras ($134) can follow instead of the same firm. Passed after WSFunded and FTMO. After FundingPips it makes 9% to 21% more on average, but one of four checks had a 4% weaker typical first year. Ask me first: CMC and Malaysia, and its bot on a real CMC login, are not checked yet.

**FTMO Standard only:** once funded, FTMO allows no order within 2 minutes of big news, not even a stop. The bot therefore skips the 16 Fed days a year. It needs the file [`news_fed_2027.csv`](../mt5/news_fed_2027.csv) in the terminal's `MQL5/Files` folder. **Without that file it would trade on those days,** so send me the bot's journal before the first funded trade.

**What you do by hand:**
- **Missing trading days.** If the target is reached early, the bot stops. Then open and close one tiny trade on each missing day: Audacity 2-Step, FTMO and WSFunded want 4 trading days per phase, AIFO 3. At WSFunded with a stop loss and longer than 60 seconds.
- **Payouts:** ask on the first allowed day, also when the bot didn't trade that morning. Audacity from $110 of profit (then your $79 comes back with it), Finotive from $200, the others from the firm's smallest amount.
- **Audacity:** buy the **2-Step**, not Ability One. Put the bot on **TECH100**. An ID check is required. Above $1,000 of profit in 30 days you keep 85% instead of 75%.
- **AIFO:** check the commission first ([question 1](5_QUESTIONS_TO_CHECK.md)). One account only. When an account ends and your AIFO payouts are at least **$632 more than all AIFO fees**, tick **90% split** and **Fast Payout** for the next one (about $103 instead of $79). It allows a VPS with a fixed IP.
- **FTMO:** choose type **Swing** (Standard only later, see the table above) and account currency **GBP, £10,000**: same €89, about 28% more money in the account. Before paying, check that the price still says €89. Leave `InpAccountSize` at 10000: the bot counts in the account's own currency. If the first funded morning has no trade, place one tiny trade by hand, it starts the 14 days. Ask for the first payout on day 14 if you are at least £50 up, before that evening's trade. **BrightFunded:** choose **MT5**; it wants 3 profitable days per phase, the bot waits for them. **Blueberry Flex:** needs the news file (bottom of this page).
- FTMO and FXIFY ban "overleveraging" and Audacity "lot size abuse", all without a number. At any warning, stop the bot and tell me.

### If the firm raises your account (29 Dec)
Some firms make a good funded account bigger for free. The bot must be told: on a day with no open trade click the chart, press **F7**, set `InpAccountSize` to the new size (for example 12500) and press OK. If you forget it, the bot just keeps trading the old, smaller size.

| Firm | When | What you get |
|---|---|---|
| AIFO | 4 months in a row without a failure, at least 4 payouts in them | Double size, 90% split |
| Audacity | At least 2.5% profit in each of three months in a row, and one payout | Double size. Don't trade until it is done |
| FTMO | 4 months, 10% profit, 2 payouts | 25% more, 90% split |
| Blueberry (both) | 3 months in a row, 10% profit, 4 payouts | 25% more |
| WSFunded | 15% within 3 months, 3 payouts | 25% more |
| BrightFunded | A fixed period of 4 months: 10%, 2 good months, 2 payouts. You have to ask for it | 30% more |
| FundingPips, CMC, FXIFY | No such plan. Finotive's can't be reached with this bot | - |

## New in v1.37 (26 Dec): two accounts, one evening
Only needed if you buy a second account. Which firm first: see the [dashboard table](7_OLDER_RESULTS.md#two-10k-accounts-best-order-26-dec). With one account nothing changes, and v1.35 settings files still work.

**When to buy the second:** after the first payout, once payouts are at least $385 ahead of all fees ($308 left after paying $77).
1. Install MT5 a second time in another folder, on the same PC, and log in the second account there. FundingPips doesn't allow a VPS.
2. Put the bot on US100 in both, each with its own account's normal settings file.
3. In **both** bots set `InpPairOn` = true. Set `InpPairRank` = **1** in the account you bought first and **2** in the other. The numbers must be different.
   - `InpPairBoth` = **true** in both (the files have it) where the dashboard says "both".
   - `InpPairBoth` = **false** in both where it says "one".
   - "always" (FXIFY): leave `InpPairOn` = false in both.
4. If an account fails, remove the bot from its chart until the new account is in. The surviving account becomes 1, the new one 2.

**Who trades:** an account that hasn't traded for 14 days goes first (firms close accounts after 30). Otherwise funded goes before challenge, then number 1. The other account trades only if the first one says it sits out. With `InpPairBoth` and both accounts funded, both trade by their own rules, always in the same direction. If the other bot isn't running at all, the account trades alone. If it is running but doesn't answer, there is no trade.

**Checked:** in MT5 on 796 past days with a simulated second account, a restart every day and nine situations, in both modes. 0 mistakes. Not yet tried with two real MT5 programs side by side, so watch the first evenings: the journal has a `pair` line from each account.

## New in v1.35 (25 Dec): challenge size by balance, FTMO $10K. Download the bot and all settings files again

- New inputs `InpChalClean` and `InpChalMessy`: four challenge risks for four balance bands: far below the start, a bit below it, above it, and past half of the target. The size never goes up after a loss.
- **FTMO $10K:** 2.4% on clean mornings and 2.3% to 2.4% on messy ones in phase 1; 2.3% to 2.4% on clean mornings in phase 2, messy ones only after half of the target. The challenge keeps the 6x size limit, so the real loss at the stop is usually under 1%.
- Files for every $10K account: see the [table above](#other-10k-accounts-which-file-when-29-dec).
- $100K at Audacity (Ability One): `audacity_challenge`, `audacity_funded`, `audacity_funded_after_first_payout`.
- All other files behave as before.

## CMC: its own bot (27 Dec)
Not MT5: CMC runs on Match-Trader. FundingPips goes first, so this can wait.

1. Buy (or start a trial of) the **Direct $10K, one step**. Choose leverage **1:100**; it can't be changed later. CMC's site shows no free trial at the moment, only its terms mention one.
2. In CMC's platform: menu, **API Access**, make a key with **full access**, 1 year. Copy it.
3. Download [CmcBot.zip](CmcBot.zip) (newest version, 29 Dec evening), right-click, Extract All, double-click **START**.
4. Answer the questions (first account: Classic **N**, funded **N**) and paste the key into that window. **It stays on your PC. Never send it to anyone, also not to me.**
5. Send me the file `CMC FOR CLAUDE` from your desktop (no key in it) **before the first evening**. I check lot size, spread and symbol.

After that it runs by itself like the other bot: PC asleep and plugged in before 9:12pm. `CMC BOT STATUS` on the desktop says when to ask for a payout. Passed the challenge? CMC gives a new account: make a new key there and double-click START again. The change after your first payout happens by itself.

**Once CMC has paid you (29 Dec): when an account ends, buy the cheaper Classic $10K ($99, two phases)** instead of Direct. Once CMC's payouts are **$1,203 more than all CMC fees**, tick both extras as well (**Reward Split Boost**, **No Minimum Trading Days**, $134 in all): CMC gives extras back too when you pass. START asks which one it is. After phase 1 the bot waits until CMC has opened phase 2 and goes on by itself. It also makes the 3 trading days per phase by itself.

| | Direct, first account | Classic, later accounts |
|---|---|---|
| Challenge | 2% on clean mornings, 1.5% on messy ones only above +5% | 2.4% every morning, both phases |
| Funded, until your first payout | 0.75% | - |
| Funded, after your first payout | **2.4%, clean mornings only (was 1.25%)** | 2.4%, clean mornings only |

It closes by itself at the target and can share the PC with the FundingPips bot.

## New in v1.34 (25 Dec): less waiting. Download the bot and all settings files again

- **`InpClockLots`** now also works after each payout: if the first morning of a new payout cycle is messy, the bot makes one smallest-size trade so that the clock starts.
- **FundingPips, the evening the funded account opens and each time trading is switched on after a payout:** load the bot the same evening. If the account opens after about 10:35 pm Malaysia time, make one 0.01-lot US100 trade by hand on your phone, keep it open 5 minutes, and keep 10 minutes away from big news.
- **All firms: ask for the payout on the first day it is allowed,** even if the bot didn't trade that morning. FundingPips needs at least $100 of profit.
- **Blueberry Prime resets** (one per account, within 7 days): failed in phase 1: buy a new account. **Failed in phase 2: pay the phase 2 reset ($112 for the $10K), you stay in phase 2.** Failed when funded: pay the funded reset ($224 for the $10K) if that account wasn't already a reset; otherwise buy a new one.

## New in v1.33 (25 Dec): more firms skip messy mornings, but only after the first payout. Download the bot and all settings files again

- **New second funded file, `..._funded_after_first_payout`,** for **Finotive 1-Phase and Pro, Blueberry Prime, FXIFY $10K and FundingPips $100K**. Load it on a day with no open trade once the first payout has arrived. If a later account fails, use it from the first funded day of the next one.

| Account | Funded risk until the first payout | After it, clean mornings only |
|---|---|---|
| Finotive 1-Phase ($100K; the $10K has its own settings, see above) | 1.0% | 1.5% |
| Finotive 1-Phase Pro $100K | 1.25% | 1.25% |
| Blueberry Prime ($100K, $50K) | 1.25% | 1.875% |
| Blueberry Prime $10K (`blueberry_prime10k` files, changed 25 Dec: challenge 2.4%; download them again) | 0.94% | 2.34% |
| FXIFY Pay Later $10K (since 25 Dec clean mornings only from the first funded day) | 0.5% | 0.75% |
| FundingPips $100K | 0.9% | 1.35% |

- New input **`InpClockLots`** (0.01): if the first funded morning is messy, the bot makes one smallest-size trade so that the payout clock starts. It happens once per account.
- **Blueberry Prime:** if Blueberry emails you a "risk limit adjustment" (1% per trade), stop the bot and tell me.

## New in v1.32 (25 Dec): skips messy mornings

- New input **`InpMinClean`** (0.5 in the funded files): the bot trades a funded account only if the first six minutes moved clearly one way. On about half of the mornings the journal says "messy opening move" and there is no trade. That is normal.
- Challenges still trade every morning (`InpMinClean` 0).
- **FundingPips $10K funded risk:** 1.4% until the first payout (was 0.9%), 1.1% after it (was 0.8%), 1.4% once $308 ahead (same; **1.55% since 1 January**). Size cap 15x in all three.
- On in the funded files of **FundingPips $10K (both versions), Venus (1.5%), WSFunded (1.875%), BrightFunded (1.41%, then 1.875%) and FTMO (1.125%)**. Other firms: see v1.33 above. Off at the FundingPips $5K, $25K and $50K, Blueberry Flex and Classic, and the bigger FXIFY accounts.

## New in v1.31 (25 Dec): waits out news minutes

- New input **`InpNewsWait`**: on a funded account the bot doesn't take the target 09:39 to 09:50 and 09:54 to 10:05 New York time, because these firms deduct a profit closed close to big news. The stop loss always stays on. Right after the window the bot closes the trade if the target was reached, or puts the target back if it wasn't.
- It is on in the funded files of **FundingPips, WSFunded and BrightFunded**, and off everywhere else.
- **FundingPips challenge risk is now 1.7%** and the funded pause is **3%** on the $10K files.
- **WSFunded:** challenge risk 2.4% (its limit is 2.5% per trade idea).
- **BrightFunded:** challenge risk 1.95%, funded risk 1.41% until the first payout, then load `brightfunded_funded_after_first_payout` (1.875%). At $10K the files start with `brightfunded10k`.

## FundingPips $10K and $25K: which file, when (25 Dec)

1. Challenge, until your first payout: **`fundingpips10k_challenge_until_first_payout`** (1.4%, clean mornings only, about half of them; also after a reset). Once a payout has arrived, later challenges use `fundingpips10k_challenge_budget154` (1.4%, every morning). START and the nightly check choose this by themselves. The free trial also trades every morning. `fundingpips10k_challenge` (1.7%) is only for an open budget.
2. Funded, until the first payout is in your hands: `fundingpips10k_funded`.
3. **After the first payout: `fundingpips10k_funded_after_first_payout`.** Load it on a day with no open trade.

**Every payout:** request it on the first day the dashboard allows it, as soon as at least $100 is there. FundingPips switches trading off itself while it processes the payout (1 to 3 working days), so leave the bot on: it skips those days.

4. **$10K only: `fundingpips10k_funded_once_300_ahead`** (1.55%; was 1.4% until 1 January). Load it once FundingPips has paid you at least **$308 more than all the fees you paid it**. Example: two $77 fees and payouts of $462 or more. Keep using it from then on. No question needed: FundingPips' page says the strike rule applies to On Demand only, and we use Bi-Weekly.
5. **New (31 Dec): an account fails in the first 300 days and at least $500 of your payouts is left after all fees.** Don't press Reset, ask Claude first. You choose: another $10K (steps 6 and 7) or the **$25K with the 3% daily limit** ($255). Its files: `fundingpips3pct25k_challenge`, then `fundingpips3pct25k_funded` (2.4%, clean mornings only, waits at +3%). [Figures](1_DASHBOARD.md#new-on-31-december-a-choice-once-youve-been-paid).
6. **If you stay with $10K and are at least $616 ahead:** buy the **3% daily-limit** $10K ($111). Challenge file `fundingpips3pct10k_challenge`, funded file `fundingpips3pct10k_funded` from the first funded day. **Download both again (25 Dec):** they now risk 2.4% in both, and pause at 12%. Never use these two files on the $77 account: its 2% daily limit would close it.
7. **If an account fails while you are less than $616 ahead** (and step 5 doesn't apply): press **reset** on the dashboard within 7 days (12% off after a failed challenge, 7% off after a failed funded account). It starts again at step 1 with the same 2% limit. **Look at the shop first (1 Jan):** if a sale on all accounts is running (three in the last month), a new $10K costs $60 to $62, less than the $68 reset. The codes `HELLO` and `FP` are only for your first purchase. Use file 3 for the funded part, or file 4 if you are still $308 ahead.

- **The reminder (25 Dec):** Claude can't see your FundingPips account. Tell Claude in the chat each time you pay a fee or receive a payout, for example "paid $77" or "payout $320". Claude keeps the count in `fundingpips_money.csv`, tells you which file to load, and says so when you are far enough ahead.
- **Tell me the same day if FundingPips ever shows a warning or strike for a loss above 1%.** All funded files now risk 1.1% to 1.55% a trade ($110 to $155 on a $10K), above that line. FundingPips' own guideline is 1% a trade; its page says going above it "does not close the account". Until I give you a smaller file, set `InpRiskPct` to 0.8. FundingPips' page lists the strike rule only under the "On Demand" payout option.
- **Choose Bi-Weekly 80%, never On Demand,** when the funded account opens.
- **When to buy the next $10K (optional):** when FundingPips has paid you **$693 more than all fees you paid it**, and fewer than four accounts are open. Claude tells you when you report your payouts.
- **One account only, after one year (new, 30 Dec):** if it fails and you are $1,755 ahead, buy **Audacity's 2-Step $25K** ($195), at $2,961 the $50K ($329), at $4,941 the $100K ($549). If Audacity isn't possible by then: FundingPips' own $25K at $2,295, $50K at $3,177, $100K at $5,994. Claude tells you, checks the rules and prices again, and makes the files for that size first. Nothing to do in year 1.
- **Growing later: buy more $10K accounts, not a $100K** (this is the "more accounts" way; for one account only, use steps 1 to 7). Each account gets its own MetaTrader 5 window and its own file, and each one counts its own $308. Same direction on all of them, always.
- For a $25K with the 2% daily limit, use the files that start with `fundingpips25k`; it has no file 4. With the 3% limit: `fundingpips3pct25k`. The $5K, $50K and $100K keep their one funded file.
- Between files 2 and 3 the $10K differs only in `InpRiskPct` (1.4, then 1.1). The $25K goes from 0.9 to 0.8, with `InpMaxLev` 10 (was 5).
- If a later account fails, use file 3 from the first funded day of the next one.
- In the trial, check US100 -> Specification: contract size 20 and volume step 0.01.

## New in v1.30 (24 Dec): pauses once your first payout is safe

- New input **`InpPausePct`**: on the funded account, no new trades while the profit is at or above this %. When the payout is taken, the balance drops back and the bot starts again by itself.
- Set to **3** in the funded files of FundingPips $10K, $25K and $50K, **12** in the 3% daily-limit FundingPips $10K, **5** in FundingPips $5K, and 0 (off) at every other firm. **Fixed 29 Dec:** WSFunded, Audacity and Finotive had it on. WSFunded and Audacity want more trading days or more spread-out profit before a payout, and a paused bot makes no trades, so it could have waited forever. At Finotive it cost up to 5%.
- **Request the payout on the pay day.** The bot stays paused until the money has left the account.
- **Leave the pause on after the first payout.** It also helped in later payout periods.
- **Two FundingPips accounts:** run the same file on each, in its own MetaTrader 5 window. No trade copier.
- Checked with MetaTrader's own compiler (0 errors) and on 2023-26 prices: 38 payouts, 114 paused days, no mistakes.

## New in v1.29 (23 Dec): closes the challenge at the target
- `InpPassPct` = the firm's profit target in %. The bot closes the trade as soon as the account reaches it, then stops trading until you load the **funded** file.
- `InpPassMinDays` = profitable days the firm wants first (Finotive and Blueberry 3, others 0).
- `InpPassCommLot` = commission per lot, round trip, if your account is charged one (0 = none). Check it on the demo.
- Values: FundingPips 12, FXIFY 5, Venus 8, Finotive 10, Blueberry Classic 10, Blueberry Flex 12, Blueberry Prime 8 (phase 2: 6), WSFunded 10 (phase 2: 5). All are already in the preset files. Challenge risk is now 1.5% at FXIFY and 2% at Finotive 1-Phase.
- These rows replace the `InpEvalRiskPct` shown for those two firms in the table below.

## WSFunded: four things
- **29 Dec:** download the funded file again. The old one paused at +5% and could have waited forever (see v1.30 above).
- **27 Dec:** the wide emergency stop of the first minute is off (`InpCatStopMult` 0), because WSFunded reads the stop as your risk (2.5% at most). There is no stop for 60 seconds, so if the PC or MT5 dies in that minute, set one by hand within 2 minutes.
- It wants 4 trading days per phase. If the bot reaches the target sooner, it stops: open one tiny trade by hand on each missing day, **with a stop loss, and hold it for more than 60 seconds** (shorter trades are banned).
- Its Ultra rules page says 4 trading days, not profitable days (checked 25 Dec). Keep `InpMaxLev` at 8 unless you choose the bigger size: it earns more, but about 1 more first year in 100 loses.

## New firms (23 Dec): FTMO Swing and BrightFunded, three files each
Both have two challenge phases, so load a new file each time you move up:
1. phase 1: `ftmo_swing_challenge` / `brightfunded_challenge` (these are for $100K; at $10K use the [table above](#other-10k-accounts-which-file-when-29-dec))
2. phase 2: `ftmo_swing_challenge_phase2` / `brightfunded_challenge_phase2`
3. funded: `ftmo_swing_funded` / `brightfunded_funded`

- FTMO: choose account type **Swing** at checkout. Risk 0.75% in the challenge ($10K files: by balance, see v1.35) and 1.125% funded, only on clean mornings; size limit 6x.
- **Buying a $10K account? Always use a file with `10k` in its name.** For a FundingPips $5K, use `fundingpips5k`. The files without a size are for $100K accounts and would trade 10 times too big. Always check that `InpAccountSize` matches your account.
- FTMO wants 4 trading days per phase. If the bot reaches the target sooner, it stops; open and close one tiny trade by hand on each missing day.
- BrightFunded: choose **MT5** (bots don't work on its DXtrade). Risk **1.95% in both challenge phases, 1.41% funded until the first payout, then 1.875%** (changed 25 Dec: download the files again), size limit 8x, 3 profitable days per phase (the bot waits for them).

## Ready-made settings files (updated 26 Dec for v1.37)
`00_JX_START_HERE/presets/` holds one MT5 settings file per firm and phase (e.g. `wsfunded_challenge.set`,
`wsfunded_funded.set`), with every input from the table below already filled in. In MT5: drag the bot onto a US100
M1 chart, Inputs tab, **Load**, pick the file. Check the symbol's contract size first (Hola: see the note in the
dashboard). If Z or another CFD bot runs on the same PC, set `InpLinkOn` = true. Regenerate with
`uv run python -m scripts.cfd_presets` after any setting change.

## Settings after CFDIMPROVE (2026-12-17; the settings files above are newer and win where they differ)
Source: `docs/PREREG_CFDIMPROVE_20261217.md` (run + Addendum A, both re-run identical); program settings from
`docs/jx_runs/cfdfirms3_choice.txt`. All OD mode, `InpF` 0.125 (Funded Squad 0.15), `InpK` 8, `InpM` 1, funded risk `InpRiskPct` 1.0 except where the table says otherwise (CFDBOOST, 18 Dec). **All accounts: `InpAnchorTrigger` true** (v1.24 default); `InpSoftStopH` 0 except FunderPro 1.5 (CFDTICK2; Finotive 1-Phase's 1.25 switched off 21 Dec). `InpLimitSec` 0 (market entry) at every firm (FunderPro's 30 switched off 21 Dec; WSFunded's and Finotive Pro's 60 switched off 21 Dec after losing on unseen 2021-23 ticks); `InpLimitAtMid` false. **21 Dec tick harness:** the bot's own code on real ticks takes the same trades, fills and exits as the backtest once the backtest uses the bot's quote rule (last tick at or before each second); the $/yr below are on that rule.
Set `InpIsFunded` = false on the challenge, true once funded. `InpMinHoldSec` = 60 only where the firm bans trades closed
inside 60 s; then the bot places no stop/target for 60 s (a broker stop at 5 x the stop distance stays on as a crash
guard, `InpCatStopMult`), and at 60 s it closes if price is past the stop or target, else places them.

| Account (100K) | InpEntryHHMM | InpEvalRiskPct | InpMinHoldSec | 2024-26 $/yr | Cash |
|---|---|---|---|---|---|
| Finotive 1-Phase Pro (**`InpMaxLev` 10, added 23 Dec; funded `InpRiskPct` 1.25**, CFDBOOST; `InpLimitSec` **0**, limit off 21 Dec) | 935 | **2.0** | 0 | 39,563 (22 Dec audit: US100 trades, 3 profitable days, 2% strike) | 10,054 |
| WSFunded Ultra 2-Phase (ONE account only: copy-trading rule; **funded `InpRiskPct` 1.25**, CFDBOOST; `InpLimitSec` **0**, limit off 21 Dec) | 935 | **2.0** | 60 | 24,509 (22 Dec: official Ultra rules, 4 days per phase, payouts 15 then every 10 days) | 7,935 |
| Finotive 1-Phase (**`InpMaxLev` 10, added 23 Dec**; `InpSoftStopH` **0**, soft stop off 21 Dec) | 935 | **2.0** (v1.29) | 0 | 23,599 (22 Dec audit) | 5,850 |
| FunderPro Classic (no Swing; funded: `InpMaxLev` 6, `InpNewsHold` true + ISM/FOMC news file; **`InpSoftStopH` 1.5**, CFDTICK2; `InpLimitSec` **0**, limit off 21 Dec) | 935 | 1.5 | 0 | **OUT 22 Dec**: $7/lot index commission (official) -> 2,616 | 6,468 |
| Hola Prime 1-Step Fly (**funded `InpRiskPct` 1.5**, CFDBOOST; $8/lot commission) | 935 | **2.0** | 0 | ~~30,762~~ don't buy: rules unreadable (22 Dec audit: ~4K/yr if 1:10 funded + 50% best day) | 12,427 |
| **FundingPips 1-Step Flex 50K: first account of the plan** (`InpAccountSize` 50000, `InpMaxLev` 20 challenge / 5 funded, **funded `InpRiskPct` 0.9** since 23 Dec, Bi-Weekly payout cycle only; file `fundingpips50k`) | 935 | 1.5 | 0 | about half the 100K row | about half |
| FXIFY Pay Later 50K (`InpAccountSize` 50000, funded `InpRiskPct` 0.5, `InpMaxLev` 4, `InpFlatHHMM` 1543; file `fxify50k`) | 935 | **1.5** (v1.29) | 0 | about a quarter of the 200K row | about a quarter |
| FXIFY Pay Later 25K and 10K, for starts below $1,000 (`InpAccountSize` 25000 / 10000, rest as the 50K; files `fxify25k`, `fxify10k`) | 935 | **1.5** | 0 | about half / a fifth of the 50K row | about half / a fifth |
| Venus 1-Step (challenge 1.0, funded 1.5 on clean mornings since 25 Dec, `InpMaxLev` 20; file `venus`) | 935 | 1.0 | 0 | 50,308 | 1,350 |
| FundingPips 1-Step Flex (`InpMaxLev` 20 challenge / 5 funded, **funded `InpRiskPct` 0.9** since 23 Dec, Bi-Weekly payout cycle only, official leverage; CFDFPLEV) | 935 | 1.5 | 0 | 26,243 (22 Dec audit) | 2,664 |
| **Blueberry Prime 2-Step 100K** (23 Dec, best at Blueberry; funded `InpRiskPct` 1.25, `InpMaxLev` 8, `InpNewsHold` **false**: trades every day; separate phase 2 file; files `blueberry_prime_*`, and `blueberry_prime50k_*` for the $50K) | 935 | **2.0** | 0 | 40,435 (average, one funded reset) | 7,308 |
| **Blueberry Flex 1-Step** (23 Dec; `InpRiskPct` 0.75, `InpMaxLev` 8, `InpNewsHold` true + `news_red_2027.csv`, both phases; never above 0.75%: the firm closes at 1% live loss) | 935 | 0.75 | 0 | 20,752-21,555 (average) | 1,500-2,700 |
| Blueberry 1-Step Classic (funded `InpRiskPct` 0.75, `InpMaxLev` 8, `InpNewsHold` true + `news_red_2027.csv`, both phases) | 935 | 0.75 | 0 | 15,030 (23 Dec, news days skipped) | 3,630 |
| FXIFY Pay Later 200K (`InpAccountSize` 200000, funded `InpRiskPct` 0.5, `InpMaxLev` 4, `InpFlatHHMM` 1543; trades every day, no news file) | 935 | **1.5** (v1.29) | 0 | 25,212 | 4,136 |
| Funded Squad 1-Step Lite (`InpF` 0.15; **funded `InpRiskPct` 0.375** because of its $3,000/day funded profit cap, CFDADDON 21 Dec; last choice) | 950 | **2.5** (CFDLEVER) | 60 | 6,418 (real cost x2, official rules) | 8,019 |

**Add-ons at checkout (CFDADDON, 21 Dec):** FunderPro 90/10 split: buy if it costs under $270 per account; WSFunded 90% split: under $235. FundingPips: keep the Bi-Weekly 80% reward cycle (On Demand 100% is worse in weak years). Funded Squad 100% split (official: 20% of the fee, ~$146): worth it if you use Funded Squad at all.

Never add size after losses: Finotive (§7.26), FunderPro and WSFunded treat it as gambling/martingale (CFDLEVER
Addendum A). With `InpLimitSec` on, the journal shows "limit placed", then "limit filled" or "limit unfilled after N s:
market".

Journal check: set `RISK` to the risk in force (e.g. 1.5 in the challenge). With the hold on, the journal shows a
"hold" row (stop/target placed, seconds held) or a "flat" row "hold end: beyond stop/target" about 60 s after each entry.
FXIFY Pro 2-Step is out (CFDRULES6: its $4,000 daily profit cap). Rule facts: `docs/NOTES_JX.md` (renders cfd68-cfd72).

**News file for Blueberry (Flex and Classic only, not Prime):** copy `mt5/news_red_2027.csv` into the terminal's `MQL5/Files`. The bot then sits out every listed day. JOLTS,
Conference Board and UMich dates are estimates: compare with a calendar's red USD events each week and add any missing line.

## Gap items closed 2026-12-18 (docs/PREREG_CFDFILLS_20261218.md)
- **FunderPro news file:** copy `mt5/news_funderpro_2027.csv` into the terminal's `MQL5/Files`, set `InpNewsFile` =
  `news_funderpro_2027.csv` and `InpNewsHold` = true on the funded account only (the challenge allows news). 32 times for
  2027 (ISM Mfg/Services 10:00, FOMC 14:00, New York time). Regenerate yearly with `scripts/news_file_2027.py`
  (update the holiday and FOMC lists from the Fed's calendar page).
- **Server clock:** `InpServerUsDst` = true for a GMT+2/+3 server that changes with US daylight saving (most);
  `InpServerEuDst` = true if it changes on the European dates instead. Check on the demo: the journal's "start" row
  shows the server offset; it must be 120 in winter and 180 in summer.
- **FundingPips bot permission:** own EA allowed only with proof of ownership. Accepted proof: the uncompiled .mq5,
  version-control history, development evidence, or explaining the logic on a call. Keep this repo's history; Jx must be
  able to explain the rule (one trade a day at 09:36 New York in the direction of the first 6 minutes (09:30 to 09:36), stop 1/8 of the
  usual daily range, target 8x, flat 15:55). Copying between your own FundingPips accounts is allowed; copying from
  outside sources, hedging, opposite-account trading, HFT and the Monthly Competition (no EAs) are not.
- **FundingPips leverage:** challenge indices 1:20; Master (funded) dynamic 1:50 down to 1:5 at 0.50 lots and above
  (our size is above that). The bot's margin check uses the broker's own leverage, so no input changes.
- **Hola Prime:** official site blocks automated reads (429). Third-party sources (FXEmpire, Forex Prop Reviews): EAs
  are a paid add-on, +20% on Fly, MT5 only, for accounts bought from 25 Sep 2026; matches the +20% priced. Malaysia
  not confirmed; check the checkout country list when buying.
- **Finotive Malaysia:** official homepage lists local bank transfer for Malaysia, so Malaysia is served.

## Earlier settings (2026-12-17 morning): steady per-account choice + never-opposite link
The $15K book is 6 accounts: FundingPips x3, Funded Squad, TFW, Goat (Finotive is priced but not in it).
Source: `docs/PREREG_CFDBEST_20261217.md` Addendum A (each account's own setting, chosen on 2016-23 by the mean of its
3 worst years; re-run identical) and `docs/PREREG_HEDGE2_20261217.md` rule C (PASS, re-run identical): $15K book +
Z on 5 LucidFlex = $122,446 / $180,274 / $191,409 a year (2016-20 / 2021-23 / 2024-26), 0 opposite overlaps.
The older single setting (09:50, K 6) is kept below the table for reference only.

### What it does (one trade a day, New York time)
1. **OD mode** (`InpMode=0`): at the close of the signal bar it compares the price with the 09:30 open. Up -> buy; down -> sell.
   **ORB mode** (`InpMode=1`): range = the 09:30 bar up to the bar before `InpEntryHHMM`; it enters at the close of the
   first bar from `InpEntryHHMM` to 11:59 whose close is above the range (buy) or below it (sell). No breakout: no trade.
2. Stop = F x the median 09:30-15:55 range of the last 20 days. Target = K x stop.
3. Size: loses `InpRiskPct`% of the account size at the stop (capped by the account's leverage / free margin).
4. Closes anything still open after the 15:55 bar.
5. Writes every decision to `MQL5/Files/opening_drive_journal.csv`. Check it with
   `JOURNAL=... MODE=OD|ORB ENTRY=... F=... K=... RISK=... uv run python -m scripts.cfd_ea_journal_check`.

### Settings per account (inputs)
| Account | InpMode | InpEntryHHMM | InpK | InpF | InpM | InpRiskPct | InpEngineId |
|---|---|---|---|---|---|---|---|
| FundingPips 1 Step Flex 100K (x3) | 0 (OD) | 935 | 8 | 0.125 | 1 | 1.0 | cfd:fundingpips1 / 2 / 3 |
| Funded Squad 1 Step Lite 100K | 0 (OD) | 950 | 8 | **0.15** (CFDCOST2) | 1 | 1.0 | cfd:fundedsquad1 |
| Finotive 2-Phase Pro 100K (optional, **not** in the $15K book) | 0 (OD) | 950 | 8 | 0.10 | 1 | 1.0 | cfd:finotive1 |
| TFW Rapid PRO 100K | 1 (ORB) | 1015 | 4 | 0.15 | 1 | 0.75 | cfd:tfw1 |
| Goat Premium 2-Step 100K | 1 (ORB) | 1015 | 3 | 0.15 | 1 | 1.0 | cfd:goat1 |

Notes from the official pages (unchanged): FundingPips: own EA allowed with proof of ownership, no VPN/VPS, copying between
your own accounts allowed, profit within 5 min of high-impact news may be deducted on Master, funded index leverage not
confirmed (1:5 cuts the book to $110,650 in 2024-26). Funded Squad: EAs allowed, 8% target, 3% daily, 7% static, on-demand
payouts. TFW: instant account, 1% max floating loss, first two payouts capped at $5K. Goat: $4,000 max daily profit on
funded, own EA only, no VPS; the smallest earner in the book (steady choice: 3-worst-year mean $2,244). Finotive:
floating-drawdown / notional / concentration limits not stated in numbers.

Other inputs: `InpAccountSize` = 100000, `InpFlatHHMM` = 1555, `InpOrbLastHHMM` = 1159, `InpMaxSpreadPts` = 6,
`InpServerUsDst` = true for GMT+2/+3 servers (check the "server offset" in the first journal line, counted from GMT: 120 in winter, 180 in US summer time). Use a different `InpMagic` per chart.

### Never-opposite link (Z at Lucid + the CFD accounts on one PC)
Lucid bans opposite positions across a trader's accounts and firms, whatever the reason. All bots on the PC share one
folder, and the rule is: **the CFD side goes first, and nothing is ever held opposite another account.**
- Every MT5 chart: `InpLinkOn` = true, `InpLinkFolder` = `lc_positions`, `InpEngineId` as in the table (unique per account).
  The folder is MT5's common folder, `%APPDATA%\MetaQuotes\Terminal\Common\Files\lc_positions`, so every terminal sees it.
- Z bridge (each Lucid account): set `BRIDGE_POSLINK_DIR` to the same folder, written out in full, e.g.
  `C:\Users\<you>\AppData\Roaming\MetaQuotes\Terminal\Common\Files\lc_positions`.
- What happens:
  1. A CFD bot does not enter if any other account holds (or has just claimed) the opposite side.
  2. Before entering it writes a claim and waits 2 s (10 s when a Z order rests on the opposite side), then re-reads.
     Two CFD claims at once: the earlier one wins.
  3. Z does not place an order opposite a CFD position/claim; it cancels its resting order when a CFD claim appears
     (and does not re-place it); if its order filled first, it publishes "open" and the CFD bot backs off.
  4. Safety net: if a CFD position opens opposite a filled Z position anyway, Z closes its own position at once.
  5. A file nobody can read means "do not enter" on both sides. Rows expire at 16:00 New York, so a crashed bot
     cannot block the next day.
- Cost (modelled in HEDGE2): ~120 Z orders cancelled a year, 2-3 CFD entries skipped for an open Z position,
  ~12 CFD entries skipped for another CFD account. Not modelled: the 2-10 s claim delay at entry, Z's ~5 s reaction time.
- Tested: `tests/test_poslink.py` (Python side). EA compiled 0 errors, 0 warnings (`docs/jx_runs/mt5_compile.txt`);
  the EA side is checked on the demo (step 1 below: run two charts on one demo with opposite settings and read both journals).

### Old single setting (reference only)
09:50 OD (09:35 for TFW), K 6 (4 TFW), F 0.125, M 1 (1.5 Goat, 09:45), risk 1% (0.75% TFW): $140,709/yr in 2024-26.

## Fast checks on the firm's own prices (an afternoon instead of weeks)
Do these in the MT5 demo terminal of the firm (FundingPips trial) or any broker with US100:
1. **Export the price history (5-10 minutes).** Copy `mt5/ExportM1.mq5` into `MQL5\Scripts`, compile it in MetaEditor
   (F7), open a US100 chart, drag the script onto it, press OK. It writes
   `%APPDATA%\MetaQuotes\Terminal\Common\Files\<SYMBOL>_m1.csv` (every 1-minute bar plus the broker's spread). Zip it and
   send it. I convert it (`scripts/mt5_m1_to_parquet.py`) and run the whole book on it (`VMODE=steady`,
   `docs/PREREG_CFDVERIFY_20261217.md` Addendum C): the answer to "does it hold on CFD prices" within the hour.
2. **Strategy Tester (about 1 hour).** View > Strategy Tester. Expert: OpeningDriveScaled; symbol US100; period M1;
   dates 2024.01.01 to today; model "Every tick based on real ticks" (or "1 minute OHLC" if the broker has no ticks);
   deposit 100000; inputs as in the table above, plus `InpServerGmtOffsetMin` = 120 (the server's winter offset; GMT+2/+3
   servers) and `InpLinkOn` = false. One run per account setting (3 settings: OD 935 K8, OD 950 K8, ORB 1015 K3/K4).
   Send the report (right-click > Report > HTML) and the journal from
   `MQL5\Tester\Agent-*\MQL5\Files\opening_drive_journal.csv`. This checks the bot itself on the broker's prices and
   fills, not only the rule.
3. Then the forward demo below can be shorter: 1 week signals only, then 1-2 weeks trading (with the link and Z's bridge
   in dry-run), mainly to check timing, restarts and the link on a live clock.

## Before any purchase (in order)
1. Free trial at FundingPips with trading on. Send Claude `FOR_CLAUDE.txt` after the first winning trade (the past-prices check passed on 28 Dec, trades 1 and 2 were checked on 30 Dec).
2. Compare the demo fills with the backtest: average slippage at entry and at the stop (the model assumes 1.5 points round trip).
3. Keep it on your own PC (no VPS at FundingPips or Goat). The PC must be on from 09:30 to 16:00 New York
   (22:30-05:00 Malaysia time from November to March, 21:30-04:00 from March to November).
4. Proof of ownership: keep `mt5/OpeningDriveScaled.mq5` and the repo history; FundingPips and Goat may ask for source code.
5. Only then buy: one FundingPips 1 Step Flex **10K with the 2% daily limit** (about $77, files `fundingpips10k_challenge_until_first_payout` / `fundingpips10k_funded`), also if you start with $1,000 or more (24 Dec). From 25K up take the 3% limit. Then one more account after each payout (plan on the dashboard).

## Early-close file (v1.23, required)
Copy `mt5/early_close_2026_27.csv` into the terminal's `MQL5/Files` and set `InpEarlyCloseFile` = `early_close_2026_27.csv`
on every chart. On those dates (US holiday sessions and half days) the bot closes at 12:55 New York instead of 15:56,
because the market stops around 13:00-13:15 and the 15:56 close would never fill (the trade would be held into the next
session). Check the dates against the holiday emails the firm sends. Verified in the MT5 harness (CFDHARNESS).
