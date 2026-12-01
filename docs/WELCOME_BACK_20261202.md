# Welcome back (work done 2026-12-01 while Jx was away)

## 1. The big result: #822 — Jx's own strategies, one per Lucid account (PASS)
- **Idea:**
  - The prop rules pay even random trades, so income grows with the number of accounts.
  - The limits are accounts failing together, the firms' caps, and the rules against shared strategies.
  - Answer: run **different strategies of your own**, one per account.
- **What passed:**
  - Five of the repo's own NQ strategies (frozen settings, not tuned) on 5 Lucid accounts, Lucid's household cap.
  - **2021–26 backtest: $12.8K/yr with $2.6K cash on hand.** Holdout 2024–26: $8.6K/yr. Every year was positive.
- **Checks it survived:**
  - A minute-by-minute replay that sees only past bars: 5 strategies 100% identical. A 6th repainted and was removed.
  - Entries 1 or 3 minutes late: no worse.
  - The live engine sends exactly the backtest's orders (test).
  - Re-runs identical.
- **Combined plans** (2021–26 backtest; CrossTrade $49/mo and TopstepX API $14.50/mo not deducted):

  | Plan | $/yr | Cash on hand |
  |---|---|---|
  | Today: 1 Topstep account, friend's bot | $6.1K | $2.1K |
  | 1 Topstep (friend) + 5 Lucid (own) | $17.6K | $2.5K |
  | **5 Topstep (friend) + 5 Lucid (own)** | **$37.2K** (holdout $35.3K) | **$5.3K** |
  | 10 accounts all on the friend's bot (only if Lucid says yes) | $60.0K | $11.0K |

- **Cash needed, by start month** (118 starts 2016–25):
  - Plan B: typical $2.5K, worst $4.1K. First-year net median $10.8K; 14% of starts lose money in year one.
  - Plan D: typical $5.0K, worst $10.1K. First-year net median $16.7K.
  - **Plan B is the first step.**
- **Honest limits:**
  - It's a backtest. The strategies themselves are worse than coin flips; the money is Lucid's rules, which can change.
  - More accounts means more recycling, which matters for Topstep's "account stacking" clause. Ask first.
  - #823 tried the same strategies at DayTraders (up to 20 accounts): FAIL. Its rules don't pay random trades. Only Lucid works.
- **Already running:**
  - A free forward log on GitHub Actions every weekday. It runs the live engine for all 6 models on real NQ data
    (`data/forward/own822_log.csv`).
  - First day (30 Nov): all models matched. Your PC's practice run and the log saw the same friend's signal.

## 2. Do these first (only you can)
1. **Send the support questions** in `docs/SUPPORT_QUESTIONS_20261201.md`, in writing.
   - Topstep's current rules ban "coordinated trading ... trade the same strategy simultaneously" with other people. **Until
     answered: only one of you two runs the friend's bot at Topstep, and nobody shares payouts.**
   - Lucid's answer decides whether its 5 accounts run your own strategies ($12.8K/yr) or the friend's ($29K/yr).
2. **Phone alerts (5 minutes):** install the free **ntfy** app, then `setx BRIDGE_NTFY_TOPIC <random topic>` on the trading
   PC. See `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.
3. **Optional:** dry-run the 5 own engines on the practice account. Start before 06:55 New York:
   `powershell -ExecutionPolicy Bypass -File scripts\own822_dryrun.ps1 -Account Sim101`
4. **Before buying anything,** check `data/radar/prop_promos.md`, updated daily. Topstep gives 20% off a first purchase with
   an affiliate code.

## 3. Also done
- **Bot safety:**
  - A restart can no longer double an entry.
  - An unknown open position blocks new entries.
  - The bot survives unexpected errors.
  - A timed-out order is never re-sent blindly.
  - Topstep re-login and safe retries.
  - Phone alerts.
  - All tested.
- **Promo watch** in the daily radar.
- **Prop search 4:** no new firm can take the friend's bot. Five ban strategies from someone else.
- **#814 / #810** (US going-private deals, on delisted prices): KILL / FAIL.
- **Near-miss scan:** 51 old ideas; none worth re-running.
- **Topstep Perps** (crypto, planned): price it the day it launches.

## 4. Still running
- **UniswapX shadow quoter (#820):** first session data around 15:40 UTC. Result: RESULT_820
- **NF40 Lighter verdict:** 2 Dec.
- **Forward logs:** #822 (daily) and #804b (SEER tender).
