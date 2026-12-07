# Response to the external audit of 7 Dec 2026 (47 findings)

Each finding was checked against the code and data. Corrected figures come from the pre-registered re-run
[`PREREG_AUDITW_20261207.md`](PREREG_AUDITW_20261207.md).

**Verdict legend:**
- **Confirmed + fixed:** the code was changed and the figures re-run.
- **Confirmed, open:** true, and not fixable from here.
- **Partly right:** the finding is partly correct; the note explains which part.
- **Wrong:** the evidence contradicts it.

## Summary
- **W survives the corrections.** Every correction is applied together (C1–C5), with strict fills.

  | W, $/yr per account | Before | After correction |
  |---|---|---|
  | Lucid 2016–26 / 2024–26 | $10,815 / $15,152 | $11,408 / $14,531 |
  | Topstep 2016–26 / 2024–26 | $9,817 / $11,703 | $11,089 / $10,210 |

  - **The headline recent figures drop:** −4% on Lucid and −13% on Topstep.
  - **W vs his original at the same $1,300:** ×2.19 on Lucid and ×4.88 on Topstep (2016–26); ×1.52 and ×1.91
    (2024–26). Both clear the pre-registered +20% bar.
- **Each correction's effect on W (strict, 2016–26):**
  - The look-ahead fix (C1) changed **no W trade result**. It moved the stop on 0.3% of orders (2 of 707 in 2024–26),
    both 10:00 ET bars, and neither changed the outcome.
  - Tick rounding (C2) and direct sizing (C3): +12% on Lucid, +16% on Topstep. Almost all of it is C2. The bot buys at
    or below the gap midpoint and sells at or above it, so entries improve by up to a quarter point, and the brackets
    move with the entry. Raw trade P&L rises 11% (AUDITW-B: win rate 76.9% → 77.3%, average win $578 → $587), mostly in
    2016–23; 2024–26 rises 2%. Strict fills still require price to trade through the better entry. **Lesson:** a
    quarter-point change moved the yearly figures 10–19%, so differences under about 15% between settings are noise.
  - Costs (C4/C5): −6% on Lucid, −3% on Topstep.
- **His original suffers more from direct sizing.** At $1,300 its Topstep figure falls from $4,342 to $2,275/yr.
- **Replay gate v2** (prices compared, 60 sessions to 30 Nov): **60/60** for W and his original, before and after the
  fix.
- **The Topstep call-up costs W real money:** −10% at $40K paid, −20% at $20K, −50% in the worst case (after 3
  payouts). W stays above his original in every case.
- **Still open, needing live data, money or Jx:**
  - queue position and real fills;
  - the TopstepX stop-bracket type (new; a go-live blocker);
  - Topstep's written answer on stacking;
  - CrossTrade's renewal and its 1–2 s unprotected window;
  - only 2 forward sessions so far.
- **Files:** `jx_runs/audit_w_20261207.txt`, `jx_runs/audit_w_callup_20261207.txt`,
  `jx_runs/replay_gate_w_v2_20261207.txt` (ledger AUDITW, AUDITW-A, GATEV2).

## 1. Backtest and strategy
| # | Verdict | What we found / did |
|---|---|---|
| 1 | **Confirmed + fixed** | The stop leg included the bar opening at `confirmed_at`, which has not closed when the order is sent. It changed the stop on 2 of 707 W orders and 4 of 724 original orders in 2024–26: 10:00 ET bars, 10–36 points. Fix C1: closed bars only (`stop_leg_closed_only=True`, default). |
| 2 | **Confirmed + fixed** | Same root cause as #1. |
| 3 | **Confirmed + fixed** | W was simulated at $900 and scaled. Fix C3: each setting simulated at its own risk with floor sizing. |
| 4 | **Confirmed + fixed** | Midpoint entries off the 0.25 grid. Fix C2: entries snapped as the bot does (buy down, sell up). |
| 5 | **Confirmed + fixed** | Brackets in whole ticks from the snapped entry (C2). Orders under one tick are dropped, as the bot refuses them. |
| 6 | **Confirmed, open** | Queue position is not modelled. Proxies: strict fills (one tick through) and strict + 1 min late. Only live fills measure it. |
| 7 | **Partly right, now fixed** | A W replay gate existed (60/60, 3 Dec), but it matched on time and side only. Replay gate v2 also compares entry, stop and target: **60/60** for W and the original. |
| 8 | **Confirmed + fixed** | New `tests/test_ltf_order_lookahead.py`. Every order (original and W) must be reproduced, prices included, from bars closed at its time. It fails on the old code and passes on the fix. |

## 2. Historical performance and validation
| # | Verdict | What we found / did |
|---|---|---|
| 9 | **Confirmed, open** | The 2024–26 HOLDOUT was looked at by #868, #872 and #873. It is no longer pristine. The only clean tests left are 2010–15 (#869, never used in selection: no edge there) and the forward log. |
| 10 | **Confirmed** | W's margin over the runner-ups is small. Corrected strict 2016–26: W $11.4K / $11.1K vs #868a $10.6K / $10.7K (Lucid / Topstep); on Topstep 2024–26, #868a and #868c are slightly above W. Against his original W is far ahead (×2.2 / ×4.9). |
| 11 | **Confirmed** (already documented, #869) | 2010–15: about $0 for the original and every variant. The edge is post-2021. |
| 12 | **Confirmed, open** | No independent reproduction: the Databento files are licensed, and a re-download costs money. All figures re-run identically here. |
| 13 | **Confirmed** (documented) | The 3,000 settings in #868/#872/#873 share one history. This is why W needed the +20% bar and the robustness checks. It is still selection risk. |
| 14 | **Partly right (cosmetic)** | Row counts differ between the old README and later reports because later downloads were appended. The file in use today: 4,898,175 one-minute bars, 2010-06-07 to 2026-12-01 (`uv run python -c "from ict import data as D; b=D.load('1m'); print(len(b), b.ts.min(), b.ts.max())"`). Every corrected figure runs on this file and states its window; none depends on the old count. |
| 15 | **Wrong** | 2026-10-24 was a **Saturday**. The data has no bars that day, and the strategy trades 09:30–15:00 ET weekdays. Our own note calling it a Friday with a trade was wrong and is corrected. |
| 16 | **Confirmed, open** | No back-adjustment. The strategy is intraday (flat by 16:00), so a roll only matters on the roll day. Not quantified. |

## 3. Forward testing
| # | Verdict | What we found / did |
|---|---|---|
| 17 | **Confirmed** | 2 W sessions. Too few to judge. |
| 18 | **Confirmed + fixed** | The forward log now runs W and the other friend variants at $1,300 (new `risk` column). |
| 19 | **Confirmed, open** | The forward log uses Yahoo NQ=F (free); the history uses Databento. Yahoo keeps only about 7 days of 1-minute data, so there is no overlap to compare. On 27 Nov the CrossTrade MNQ feed vs Databento differed by 0.25–0.75 pt (XT4). |
| 20 | **Confirmed + fixed** | The repaint check now compares the whole order (time, side, entry, stop, target). |
| 21 | **Confirmed + fixed** | Forward P&L is now simulated on the order the engine sent, at the bot's snapped prices, with touch and strict columns. |
| 22 | **Confirmed, open** | Real broker fills exist only once live; the forward log is a paper measure. |
| 23 | **Partly right** | The 150-day replay (PR1) was the original only. W's replay is now v2 with prices (see #7). |

## 4. Prop-firm economics
| # | Verdict | What we found / did |
|---|---|---|
| 24 | **Confirmed** | The W comparison ran Topstep with the call-up off. Addendum A re-runs it with the call-up on ($40K, $20K, after 3 payouts): see the summary. |
| 25 | **Confirmed + fixed** | Same addendum, for W at $1,300. |
| 26 | **Confirmed, partly open** | Modelled as in #TOPSTEP_CALLUP: Live income $0, then a new Combine. Live-period eligibility details are not public (support question). |
| 27 | **Confirmed, open** | Topstep's written answer on account stacking (Q2) is still pending. Only Jx can send it. |
| 28–29 | **Partly right** | `recycle()` simulates the whole evaluation → funded → payout → reset lifecycle trade by trade, including fees, resets, DLL and payout rules. What was missing for W was direct $1,300 sizing (now C3) and the call-up (addendum A). |
| 30–31 | **Confirmed** | The $850 reserve figure and its 46% cash-runout coverage were for the original at $900. They are not a success probability and not valid for W. The corrected table reports W's cash needs. |

## 5. Fees and operating costs
| # | Verdict | What we found / did |
|---|---|---|
| 32–34 | **Confirmed + fixed** | C4: Topstep API $14.50/month, Lucid CrossTrade $49/month, charged in full to one account. |
| 35–36 | **Confirmed + fixed (assumed rate)** | C5: 1.5% of positive annual net for payout FX and transfer. The rate is an assumption, not a quote. |
| 37 | **Confirmed** | Per-user fees spread over 5 accounts would cost $9.80 per account for Lucid. The corrected table charges the full fee to one account (conservative). |

## 6. Live deployment
| # | Verdict | What we found / did |
|---|---|---|
| 38 | **Confirmed (intentional)** | The launcher runs his original at $900. Switching to W is Jx's decision, and it now also waits on the bracket check below. |
| 39 | **Confirmed** | W has not traded live. |
| 40, 43 | **Confirmed** (documented 27 Nov) | CrossTrade attaches the stop and target after the entry fills: about 1–2 s unprotected per trade. |
| 41 | **Confirmed** | Position-query resets (WinError 10054) and an exit-probe failure on 30 Nov. The bot flattens blind on failure, but this is a live risk. |
| 42 | **Confirmed** | The CrossTrade trial ended on 4 Dec. The bot now reports it as such; renewing is Jx's decision. |
| 44 | **Confirmed, open** | Outages, failed queries and late brackets are not in the backtest. |
| **new** | **Found during this check** | The TopstepX order sends `stopLossBracket.type = 1`, the code's ORDER_TYPE_LIMIT. Whether ProjectX reads this as a limit or as the bracket's order type is **unverified**: the docs host is blocked here, and no TopstepX bracket has been placed on the real server. **Go-live blocker:** place one practice-account order and confirm that the stop rests as a stop. Now one command on Jx's PC: `scripts\topstep_bracket_check.ps1 -AccountId <practice id>` (`bridge.roundtrip.topstepx_bracket_probe`: practice accounts only, buys 1 MNQ with the bot's own payload, requires a stop-type order ~20 pts below the fill, then flattens). If it fails, `-StopType 4` re-tests with a Stop bracket; `TOPSTEPX_STOP_BRACKET_TYPE=4` then makes the bot send it. It cannot run from the cloud: Topstep requires API bots on the trader's own device. |

## 7. Tests
| # | Verdict | What we found / did |
|---|---|---|
| 45 | **Partly right** | `--skip-strategy` belongs to `scripts/jx_checks.py` (a figures check), not to the test suite. `uv run pytest -q` runs every test, strategy tests included, and passes. |
| 46–47 | **Partly fixed** | New strategy-level look-ahead test (#8), replay gate v2 with prices (#7), forward log on the sent order (#21). A live broker-vs-backtest comparison needs live fills. |
