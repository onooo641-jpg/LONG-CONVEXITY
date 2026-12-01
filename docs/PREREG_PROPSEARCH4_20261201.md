# PREREG prop search 4 (2026-12-01): price the bot-allowing futures prop firms never run through the corrected model

**Why.** Prop recycling is the only edge that survived every check. Each additional qualifying firm is worth roughly
$3–4K/yr of proven edge, so this is the highest expected-value use of time. These firms on the radar list
(`docs/radar/prop_firms.csv`) allow bots in some form and were never priced on the corrected (real-time loss-limit) model:
- Bulenox;
- Tradeify (conditional bots);
- Blueberry Futures;
- Goat Funded Futures;
- BluSky;
- Finotive Futures;
- Traders Launch (pre-approval);
- IQ Capital (source-code access).

Also re-checked: **The Trading Pit Futures Prime 50K**, a near-miss on the corrected model (coin flip $4,554 vs the $5,000 bar).
It is re-checked only if its current price or rules differ from the 2026-11-26 audit inputs. No re-tuning.

**Stage 0 (desk, from official pages where possible), per firm. KILL the firm if any of these fails:**
1. **Fully automated bots allowed** for this use: the friend's strategy, run by Jx, also used at other firms.
   - Conditions such as "no cross-firm use" or "own strategy only" are recorded as **conditional**, with the exact wording.
2. **Malaysia** not restricted.
3. **An execution path** the repo supports: ProjectX (Topstep-style API), or NinjaTrader through CrossTrade
   (Rithmic or Tradovate data).
4. **Rules published** in enough detail to model (prices, target, loss limit type, payout rules).

**Stage 1 (pricing): exactly the prop search 3 method.**
- `scripts.prop_search3_20261126.run_one` on the friend's NQ trades;
- the corrected real-time loss-limit model, with Lucid-style EOD drawdowns modelled as EOD;
- $900 risk on 50K;
- the coin flip through `radar_price.flip` (200 runs, seed 1);
- 2016–26.

**Bar (unchanged from search 3):** real ≥ $19,017, coin-flip median ≥ $5,000, dip ≥ −$5,794.

**Sources:** each rule is tagged official, third-party or assumed. Assumed rules get a sensitivity row; no pass rests on an
assumed rule.

```
uv run python -m scripts.prop_search4_20261201 | tee docs/jx_runs/prop_search4_20261201.txt
```

## Stage 0 result (2026-12-01): no firm reaches Stage 1

Source: full text of 171 official pages fetched by the `uprop4pages` job (`data/public/prop4_pages.json.gz`, Actions run of
2026-12-01). Quotes below are official unless marked.

| Firm | Stage 0 | Deciding wording (source) |
|---|---|---|
| Tradeify | **KILL (1)** | "using it across multiple firms is against Tradeify's policy"; sole ownership required (official, radar capture) |
| Blueberry Futures | **KILL (1)** | prohibits "Running a system obtained from a friend" (official, radar capture) |
| Finotive Futures | **KILL (1)** | bans "Coordinating trade entries... with any other person across separate accounts... shared signals" (official, radar capture) |
| Goat Funded Futures | **KILL (1)** | "your own automated strategies and EAs are allowed, as long as they reflect your own trading"; "When several unrelated traders follow the same source... every account and user involved may be suspended" (help.goatfundedfutures.com/trading-rules, updated 25 Nov 2026) |
| Traders Launch | **KILL (3)** | platforms are TradingView, Volumetrica and Quantower only: no ProjectX and no NinjaTrader, so no supported execution path (traderslaunch.com/faq) |
| IQ Capital | **KILL (1)** | bots need source-code access by the firm; the code is the friend's, not Jx's to disclose (radar capture) |
| BluSky | **unresolved** | official pages fetched carry no bot wording; a third-party page says "all trading must reflect your own independent decisions". Not priced. |
| Bulenox | **unresolved** | the FAQ question "Can I use bots, algos or trade copiers?" is present but its answer loads by script and is not in the page text. Not priced. |
| The Trading Pit Futures Prime | no re-check | rules unchanged except a new line: "Running the same strategy across more than 5 accounts can lead to upgrades being denied". The 2026-11-26 near-miss stands (qualifies only at ≥ 50% off). |

**Verdict: prop search 4 FAILS at Stage 0.** No new firm can be priced. Bulenox and BluSky need one support question each
(below). No Stage 1 run was made, so `scripts/prop_search4_20261201.py` was not written.

## Finding that matters more: Topstep's "coordinated trading" clause

Topstep's Prohibited Conduct page (help.topstep.com/en/articles/10296582, fetched 2026-12-01) prohibits:
- "**Coordinated trading** — performing trades in concert with others (including unconnected accounts or third parties) to pool
  risk, hedge aggregate positions, or **trade the same or opposite strategy simultaneously**";
- "Trading on behalf of others — including sharing incentives as part of any business arrangement";
- and adds: "Trading with friends & family is part of the Ultimate Trading Experience. Just keep it by the book — no coordinated
  group trading, no account-sharing".

Its Prohibited Trading Strategies page also lists **account stacking**: "Repeatedly trading aggressively, hitting the Maximum Loss
Limit (MLL) in one account, then switching to another account and repeating. The goal is to run high-risk attempts until a large
win occurs."

What this means (interpretation, not legal advice):
1. If Jx and the friend **both** run the bot on Topstep accounts, their accounts trade the same strategy at the same moments. That
   matches the coordinated-trading wording literally. Risk: payouts denied and accounts closed for both.
2. Jx alone running the bot at Topstep, with no payout sharing, is not covered by that clause.
3. The recycle model restarts roughly 14 evaluations a year after loss-limit hits, at $900 risk per trade against a $2,000 MLL.
   Topstep could read that pattern as account stacking. This risk was not in `docs/RESEARCH_PROP_DURABILITY_20261201.md`; it is
   now. It cannot be fixed without changing strategy parameters, which the standing rules forbid; it can only be asked about.

Other firms on the plan:
- **Lucid:** only hedging is banned, including "Hedging between different users' accounts". Same-direction trades are not
  hedging. Nothing on third-party strategies.
- **DayTraders:** "You can use AI, scripts, bots, trade copiers and a VPS, as long as you don't trade in an HFT style or trade for
  others" (updated 22 Oct 2026). It also says "One login per household".

**Safest allocation:** at most one of Jx and the friend runs the bot at Topstep. Neither shares the other's payouts.

### Addendum (same day): Lucid terms and TTP wording
- **Lucid:** lucidtrading.com returns 403 to the Actions fetch (`data/public/lucid_terms.json.gz`; not worked around). The
  help-centre pages we have carry no clause on a strategy written by another person or on matching trades across users. Only hedging
  across users is banned. Status: **not verified either way**; question 3 in `docs/SUPPORT_QUESTIONS_20261201.md` settles it.
- **The Trading Pit:** Futures Instant says "Shared or mirrored trading between different users, or copying signals from an account
  that isn't yours, is strictly prohibited". Its general terms (6.8) let it act on a suspicion of cross-account copy trading. So TTP
  carries the same risk as Topstep if Jx and the friend both trade there.

### Addendum (same day): Apex and Take Profit Trader
- **Apex Trader Funding:** up to 20 accounts; EOD drawdown since March 2026 (third-party). Its official pages return 403 to the
  Actions fetch (`data/public/apex_tpt_pages.json.gz`, 10 of 12 pages); not worked around.
  - Bot policy and Malaysia status are unverified → support question 7 (Jx reads it in a browser).
- **Take Profit Trader:** the homepage shows EOD plans with "Copy Trading Allowed"; the radar list has "banned_full_bots"
  (third-party) → support question 8.
