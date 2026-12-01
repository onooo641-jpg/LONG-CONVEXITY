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
