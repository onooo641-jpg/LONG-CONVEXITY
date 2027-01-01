"""Rules register: every rule category, per product the plan depends on, with its official source and status.

Lesson of 2026-12-01/02: results kept reversing because a firm rule had not been read (Lucid 40% / scaling plan / move to
live; DayTraders activity; FFN activation / inactivity / news; TTP cap; Topstep account stacking; TTP one account per IP).
From now on a product counts in a plan only when every category below is filled from the firm's own pages
(`scripts/rule_gate.py` fails otherwise).

Status values:
  "modelled"  the rule is in the backtest (name the field/test);
  "ok"        read and does not affect this use (say why);
  "risk"      read, and it may block or change this use: needs the firm's written answer (name the support question);
  "unknown"   not found on the firm's pages yet: the product cannot count in a plan.
"""
from __future__ import annotations

CATEGORIES = (
    "malaysia_access", "bots_own_strategy", "coordination_other_people", "hedging_cross_account_firm_user",
    "account_caps", "purchase_limits_availability", "fees_price_reset_activation", "commission",
    "eval_target_drawdown", "eval_consistency_min_days_time_limit", "daily_loss_limit", "funded_drawdown_lock",
    "payout_rules", "scaling_plan_contract_caps", "move_to_live_or_callup", "activity_inactivity",
    "trading_hours_flat", "news_rules", "hold_time_microscalping_hft", "copy_trading_limits", "device_ip_vps",
    "stacking_gambling_rolling",
)

LUCID = "support.lucidtrading.com/en/articles/"
TTP = "support.thetradingpit.com/en/articles/"
TS = "help.topstep.com/en/articles/"
DT = "daytraders.com/help/articles/"
FIN = "help.finotivefutures.com/en/articles/"
IQ = "iqcapital.io/"

REGISTER: dict[str, dict[str, tuple[str, str, str]]] = {
    # ------------------------------------------------------------------ LucidFlex 50K, Jx's own streams (#829)
    "LucidFlex 50K (own streams #829)": {
        "malaysia_access": ("ok", LUCID + "11404636", "Malaysia not on the restricted list (PROP_VERIFY 2026-11-22)."),
        "bots_own_strategy": ("ok", LUCID + "11404728", "'Automated trading systems and trade copiers are permitted'."),
        "coordination_other_people": ("ok", LUCID + "11404734", "Own strategy; no shared-strategy clause found."),
        "hedging_cross_account_firm_user": ("risk", LUCID + "11404734",
            "Bans hedging across own accounts (anti-hedge filter, modelled) AND between users/firms: NY streams are opposite "
            "the friend's trades 31-38% of the time (#845). Support Q17."),
        "account_caps": ("modelled", LUCID + "11404617", "5 funded per household across products; 10 evals; 5 live."),
        "purchase_limits_availability": ("ok", LUCID + "12945790", "On sale continuously."),
        "fees_price_reset_activation": ("risk", LUCID + "11404620",
            "Modelled at $80.50 / reset $80 (Jx's checkout 2026-11; reconfirmed by Jx screenshot 2026-12-10: list $115, "
            "$80.50 with coupon, reset $80, DLL $1,200 on, consistency 40%). At $115: $11.6K touch / $10.5K through (#843 D)."),
        "commission": ("modelled", LUCID + "11508978", "MNQ/MES $0.50 per side (#850)."),
        "eval_target_drawdown": ("modelled", LUCID + "12945815", "$3,000 target, $2,000 EOD (close-only), lock +$100."),
        "eval_consistency_min_days_time_limit": ("modelled", LUCID + "12945805", "40%; no time limit; never binds (#851)."),
        "daily_loss_limit": ("modelled", LUCID + "12945790", "DLL ON $1,200 soft: per-trade cap."),
        "funded_drawdown_lock": ("modelled", LUCID + "12945815", "EOD, locks at +$100; payout locks it (payout_locks_mll)."),
        "payout_rules": ("modelled", LUCID + "12945796", "5 days >= $150, 50% up to $2,000, min $500, 90%, 5 payouts."),
        "scaling_plan_contract_caps": ("modelled", LUCID + "12945808", "Funded 20/30/40 micros (#842 funded_ladder)."),
        "move_to_live_or_callup": ("risk", LUCID + "16558826", "Payout 5 -> all live, sim closed (#843, modelled). Risk: "
                                   "'Traders who repeatedly blow live accounts ... may be subject to longer cooldowns' "
                                   "(and legacy LucidMaxx eval pricing tiers rise); own streams' live accounts do blow. Q16."),
        "activity_inactivity": ("modelled", LUCID + "11404632", "30 days without a trade deletes (#848; bot alert)."),
        "trading_hours_flat": ("ok", LUCID + "11404729", "Flat by 4:45 PM ET; streams flat by 3:55 PM."),
        "news_rules": ("ok", LUCID + "11404728", "News allowed on Flex."),
        "hold_time_microscalping_hft": ("ok", LUCID + "11404742", "Flag only if >50% of profit from trades <= 5 s."),
        "copy_trading_limits": ("ok", LUCID + "11404728", "Trade copiers permitted; streams differ per account anyway."),
        "device_ip_vps": ("ok", LUCID + "11404728", "No device/IP/VPS restriction found on Lucid's pages."),
        "stacking_gambling_rolling": ("ok", LUCID + "11404728", "No stacking/rolling clause found; fixed $900 risk."),
    },
    # ------------------------------------------------------------------ TTP Futures Prime 50K, own streams (#837)
    "TTP Futures Prime 50K (own streams #837)": {
        "malaysia_access": ("risk", TTP + "835065", "Malaysia not on TTP's own restricted or futures-unsupported lists. "
                            "SC Malaysia Investor Alert List since 2025-12-06; Malaysian ISPs block the site. Jx 2026-12-09 "
                            "accepts that risk and reaches it by changing DNS (his decision; TTP's 835070 also permits VPN). "
                            "Jx confirms Futures Prime is purchasable at checkout."),
        "bots_own_strategy": ("ok", TTP + "836071", "Automation allowed; HFT/grid/martingale prohibited."),
        "coordination_other_people": ("ok", TTP + "835070", "Own strategy."),
        "hedging_cross_account_firm_user": ("risk", TTP + "836071",
            "Cross-account hedging prohibited; same NY-vs-friend question as Lucid (Q17 to TTP)."),
        "account_caps": ("modelled", TTP + "836071", "Unlimited Challenge purchases; max 5 active Earning accounts (2026-12-09). "
            "Re-read 2026-12-09 (Addendum A): the same page lets you copy 'across up to 5 of your own' accounts, so 5 is priced as allowed."),
        "purchase_limits_availability": ("ok", TTP + "836068", "On sale continuously."),
        "fees_price_reset_activation": ("modelled", "thetradingpit.com/futures", "$99, reset $79, activation $0 (promo)."),
        "commission": ("risk", TTP + "836080", "Not published; robust up to $2.00/micro (#837 D). Q15. Third-party (Google AI summary Jx "
                     "pasted 2026-12-02): $0.62/side all-in MNQ ($1.24 round turn), inside the robust range."),
        "eval_target_drawdown": ("modelled", TTP + "836071", "$3,000, $2,000 EOD on closed balance, 30-day challenge."),
        "eval_consistency_min_days_time_limit": ("modelled", TTP + "836071", "40% raises target; 3 trading days; 30 days."),
        "daily_loss_limit": ("ok", TTP + "836071", "Daily pause $1,000 (auto-close for the day); trades risk $900."),
        "funded_drawdown_lock": ("modelled", TTP + "836071", "Trailing to static at start balance."),
        "payout_rules": ("modelled", TTP + "836079", "5 days >= $150 first, 50% of buffer, cap $2,000 (from 2 Dec), "
                         "every 7 days (#837 B/C)."),
        "scaling_plan_contract_caps": ("ok", TTP + "836071", "5/50; fewer contracts at lower balance (streams use <= 22)."),
        "move_to_live_or_callup": ("risk", TTP + "836071", "No live-transition or forced call-up rule in the Futures Prime rules, "
            "rewards or how-it-works articles (2026-12-09); none modelled."),
        "activity_inactivity": ("modelled", TTP + "836071", "21 days hard breach (#848; bot alert)."),
        "trading_hours_flat": ("risk", TTP + "836071", "Force-close 14:55 CT; 'no overnight' wording vs ASIA stream (Q11)."),
        "news_rules": ("ok", TTP + "836071", "News trading allowed on Futures Prime."),
        "hold_time_microscalping_hft": ("ok", TTP + "836071", "Micro-scalping prohibited; streams hold minutes."),
        "copy_trading_limits": ("ok", "PROP_VERIFY", "Copying only across up to 5 own accounts; streams differ."),
        "device_ip_vps": ("risk", TTP + "835070",
            "'One Account Per IP / Network - accessing multiple accounts from the same IP address or network is not "
            "allowed.' Policy purpose: 'prevent shared or coordinated activity'; 836071 allows 5 own Earning accounts and copying "
            "across up to 5 of your own. Read as one client per IP: 5 own accounts priced as allowed, risk kept (TTPREOPEN A)."),
        "stacking_gambling_rolling": ("ok", TTP + "836071", "Account rolling = all-in then minimal trades; fixed $900 risk."),
    },
    # ------------------------------------------------------------------ Topstep $3K Challenge, own streams (#853)
    "Topstep $3K Challenge (own streams #853)": {
        "malaysia_access": ("ok", TS + "8284116", "New traders in Malaysia may still buy Challenges (up to 5 of each type a month since 15 Dec 2026)."),
        "bots_own_strategy": ("ok", TS + "10305426", "Bots via TopstepX API from own device; no 'unfair technology'."),
        "coordination_other_people": ("risk", TS + "10296582", "Bans trading the same/opposite strategy with others; "
                                      "NY streams vs the friend (Q1/Q17 to Topstep)."),
        "hedging_cross_account_firm_user": ("risk", TS + "10296582", "As above."),
        "account_caps": ("ok", TS + "15520357", "Unlimited in the Challenge Round; 5 in the Payout Round."),
        "purchase_limits_availability": ("risk", TS + "15520357", "Limited drops, first come first served; each drop's "
                                         "parameters differ ($1.5K/$6K: 5 per trader ever)."),
        "fees_price_reset_activation": ("modelled", TS + "15520357", "$49 per attempt, no resets, free activation."),
        "commission": ("ok", TS + "8284213", "Topstep commissions as modelled ($1.24/micro all-in)."),
        "eval_target_drawdown": ("modelled", TS + "15520357", "+$3,000 per round, static -$1,000 on open P&L."),
        "eval_consistency_min_days_time_limit": ("ok", TS + "15520357", "No consistency or minimum days. Lifespan not "
                                                 "stated for the $3K; judged under the strictest seen (90 days, other "
                                                 "Challenges): attempts last ~8 trades (~2 weeks)."),
        "daily_loss_limit": ("ok", TS + "15520357", "None."),
        "funded_drawdown_lock": ("ok", TS + "15520357", "No funded phase: fixed $3,000 payout, account closes."),
        "payout_rules": ("modelled", TS + "15520357", "Fixed $3,000 after round 2, no split."),
        "scaling_plan_contract_caps": ("modelled", TS + "15520357", "10 micros / 1 mini."),
        "move_to_live_or_callup": ("ok", TS + "15520357", "Account closes after the payout."),
        "activity_inactivity": ("ok", TS + "15520357", "Not stated for the $3K; judged under 30 days (other Challenges): "
                                "NY streams' longest gap since 2021 is 21 days; ES LONDON (41 days) is excluded."),
        "trading_hours_flat": ("ok", TS + "10490293", "Topstep flat 3:10 PM CT; streams flat 3:55 PM ET."),
        "news_rules": ("risk", TS + "10305426", "'Trading your full Maximum Position Size directly into a scheduled major "
                       "news event' is prohibited; 10 micros is the Challenge maximum and NY trades can be open at news."),
        "hold_time_microscalping_hft": ("ok", TS + "10305426", "SIM-fill abuse rules target seconds-long scalping."),
        "copy_trading_limits": ("ok", TS + "10296582", "Own accounts."),
        "device_ip_vps": ("ok", TS + "8284116", "Own device required for API bots; Jx's PC. 5 Dec 2026: one API market-data "
                                                "stream per user (bridge uses REST bars); a 2nd device pauses data, does not log out."),
        "stacking_gambling_rolling": ("risk", TS + "10305426",
            "'Account Stacking: repeatedly trading aggressively, hitting the MLL in one account, then switching to another "
            "account and repeating ... run high-risk attempts until a large win occurs.' #853 risks ~70% of the floor per "
            "trade and 95% of attempts bust: needs Topstep's written OK (Q2 extended)."),
    },
    # ------------------------------------------------------------------ Topstep 50K Consistency, the friend's strategy
    "Topstep 50K Consistency (friend's strategy)": {
        "malaysia_access": ("risk", TS + "8284116", "Since 15 Dec 2026 new traders in Malaysia can buy Challenges only, no Trading Combine; traders active before that are not affected."),
        "bots_own_strategy": ("ok", TS + "10305426", "API bots from own device allowed."),
        "coordination_other_people": ("risk", TS + "10296582", "'Trade the same or opposite strategy simultaneously' with "
                                      "others is coordinated trading. Jx (2026-12-09): the friend will not trade until 2028, so no simultaneous "
                                      "trading by him (Jx's statement, not verifiable; re-check if he resumes). Still risk: the "
                                      "code is someone else's (Q1 not asked)."),
        "hedging_cross_account_firm_user": ("modelled", TS + "10296582", "Anti-hedge filter across Jx's accounts (PL4)."),
        "account_caps": ("modelled", TS + "8284217", "5 active XFAs; passed Combines wait (#840)."),
        "purchase_limits_availability": ("ok", TS + "14289835", "Combines on sale continuously."),
        "fees_price_reset_activation": ("modelled", TS + "14289835", "$49/mo, reset $49, activation $149."),
        "commission": ("modelled", TS + "8284213", "MNQ $1.22-1.24 all-in."),
        "eval_target_drawdown": ("modelled", TS + "8284204", "$3,000; $2,000 EOD trailing; real-time on open P&L."),
        "eval_consistency_min_days_time_limit": ("modelled", TS + "8284197", "55% best day raises the target."),
        "daily_loss_limit": ("ok", TS + "10490293", "Optional DLL; not chosen in the model."),
        "funded_drawdown_lock": ("modelled", TS + "8284204", "Locks at $0; first payout locks it."),
        "payout_rules": ("modelled", TS + "8284233", "Consistency path: 3 days, 40%, 50% up to $3,000, 90/10."),
        "scaling_plan_contract_caps": ("modelled", TS + "8284223", "XFA scaling plan 20/30/50 micros."),
        "move_to_live_or_callup": ("risk", TS + "13747178", "Call-up closes all XFAs; while in a Live Funded Account no "
                                   "XFA can be activated (18515544, 2026-12-02 change; 10657969). Not in plan figures "
                                   "(sensitivity: docs/PREREG_TOPSTEP_CALLUP_20261129.md: keeps 48-100%)."),
        "activity_inactivity": ("ok", TS + "8284215", "XFA closes after 30 days without trading; the friend's longest "
                                "gap 2021-26 is 8 days."),
        "trading_hours_flat": ("ok", TS + "10490293", "Day ends 3:10 PM CT; the friend's model is flat by 3:30 PM ET."),
        "news_rules": ("risk", TS + "10305426", "No full-size entries directly into major news. Measured 2021-26: only "
                       "~2/yr friend trades open across 10:00 ET and ~2/yr across 14:00 at >= 20 micros (any day, not "
                       "only news days). Small; mitigated: the bot skips entries 5 min before to 1 min after FOMC decisions and "
                       "minutes (bridge/news.py, BRIDGE_NEWS_FILE; tested)."),
        "hold_time_microscalping_hft": ("ok", TS + "10305426", "Minutes-long trades."),
        "copy_trading_limits": ("ok", TS + "10296582", "Own accounts only."),
        "device_ip_vps": ("ok", TS + "8284116", "Own device for API bots."),
        "stacking_gambling_rolling": ("risk", TS + "10305426", "Account Stacking clause; recycling after busts (Q2)."),
    },
    # ------------------------------------------------------------------ Topstep 50K Consistency, Jx's own Asia/London streams (#885)
    "Topstep 50K Consistency (own Asia/London streams #885)": {
        "malaysia_access": ("risk", TS + "8284116", "Since 15 Dec 2026 new traders in Malaysia can buy Challenges only, no Trading Combine; traders active before that are not affected."),
        "bots_own_strategy": ("ok", TS + "11187768", "API bots (own or third-party) from own device allowed."),
        "coordination_other_people": ("ok", TS + "10296582", "Jx's own session strategies, Asia/London only; the friend's "
                                      "bot trades NY hours (entries to 15:30, flat 16:00 ET), so no same/opposite trades "
                                      "with him (#885 measures it)."),
        "hedging_cross_account_firm_user": ("modelled", TS + "10296582", "no_cross_hedge across all of Jx's accounts."),
        "account_caps": ("modelled", TS + "8284217", "5 active XFAs; passed Combines wait."),
        "purchase_limits_availability": ("ok", TS + "14289835", "Combines on sale continuously (50% off to 31 Dec 2026)."),
        "fees_price_reset_activation": ("modelled", TS + "14289835", "$49/mo, reset $49, activation $149; API $14.50/mo."),
        "commission": ("modelled", TS + "8284213", "Micros $1.22-1.24 all-in."),
        "eval_target_drawdown": ("modelled", TS + "8284204", "$3,000; $2,000 EOD trailing; real-time on open P&L."),
        "eval_consistency_min_days_time_limit": ("modelled", TS + "8284197", "55% best day raises the target."),
        "daily_loss_limit": ("ok", TS + "10490293", "Optional DLL; not chosen in the model."),
        "funded_drawdown_lock": ("modelled", TS + "8284204", "Locks at $0; first payout locks it."),
        "payout_rules": ("modelled", TS + "8284233", "Consistency path: 3 days, 40%, 50% up to $3,000, 90/10."),
        "scaling_plan_contract_caps": ("modelled", TS + "8284223", "XFA scaling plan 20/30/50 micros."),
        "move_to_live_or_callup": ("risk", TS + "13747178", "Call-up closes all XFAs (not in plan figures; sensitivity "
                                   "docs/PREREG_TOPSTEP_CALLUP_20261129.md)."),
        "activity_inactivity": ("risk", TS + "8284215", "XFA closes after 30 days without trading; #885 prints each "
                                "selected stream's longest gap."),
        "trading_hours_flat": ("ok", TS + "10490293", "Day ends 3:10 PM CT; Asia flat 01:30 ET, London flat 08:30 ET."),
        "news_rules": ("risk", TS + "10305426", "No full-size entries directly into major news: London streams are flat at "
                       "08:30 ET, the time of CPI/NFP releases (entries end 05:30 ET, so no entries into news)."),
        "hold_time_microscalping_hft": ("ok", TS + "10305426", "Minutes-to-hours trades."),
        "copy_trading_limits": ("ok", TS + "10296582", "Own accounts only."),
        "device_ip_vps": ("ok", TS + "8284116", "Own device for API bots."),
        "stacking_gambling_rolling": ("risk", TS + "10305426", "Account Stacking clause; recycling after busts at fixed risk."),
    },
    # ------------------------------------------------------------------ Topstep 50K Consistency, Jx's own independent strategies (#888)
    "Topstep 50K Consistency (own independent strategies #888)": {
        "malaysia_access": ("risk", TS + "8284116", "Since 15 Dec 2026 new traders in Malaysia can buy Challenges only, no Trading Combine; traders active before that are not affected."),
        "bots_own_strategy": ("ok", TS + "11187768", "API bots (own or third-party) from own device allowed."),
        "coordination_other_people": ("risk", TS + "10296582", "Same/opposite strategy with others is banned; "
                                      "#888 keeps only streams below 10% same/opposite overlap with the friend (#884 bands)."),
        "hedging_cross_account_firm_user": ("modelled", TS + "10296582", "no_cross_hedge across all of Jx's accounts."),
        "account_caps": ("modelled", TS + "8284217", "5 active XFAs; passed Combines wait."),
        "purchase_limits_availability": ("ok", TS + "14289835", "Combines on sale continuously (50% off to 31 Dec 2026)."),
        "fees_price_reset_activation": ("modelled", TS + "14289835", "$49/mo, reset $49, activation $149; API $14.50/mo."),
        "commission": ("modelled", TS + "8284213", "Micros $1.22-1.24 all-in."),
        "eval_target_drawdown": ("modelled", TS + "8284204", "$3,000; $2,000 EOD trailing; real-time on open P&L."),
        "eval_consistency_min_days_time_limit": ("modelled", TS + "8284197", "55% best day raises the target."),
        "daily_loss_limit": ("ok", TS + "10490293", "Optional DLL; not chosen in the model."),
        "funded_drawdown_lock": ("modelled", TS + "8284204", "Locks at $0; first payout locks it."),
        "payout_rules": ("modelled", TS + "8284233", "Consistency path: 3 days, 40%, 50% up to $3,000, 90/10."),
        "scaling_plan_contract_caps": ("modelled", TS + "8284223", "XFA scaling plan 20/30/50 micros."),
        "move_to_live_or_callup": ("risk", TS + "13747178", "Call-up closes all XFAs (not in plan figures; sensitivity "
                                   "docs/PREREG_TOPSTEP_CALLUP_20261129.md)."),
        "activity_inactivity": ("risk", TS + "8284215", "XFA closes after 30 days without trading; #888 prints each "
                                "selected stream's longest gap."),
        "trading_hours_flat": ("ok", TS + "10490293", "Day ends 3:10 PM CT; all pool strategies are flat by then."),
        "news_rules": ("risk", TS + "10305426", "No full-size entries directly into major news; NY-hours "
                       "entries can meet 10:00 ET releases (same exposure as the friend's strategy)."),
        "hold_time_microscalping_hft": ("ok", TS + "10305426", "Minutes-to-hours trades."),
        "copy_trading_limits": ("ok", TS + "10296582", "Own accounts only."),
        "device_ip_vps": ("ok", TS + "8284116", "Own device for API bots."),
        "stacking_gambling_rolling": ("risk", TS + "10305426", "Account Stacking clause; recycling after busts at fixed risk."),
    },
    # ------------------------------------------------------------------ DayTraders EOD 50K, the friend's strategy
    "DayTraders EOD 50K (friend's strategy)": {
        "malaysia_access": ("ok", DT + "17704103", "Malaysia not on DayTraders' restricted list (PROP_VERIFY 2026-11-22)."),
        "bots_own_strategy": ("ok", DT + "17704087", "Bots, scripts, copiers across own accounts and other firms allowed; "
                              "VPS allowed; HFT banned."),
        "coordination_other_people": ("ok", DT + "17704087", "Only 'trading for other people / copying into accounts that "
                                      "aren't yours' is banned; no same-strategy clause (unlike Topstep)."),
        "hedging_cross_account_firm_user": ("modelled", DT + "17704076", "No opposite positions across own accounts or "
                                            "coordinated with others; the friend's copies trade the same direction."),
        "account_caps": ("modelled", DT + "17704126", "5 EOD Pro within 15 simulated funded; one login per household."),
        "purchase_limits_availability": ("ok", DT + "17704126", "Evaluations unlimited."),
        "fees_price_reset_activation": ("risk", DT + "17704104", "Price not on help pages: $99 sens / $105 Jx checkout "
                                        "(PJ1); no resets (rebuy); $5 activation; Pro Monthly rebills $5 (1-day rule)."),
        "commission": ("modelled", DT + "17704134", "MNQ/MES $1.02 round turn (model $1.24: conservative; #857 uses $1.02)."),
        "eval_target_drawdown": ("modelled", DT + "17684746", "$3,000; $2,000 EOD trailing, breach intraday."),
        "eval_consistency_min_days_time_limit": ("modelled", DT + "17684741", "50%; 2 QDays; no time limit."),
        "daily_loss_limit": ("modelled", DT + "17684742", "$1,250 soft pause: per-trade cap."),
        "funded_drawdown_lock": ("modelled", DT + "17684746", "Stops at starting balance."),
        "payout_rules": ("modelled", DT + "17684739", "8 QDays >= $200, 30% per cycle, balance >= $52,600, $52,000 kept, "
                         "max $2,000, 100% split."),
        "scaling_plan_contract_caps": ("modelled", DT + "17704092", "10 minis / 100 micros, no scaling."),
        "move_to_live_or_callup": ("risk", DT + "17697925", "Discretionary (~1% of traders); sim accounts close."),
        "activity_inactivity": ("modelled", DT + "17704072", "Lifetime 4 / Monthly 1 qualifying days per 30 (#847)."),
        "trading_hours_flat": ("ok", DT + "17704089", "Overnight allowed; the friend's model is flat by 3:30 PM ET."),
        "news_rules": ("ok", DT + "17704089", "No news restriction found on DayTraders' pages."),
        "hold_time_microscalping_hft": ("ok", DT + "17704074", "HFT only (milliseconds, order spam)."),
        "copy_trading_limits": ("ok", DT + "17704087", "Copiers across own accounts allowed."),
        "device_ip_vps": ("ok", DT + "17704093", "One login per household; VPN/VPS allowed."),
        "stacking_gambling_rolling": ("ok", DT + "17704085", "Martingale banned; fixed $900 risk."),
    },
}

# The friend's strategy on LucidFlex: same firm rules as the own-stream entry, except where noted.
REGISTER["LucidFlex 50K (friend's strategy)"] = {
    **REGISTER["LucidFlex 50K (own streams #829)"],
    "coordination_other_people": ("risk", LUCID + "11404734", "No same-strategy clause found, but the code is the friend's "
                                  "(Jx, 2026-12-02: the friend does not trade it himself); Lucid Q3 ('may I run a strategy someone else wrote')."),
    "hedging_cross_account_firm_user": ("modelled", LUCID + "11404734", "Copies trade the same direction; anti-hedge with "
                                        "any own streams (PL4 method)."),
    "scaling_plan_contract_caps": ("modelled", LUCID + "12945808", "Binding for the friend (tight stops): #842 cut it 8-9%."),
    "move_to_live_or_callup": ("modelled", LUCID + "16558826", "Move to live raises it (+17%, #843 addendum A); live "
                               "repeat-blow cooldown risk as for own streams (Q16)."),
    "activity_inactivity": ("ok", LUCID + "11404632", "30 days; the friend's longest gap since 2021 is 8 days."),
    "fees_price_reset_activation": ("risk", LUCID + "11404620", "Modelled at $80.50 / $80 (Jx's checkout; may be promo)."),
}

# LucidPro 50K, the friend's strategy (Z), one account (PROLUCID, 2026-12-11). Pages: support.lucidtrading.com articles
# 12890029 evaluation, 12890069 funded, 12890092 payouts, 12890109 consistency, 12890122 DLL, 12890136 drawdown,
# 16226068 customization, 16558826 live structure ("applies to Flex, Pro, and Direct"), 11404728 other activities (news).
REGISTER["LucidPro 50K (friend's strategy)"] = {
    **REGISTER["LucidFlex 50K (friend's strategy)"],
    "fees_price_reset_activation": ("risk", LUCID + "16226068", "$126 DLL-on (Jx's checkout screenshot 2026-12-10, may be a "
                                    "coupon price); reset price not shown: assumed = $126; $180 list as sensitivity. No "
                                    "activation fee (12890029)."),
    "eval_target_drawdown": ("modelled", LUCID + "12890029", "$3,000 target, $2,000 EOD (12890136), 40 micros, no time limit."),
    "eval_consistency_min_days_time_limit": ("modelled", LUCID + "12890109", "No evaluation consistency ('applies only during "
                                             "the funded account stage'); can pass in one day."),
    "daily_loss_limit": ("modelled", LUCID + "12890122", "DLL ON $1,200 soft: per-trade cap. Funded DLL becomes 60% of peak "
                         "EOD profit above $52,100 (only larger): the fixed $1,200 cap is conservative."),
    "funded_drawdown_lock": ("modelled", LUCID + "12890136", "EOD $2,000, locks at $50,100 once above $52,100."),
    "payout_rules": ("modelled", LUCID + "12890092", "Per cycle: profit >= $500, best day <= 40% of cycle profit, payout only "
                     "above $52,100 buffer, min $500, max $2,000 first then $2,500, 90%. Payout 5 -> live (16558826)."),
    "scaling_plan_contract_caps": ("modelled", LUCID + "12890069", "No scaling plan: 40 micros from day one."),
    "move_to_live_or_callup": ("modelled", LUCID + "16558826", "Same live structure as Flex ('applies to Flex, Pro, and "
                               "Direct'); repeat-blow cooldown risk as Flex (Q16)."),
    "news_rules": ("ok", LUCID + "11404728", "'Allowed on Flex, Pro and Direct'."),
}


# LucidDaily 50K for Z (DAILYZ, 2026-12-11). Pages: rendered snapshots data/radar/snapshots/lucid_help__5fcb389f*.
LD = LUCID
REGISTER["LucidDaily 50K (friend's strategy)"] = {
    **REGISTER["LucidFlex 50K (friend's strategy)"],
    "fees_price_reset_activation": ("risk", LD + "16033858", "Price set by checkout options (DLL on/off, EOD/intraday). Last "
                                    "seen $85.40 (EOD eval, intraday funded) and $165.20 (EOD eval + EOD funded), Nov 2026 "
                                    "(docs/AUDIT_PRE_LIVE_20261126.md); priced at both and +50%. Reset = price."),
    "eval_target_drawdown": ("modelled", LD + "15996664", "$3,000 target, $2,000 MLL, 40 micros; EOD evaluation drawdown "
                             "(16033858: unrealized P&L does not count)."),
    "eval_consistency_min_days_time_limit": ("modelled", LD + "16033858", "40% standard (15998336 says 50%; 40% is the "
                                             "stricter reading, used)."),
    "daily_loss_limit": ("modelled", LD + "16085900", "DLL ON: fixed $1,200 both phases (per-trade cap). DLL OFF: none "
                         "(required for EOD funded, option 4)."),
    "funded_drawdown_lock": ("modelled", LD + "15998425", "$2,000; intraday trail (default: open P&L counts, trails the "
                             "intra-trade high) or EOD (add-on); locks at $50,100 once above $52,100."),
    "payout_rules": ("modelled", LD + "15997266", "Daily, no consistency, no winning days, no cap per request: everything "
                     "above the $52,100 buffer, min $500, positive profit since last payout, 90%. Max daily profit "
                     "$8,000 (never reached by Z)."),
    "scaling_plan_contract_caps": ("modelled", LD + "15997244", "4 minis / 40 micros, no scaling plan."),
    "move_to_live_or_callup": ("risk", LD + "16010520", "Discretionary (risk team); no fixed payout count. Modelled: stays "
                               "sim funded (no forced move). Sim profit above the buffer paid on the move, capped $15K."),
    "news_rules": ("risk", LD + "15997244", "Funded: flat from 1 min before to 1 min after high-impact USD news (hard "
                   "breach). Stage 1 ignores it (upper bound); Stage 2 must model it before any pass."),
}

# Finotive Futures 1-Step 50K, Jx's own streams (#860). Source: help centre rendered 2026-12-02
# (data/public/prop6_render.json.gz) and finotivefutures.com plan table.
REGISTER["Finotive 1-Step 50K (own streams #860)"] = {
    "malaysia_access": ("ok", FIN + "8", "Not on the simulated (Volumetrica / NinjaTrader) or the live restricted lists."),
    "bots_own_strategy": ("ok", FIN + "29", "'Trading bots and automated trading systems, including ... personal automated "
                          "strategies, are allowed' in evaluation and funded; may be asked to verify ownership."),
    "coordination_other_people": ("ok", FIN + "30", "Own strategy; copying third parties / signal services banned."),
    "hedging_cross_account_firm_user": ("risk", FIN + "51", "Opposing positions across own accounts, other traders or "
        "other prop firms banned, incl. correlated contracts. Anti-hedge filter across Jx's streams (modelled); the streams "
        "also run at Lucid in the same direction only if the filter covers both firms (bridge per-engine hedge guard)."),
    "account_caps": ("ok", FIN + "13", "Evaluations unlimited; funded capital <= $1,000,000 in total (5 x 50K is $250K)."),
    "purchase_limits_availability": ("risk", "finotivefutures.com", "$107 is a 40%-off promo (list $179); priced at both."),
    "fees_price_reset_activation": ("modelled", FIN + "35", "One-time $107 promo / $179 list; evaluation reset within 14 days "
        "at the discounted price; no activation fee; funded reset 5x fee (not used)."),
    "commission": ("unknown", FIN + "16", "No commission figure on the help centre or plan table. Support Q21."),
    "eval_target_drawdown": ("modelled", FIN + "19", "$3,000 target; $2,000 EOD trailing max drawdown, locks at start."),
    "eval_consistency_min_days_time_limit": ("ok", FIN + "19", "None in evaluation; no time limit."),
    "daily_loss_limit": ("modelled", FIN + "21", "$1,250 soft breach (positions closed for the day): per-trade cap."),
    "funded_drawdown_lock": ("modelled", FIN + "24", "Locks at the starting balance the first time profit reaches $2,000."),
    "payout_rules": ("modelled", FIN + "57", "Buffer $2,000 kept; +$500 new profit per cycle; 3 days >= $125; 40% "
        "consistency per cycle; min $500; caps $2,000 first / $2,500 later (modelled $2,000 all: conservative); 90%."),
    "scaling_plan_contract_caps": ("modelled", FIN + "19", "4 minis / 40 micros; no funded scaling plan."),
    "move_to_live_or_callup": ("modelled", FIN + "62", "Live review after payout 5 (discretionary): modelled as the account "
        "finishing after 5 payouts; live account and bonus ignored (conservative)."),
    "activity_inactivity": ("modelled", FIN + "16", "Account ends after 15 straight calendar days without trading."),
    "trading_hours_flat": ("ok", FIN + "50", "Auto-flat 15:55 CT; the streams are intraday."),
    "news_rules": ("risk", FIN + "28", "Funded: no orders 2 min either side of high-impact news; profit inside the window "
        "removed. Bot blackout now reads all high-impact USD releases (bridge/news.py + fetch job unewscal, daily with the "
        "radar); set BRIDGE_NEWS_BEFORE_MIN/AFTER_MIN=3/3. Resting stop/target orders can still trigger inside the window "
        "(profit there is removed). Not modelled."),
    "hold_time_microscalping_hft": ("ok", FIN + "55", "<= 50% of profit from trades under 30 s; ORB trades hold minutes."),
    "copy_trading_limits": ("ok", FIN + "30", "Copying between accounts Jx solely owns is allowed, incl. other prop firms."),
    "device_ip_vps": ("ok", FIN + "56", "No device sharing between traders; avoid VPN/IP changes."),
    "stacking_gambling_rolling": ("risk", FIN + "56", "'Gambling Behaviour and Account Rolling: ... repeatedly purchasing "
        "evaluation accounts with aggressive exposure in the expectation that one will eventually produce a payout' goes "
        "to manual review. The recycle model re-buys after breaches at fixed 1.25R. Support Q22."),
}


# IQ Capital Futures Flex 50K, Jx's own streams (#860). Sources: iqcapital.io pages and the product data embedded in
# iqcapital.io/futures, rendered 2026-12-02 (data/public/prop6_render.json.gz, keys '#raw').
REGISTER["IQ Capital Flex 50K (own streams #860)"] = {
    "malaysia_access": ("ok", IQ + "countries", "Malaysia listed by name under 'Accepted Jurisdictions'."),
    "bots_own_strategy": ("ok", IQ + "terms-of-use", "7.8 'Fully automated bots and EAs may only be used if you own them'; "
                          "source code on request within 5 business days (Jx owns #829)."),
    "coordination_other_people": ("ok", IQ + "terms-of-use", "Own strategy; cross-user copying/signals/group trading banned."),
    "hedging_cross_account_firm_user": ("risk", IQ + "terms-of-use", "Bans 'hedging or opposite positions across your own "
        "accounts, accounts of other persons or accounts at other firms, including correlated instruments'; futures: no "
        "hedging even within one account. Anti-hedge filter across all of Jx's streams and firms required."),
    "account_caps": ("ok", IQ + "futures", "Max 5 accounts per plan (Flex); up to 10 overall."),
    "purchase_limits_availability": ("risk", IQ + "futures", "$139 is an 80%-off 'limited offer' (list $695 with DLL)."),
    "fees_price_reset_activation": ("modelled", IQ + "futures", "One-time $139 promo / $695 list; no activation, no monthly; "
        "no reset listed (a breached account is bought again)."),
    "commission": ("ok", IQ + "general-rules", "IQ support (Fin AI agent, reply pasted by Jx 2026-12-07): micros $0.75 "
        "per side, minis $2.00 per side. Firm's AI agent, not a human: confirm before money."),
    "eval_target_drawdown": ("modelled", IQ + "general-rules", "$3,000 target; $2,000 EoD trailing (close-only), locks at "
        "the start balance when profit reaches $2,000 or on a payout."),
    "eval_consistency_min_days_time_limit": ("ok", IQ + "futures", "No consistency; no time limit (durationDays null)."),
    "daily_loss_limit": ("modelled", IQ + "general-rules", "$1,300 DLL: 1st violation soft (flat for the day), 2nd hard "
        "(account closed). Modelled as a per-trade cap; the second-violation hard breach is NOT modelled (risk, see Q23)."),
    "funded_drawdown_lock": ("modelled", IQ + "general-rules", "EoD trailing $2,000, locks at start on profit $2,000 or payout."),
    "payout_rules": ("risk", IQ + "futures", "Payout after 5 profitable TRADING days >= $250 (IQ support, Fin AI agent, 2026-12-07; matches the model); max 50% of profit; caps $1,000/$1,250/$1,500/$1,750/$2,000 (modelled $1,000 all: conservative); "
        "half of each later payout from new profit; 90%. Support Q23."),
    "scaling_plan_contract_caps": ("ok", IQ + "general-rules", "IQ support (Fin AI agent, 2026-12-07): Flex 50K max 5 minis "
        "or 50 micros at once."),
    "move_to_live_or_callup": ("ok", IQ + "", "IQ Elite (top 1%) by application only; nothing forced."),
    "activity_inactivity": ("modelled", IQ + "terms-of-use", "2.12 'Accounts without trading activity for more than 8 days "
        "may be suspended or terminated': modelled as closure after 8 days without a trade."),
    "trading_hours_flat": ("ok", IQ + "terms-of-use", "7.10 flat before session end; auto-close 16:45 ET; streams intraday."),
    "news_rules": ("ok", IQ + "terms-of-use", "7.9 'News trading is permitted'."),
    "hold_time_microscalping_hft": ("ok", IQ + "terms-of-use", "7.4: >= 50% of trades and profit from holds > 15 s."),
    "copy_trading_limits": ("ok", IQ + "terms-of-use", "7.6 copying between own IQ accounts allowed."),
    "device_ip_vps": ("ok", IQ + "terms-of-use", "No VPN for dashboard/KYC; shared VPS banned; own PC fine."),
    "stacking_gambling_rolling": ("risk", IQ + "terms-of-use", "Bans 'all-or-nothing trades, gambling behaviour and account "
        "rolling'. The recycle model re-buys after breaches at fixed 1.25R. Support Q24."),
}


def status(product: str) -> dict[str, list[str]]:
    rows = REGISTER[product]
    out = {"missing": [c for c in CATEGORIES if c not in rows]}
    # "restricted" = the firm's own rule shuts Jx out (e.g. Malaysia at checkout): blocks the product like "unknown".
    # Any other status is a typo and is reported as unknown rather than dropped (2026-12-10: Goat's row vanished).
    out["bad_status"] = [c for c, v in rows.items() if v[0] not in ("unknown", "risk", "modelled", "ok", "restricted")]
    for s in ("unknown", "risk", "modelled", "ok", "restricted"):
        out[s] = [c for c, v in rows.items() if v[0] == s]
    return out


# ---------------------------------------------------------------------- #879 (2026-12-08): LucidFlex 100K / 150K
def _lucid_big(size: str, dll: str, price: str, mll: str, payout: str, scaling: str) -> dict[str, tuple[str, str, str]]:
    rows = dict(REGISTER["LucidFlex 50K (own streams #829)"])
    rows.update({
        "fees_price_reset_activation": ("risk", LUCID + "11404620", f"{price} (list x 0.70, as the 50K checkout); list "
                                        "price as sensitivity. Jx confirms at checkout."),
        "eval_target_drawdown": ("modelled", LUCID + "12945790", mll),
        "daily_loss_limit": ("risk", LUCID + "16226050", f"DLL-on configuration; amount not on the Flex pages: {dll} "
                             "assumed (LucidPro value, 12890122). Support Q26."),
        "funded_drawdown_lock": ("modelled", LUCID + "12945815", "EOD, locks at +$100; payout locks it."),
        "payout_rules": ("modelled", LUCID + "12945796", payout),
        "scaling_plan_contract_caps": ("modelled", LUCID + "12945808", scaling),
        "move_to_live_or_callup": ("risk", LUCID + "16558826", f"Payout 5 -> all live ({size} live drawdown and live "
                                   "scaling 15245873 modelled). Same cooldown risk as 50K (Q16)."),
    })
    return rows


REGISTER["LucidFlex 100K (own streams #829)"] = _lucid_big(
    "100K", "$1,800", "$195 / reset $195", "$6,000 target, $3,000 EOD, lock +$100 at +$3,100.",
    "5 days >= $200, 50% up to $2,500, min $500, 90%, 5 payouts.", "Funded 30/40/50/60 micros at <1K/<2K/<3K/3K+; eval 60.")
REGISTER["LucidFlex 150K (own streams #829)"] = _lucid_big(
    "150K", "$2,700", "$265 / reset $265", "$9,000 target, $4,500 EOD, lock +$100 at +$4,600.",
    "5 days >= $250, 50% up to $3,000, min $500, 90%, 5 payouts.",
    "Funded 40/50/60/80/100 micros at <1K/<2K/<3K/<4.5K/4.5K+; eval 100.")


# ---------------------------------------------------------------------- PROPSEARCH8 (2026-12-08): NextPropTrader 50K
NPT = "nextproptrader.com/en/faq?category="
REGISTER["NextPropTrader 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", NPT + "npt-kb-kyc", "'Is my country accepted?' whitelist lists Malaysia."),
    "bots_own_strategy": ("risk", NPT + "npt-kb-trading", "FAQ: 'Automated strategies and trading bots are permitted provided "
                          "they do not perform high-frequency trading'. Terms of Service (Aug 2025): 'Use automated trading "
                          "systems without prior approval' prohibited. Batched question: is prior approval needed?"),
    "coordination_other_people": ("ok", NPT + "npt-kb-trading", "Only account sharing is prohibited; no same-strategy or "
                                  "other-person clause on the FAQ or Terms."),
    "hedging_cross_account_firm_user": ("modelled", NPT + "npt-kb-trading", "No hedging within an account or between funded "
                                        "accounts; 5 copies trade the same direction; session set uses no_cross_hedge."),
    "account_caps": ("modelled", NPT + "npt-kb-trading", "Max 5 funded at once; evaluations unlimited."),
    "purchase_limits_availability": ("ok", NPT + "npt-kb-lifecycle", "Sizes 10K-250K; extensions any number of times."),
    "fees_price_reset_activation": ("modelled", "nextproptrader.com", "50K EUR169 / 30 days; reset EUR99 (priced as EUR169); "
                                    "funded fee EUR95 / 30 days per trader (npt-kb-funded); EUR at 1.20."),
    "commission": ("risk", "nextproptrader.com", "Not published. Assumed $1.24 per micro round turn; $1.50 information."),
    "eval_target_drawdown": ("modelled", NPT + "npt-kb-evaluation", "$3,000 target; $2,500 trailing on real-time equity incl. "
                             "open profit, stops at start balance; touching it is a breach."),
    "eval_consistency_min_days_time_limit": ("modelled", NPT + "npt-kb-evaluation", "No consistency; 5 trading days "
                                             "(combine_min_days); 30 days (combine_max_days)."),
    "daily_loss_limit": ("ok", NPT + "npt-kb-evaluation", "None beyond the trailing drawdown."),
    "funded_drawdown_lock": ("modelled", NPT + "npt-kb-funded", "Same trailing (incl. open profit), stops at start balance."),
    "payout_rules": ("modelled", NPT + "npt-kb-payouts", "Above $52,500 only; min $50; no cap; 100% split; next payout after "
                     "the previous is paid (7 days modelled); Daily Lucky Punch 20% whole history (consistency_lifetime)."),
    "scaling_plan_contract_caps": ("modelled", NPT + "npt-kb-funded", "Eval 50 micros; funded 10 micros +10 per $2,500 up to 50."),
    "move_to_live_or_callup": ("ok", NPT + "npt-kb-company", "Evaluation and funded accounts are simulated; no call-up found."),
    "activity_inactivity": ("ok", NPT + "npt-kb-funded", "No inactivity rule found; funded fee must be paid every 30 days."),
    "trading_hours_flat": ("ok", NPT + "npt-kb-trading", "Flat by 15:15 CT, no overnight/weekend; the books are intraday."),
    "news_rules": ("ok", NPT + "npt-kb-trading", "News trading permitted."),
    "hold_time_microscalping_hft": ("ok", NPT + "npt-kb-trading", "HFT prohibited; the books hold minutes to hours."),
    "copy_trading_limits": ("ok", NPT + "npt-kb-trading", "Copying between own accounts and external copiers permitted."),
    "device_ip_vps": ("risk", NPT + "npt-kb-platforms", "NinjaTrader 'not officially supported'; a multi-brokerage (Rithmic) "
                      "connection 'may exist'. Batched question. No VPS/IP rule found."),
    "stacking_gambling_rolling": ("ok", NPT + "npt-kb-funded", "Consistency rule targets 'gambling'; modelled. Fixed risk."),
}


# ---------------------------------------------------------------------- PROPSEARCH8 (2026-12-08): Bulenox 50K, own streams
BX = "bulenox.com/"
REGISTER["Bulenox 50K Momentum / Qualification (own session streams)"] = {
    "malaysia_access": ("ok", BX + "faq", "'Is my country supported?' restricted list does not include Malaysia."),
    "bots_own_strategy": ("ok", BX + "faq", "'Bots, algorithms and trade copiers are permitted ... Only user-built tools intended "
                          "solely for the account owner's personal use' (Jx's own streams; the friend's Z/W are out)."),
    "coordination_other_people": ("ok", BX + "faq", "Shared/rented/distributed automation banned; own streams only."),
    "hedging_cross_account_firm_user": ("modelled", BX + "help-center/qualification", "Balances cannot be combined; "
                                        "no_cross_hedge within the session set."),
    "account_caps": ("modelled", BX + "help-center/master", "Up to 5 Master-level accounts; one profile, one Rithmic ID."),
    "purchase_limits_availability": ("ok", BX + "accounts-pricing", "Qualification accounts unlimited."),
    "fees_price_reset_activation": ("modelled", BX + "help-center/momentum", "Momentum 50K $143 once (Master free); "
                                    "Qualification 50K $175, reset $78 (term not extended), Master activation $148."),
    "commission": ("risk", BX + "help-center/qualification", "Tradovate sheet MNQ/MES $1.88 round turn; Rithmic sheet (PDF) "
                   "not read, assumed the same."),
    "eval_target_drawdown": ("modelled", BX + "help-center/momentum", "Momentum $3,000 / $2,000; Qualification $3,000 / "
                             "$2,500; Option 1 trails incl. open profit in real time, Option 2 EOD: 'based only on your closing account balance. "
                             "Intraday fluctuations do not affect your threshold' (intraday breach not stated: close-only "
                             "priced as risk in LUCIDLIKE2 addendum C)."),
    "eval_consistency_min_days_time_limit": ("modelled", BX + "help-center/momentum", "No consistency, no minimum days; "
                                             "30-day access (combine_max_days)."),
    "daily_loss_limit": ("modelled", BX + "help-center/qualification", "Option 2 only: $1,100 (Qualification) / $1,200 "
                         "(Momentum) pause, realised + unrealised P&L; per-trade cap (addendum C: trade closed at -DLL "
                         "when its open loss reaches it)."),
    "funded_drawdown_lock": ("modelled", BX + "help-center/qualification", "Master: trails until start + $100, then fixed."),
    "payout_rules": ("modelled", BX + "help-center/master", "Momentum: 5 days >= $150, 35%/cycle, balance >= $53,000, "
                     "keep $2,000, caps 1.5/2/2.5/3K, later goal assumed $2,000. Master: 10 trading days, 40%/cycle, "
                     "keep $2,600, cap $1,500 (then < 50% of profit), weekly. 90% split."),
    "scaling_plan_contract_caps": ("modelled", BX + "help-center/momentum", "Option 1: 70 micros. Option 2: Momentum 40; "
                                   "Qualification scaling 20/40/70 at $1,500/$4,000."),
    "move_to_live_or_callup": ("risk", BX + "help-center/funded", "After 3 payouts, discretionary move to a live Funded "
                               "account (80% split, own EOD drawdown). Modelled as the Master ending, live income $0."),
    "activity_inactivity": ("ok", BX + "help-center/master", "At least one trade a week; each stream trades most weeks."),
    "trading_hours_flat": ("ok", BX + "faq", "Flat by 15:59 CT; no overnight; streams are intraday."),
    "news_rules": ("ok", BX + "faq", "News trading allowed."),
    "hold_time_microscalping_hft": ("ok", BX + "faq", "No hold-time rule found."),
    "copy_trading_limits": ("ok", BX + "faq", "Trade copiers permitted (one stream per account here)."),
    "device_ip_vps": ("risk", BX + "help-center/qualification", "+$100/month for Rithmic via third-party API or composite "
                      "software: NinjaTrader is native, CrossTrade may count; charged (conservative)."),
    "stacking_gambling_rolling": ("ok", BX + "faq", "No stacking/rolling clause found; fixed risk per stream."),
}

# Traders Launch Futures standard 80% (100K / 200K / 300K), Z, W or Jx's session streams. Official pages read 2026-12-01
# (data/public/propverify/traderslaunch.com.json: /futures/rules, /payout-rules, /pricing, /faq, /terms; "last reviewed
# 2026-07-16"). Re-opened 2026-12-09: the #821 kill was "no NinjaTrader/ProjectX"; Quantower runs automated strategies.
TL = "traderslaunch.com/"
REGISTER["Traders Launch Futures 80% 100K/200K/300K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", TL + "faq", "Restricted list (Crimea, Afghanistan, ... Yemen) does not name Malaysia."),
    "bots_own_strategy": ("risk", TL + "faq", "No explicit permission or ban; the copy limit names 'an automated strategy' "
                          "as a way of copying across up to 5 accounts, implying automation is allowed."),
    "coordination_other_people": ("risk", TL + "faq", "Bans coordinating with other traders to hedge; same strategy on > 5 "
        "accounts banned. Z/W are the friend's code; the friend does not trade now (Jx 2026-12-07)."),
    "hedging_cross_account_firm_user": ("modelled", TL + "faq", "Same/correlated-instrument hedges across own accounts "
        "banned: anti-hedge filter across the streams (no_cross_hedge); plan-level filter must cover other firms."),
    "account_caps": ("modelled", TL + "futures/rules", "Up to 5 live futures accounts (evaluations + funded combined)."),
    "purchase_limits_availability": ("ok", TL + "pricing", "List prices $159 / $299 / $599 (80%); 'Rapid Drop' promos ignored."),
    "fees_price_reset_activation": ("modelled", TL + "pricing", "One-time fee per evaluation; no reset product (a bust is a "
        "new purchase); no activation, no monthly fees."),
    "commission": ("modelled", TL + "faq", "Micros $0.87/side = $1.74 round trip; minis $4.00."),
    "eval_target_drawdown": ("modelled", TL + "pricing", "Target $2K/$4K/$6K; EOD drawdown $1K/$2K/$3K, no intraday "
        "trailing, locks at start; breach checked on open P&L (conservative)."),
    "eval_consistency_min_days_time_limit": ("modelled", TL + "faq", "Session profit cap 40% of target (positions closed, "
        "not a breach): modelled as best day <= 40% of profit to pass (conservative). No minimum days. 60-day limit "
        "(free 30-day extension above 50% of target, ignored: conservative)."),
    "daily_loss_limit": ("ok", TL + "futures/rules", "None stated."),
    "funded_drawdown_lock": ("modelled", TL + "faq", "Buffer stage: build $1K/$2K/$3K above start, then the floor locks "
        "at the starting balance permanently; payouts do not lower it."),
    "payout_rules": ("modelled", TL + "payout-rules", "Eligible above +1%; one request per 24 h per trader; no cap; no "
        "consistency; 80% split. Policy (pre-registered): withdraw everything above +1% when it is >= $500."),
    "scaling_plan_contract_caps": ("modelled", TL + "pricing", "Fixed 20 / 40 / 60 micros (2 / 4 / 6 minis)."),
    "move_to_live_or_callup": ("ok", TL + "terms", "Funding offer after evaluation is in the terms (legacy wording); no "
        "forced move found. $100K total payouts triggers a review of up to 5 business days."),
    "activity_inactivity": ("modelled", TL + "faq", "1 trade in any 7 days per account; evaluation breached, funded "
        "turned off (reactivate). Modelled as binding (no keep-alive trades)."),
    "trading_hours_flat": ("ok", TL + "pricing", "18:00-16:00 ET; streams are intraday."),
    "news_rules": ("ok", TL + "futures/rules", "No news rule; price-limit zone (within 2% of CME limit) banned, rare."),
    "hold_time_microscalping_hft": ("ok", TL + "faq", "HFT flag if > 10% of trades close within 2 s; ORB trades hold minutes."),
    "copy_trading_limits": ("ok", TL + "faq", "Same strategy on at most 5 accounts at a time."),
    "device_ip_vps": ("risk", TL + "terms", "No device/IP clause found on the pages read."),
    "stacking_gambling_rolling": ("risk", TL + "faq", "Excessive martingale-style trading may trigger review; no rolling "
        "clause found."),
}

# Funded Futures Network Standard MAX 50K (Z, W or own streams). Official rules articles (app.fundedfuturesnetwork.com/
# nexus/rules, stored data/public/propverify/*fundedfuturesnetwork*, read 2026-12-02/09). Written 2026-12-09 AFTER the
# FFN2 run 1 (gate missed; recorded in docs/PREREG_FFN2_20261209.md addendum A).
FFN = "app.fundedfuturesnetwork.com/nexus/rules/article-"
REGISTER["FFN Standard MAX 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", FFN + "12-1", "Restricted list (Afghanistan ... Yemen) does not name Malaysia."),
    "bots_own_strategy": ("risk", "fundedfuturesnetwork.com FAQ", "'Automated trading is allowed but at the discretion of "
                          "FFN'; HFT bots / exploiting the sim banned."),
    "coordination_other_people": ("risk", FFN + "7-1", "Same trades, signals or automated strategy on at most 5 accounts. Z/W "
        "are the friend's code; the friend does not trade now (Jx 2026-12-07)."),
    "hedging_cross_account_firm_user": ("risk", "fundedfuturesnetwork.com FAQ", "FAQ item 'Can I Hedge?' present, answer "
        "not in the stored text; anti-hedge across own accounts modelled; plan-level filter must cover other firms."),
    "account_caps": ("modelled", FFN + "7-1", "Max 5 sim funded accounts per user; 5 copy-traded at a time."),
    "purchase_limits_availability": ("modelled", FFN + "8-2", "List $178; promos change often (50/60/70% codes, BOGO); "
        "decision at $89 (50%), information at $178 and $71.20."),
    "fees_price_reset_activation": ("modelled", FFN + "1-3", "Reset $100; activation $120 unless a promo waives it "
        "(charged); funded reset not used."),
    "commission": ("risk", FFN + "12-1", "Product/commission table not parsed; repo default trade cost used (as #849)."),
    "eval_target_drawdown": ("modelled", FFN + "2-3", "$3,000 target; $2,000 EOD drawdown measured at 4:50 PM close."),
    "eval_consistency_min_days_time_limit": ("modelled", FFN + "2-3", "5 winning days >= $150 and 40% consistency in the "
        "evaluation (added in FFN2 addendum A); no time limit found."),
    "daily_loss_limit": ("modelled", FFN + "3-2", "$1,250 soft (session lockout): per-trade cap."),
    "funded_drawdown_lock": ("modelled", FFN + "4-2", "Buffer = EOD drawdown ($2,000); locks at buffer + $100 -> +$100."),
    "payout_rules": ("modelled", FFN + "5-2", "Buffer built, balance >= buffer + $500, 40% consistency, min $500, only profit "
        "since last payout, cap $1,000 (payouts 1-3; $1,250 later kept at $1,000), $10,000 per user per event; 80%."),
    "scaling_plan_contract_caps": ("modelled", FFN + "2-3", "4 minis / 40 micros; limit set daily (3.5)."),
    "move_to_live_or_callup": ("modelled", FFN + "4-3", "Promotion Review at the 4th payout request on one account or 10 "
        "payouts in total; ALL Sim Funded accounts close in every outcome (fixed 2026-12-09, LUCIDLIKE2 addendum B)."),
    "activity_inactivity": ("modelled", FFN + "6-5", "3 trading days with realised P&L >= $5 in every 29 days."),
    "trading_hours_flat": ("ok", FFN + "3-4", "Flat by 4:50 PM ET or the account fails; streams are intraday."),
    "news_rules": ("risk", FFN + "3-3", "Funded: flat (no positions, no orders) 1 min before to 1 min after T1 events "
        "(CPI, NFP, GDP, FOMC) or liquidation and forfeit. Bot blackout required; not modelled."),
    "hold_time_microscalping_hft": ("ok", FFN + "6-3", "Profit from trades <= 5 s ineligible if > 30% of a day's trades; "
        "streams hold minutes."),
    "copy_trading_limits": ("modelled", FFN + "7-1", "At most 5 accounts per strategy; > 5 fails all copied accounts."),
    "device_ip_vps": ("risk", FFN, "No device/IP article in the stored set."),
    "stacking_gambling_rolling": ("risk", FFN + "6-3", "No rolling clause found; risk manager may contact on rule-breaking style."),
}

# FFN STEADY 50K (LUCIDLIKE2 addendum B). Official article 2.5 (STEADY) and 4.3 (Institution), stored
# data/public/propverify/*fundedfuturesnetwork*. Written 2026-12-09 BEFORE pricing.
REGISTER["FFN STEADY 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", FFN + "12-1", "Restricted list does not name Malaysia."),
    "bots_own_strategy": ("risk", "fundedfuturesnetwork.com FAQ", "'Automated trading is allowed but at the discretion of FFN'."),
    "coordination_other_people": ("risk", FFN + "7-1", "Same automated strategy on at most 5 accounts; friend not trading."),
    "hedging_cross_account_firm_user": ("risk", "fundedfuturesnetwork.com FAQ", "As Standard MAX; plan-level anti-hedge filter."),
    "account_caps": ("modelled", FFN + "2-5", "Copy trade limit 5 accounts."),
    "purchase_limits_availability": ("modelled", FFN + "2-5", "$229 list, 'often' $114.50 (50%); decision at $114.50."),
    "fees_price_reset_activation": ("modelled", FFN + "2-5", "No activation; reset $180 ($90 at 50%); funded reset $625 not used."),
    "commission": ("risk", FFN + "12-1", "Commission table not parsed; repo default trade cost."),
    "eval_target_drawdown": ("risk", FFN + "2-5", "$3,000 target, $2,000 EOD trailing, lock start+$100. Page says both 'only the "
        "EOD trailing balance matters' and 'hit your drawdown at any point ... failed'; close-only verdict, live check info."),
    "eval_consistency_min_days_time_limit": ("modelled", FFN + "2-5", "52% consistency; >= 2 winning days >= $150."),
    "daily_loss_limit": ("modelled", FFN + "2-5", "None (eval and funded)."),
    "funded_drawdown_lock": ("modelled", FFN + "2-5", "EOD trailing $2,000, locks at start + $100."),
    "payout_rules": ("modelled", FFN + "2-5", "Buffer $2,000; every 5 winning days >= $150 (counter resets); net rule; min $500; "
        "cap $1,000 (1-3) / $1,250 (4+); 90% split; $10,000 global cap per event."),
    "scaling_plan_contract_caps": ("risk", FFN + "2-5", "Not stated for STEADY; Standard MAX 4 minis / 40 micros used."),
    "move_to_live_or_callup": ("modelled", FFN + "4-3", "Promotion Review at 4th payout request on one account or 10 in total; "
        "all Sim Funded accounts close. Verdict: account ends after 2nd payout; info: after 4th."),
    "activity_inactivity": ("modelled", FFN + "6-5", "3 trading days with realised P&L in every 29 days."),
    "trading_hours_flat": ("ok", FFN + "3-4", "Flat by 4:50 PM ET; streams are intraday."),
    "news_rules": ("risk", FFN + "3-3", "Flat 1 min around T1 events (funded); not modelled."),
    "hold_time_microscalping_hft": ("ok", FFN + "6-3", "5-second rule; streams hold minutes."),
    "copy_trading_limits": ("modelled", FFN + "2-5", "5 accounts."),
    "device_ip_vps": ("risk", FFN, "No device/IP article in the stored set."),
    "stacking_gambling_rolling": ("risk", FFN + "6-3", "No rolling clause found."),
}

# PROPSEARCH9 (2026-12-09): BluSky Launch 50K, re-opened (PROPSEARCH5 killed it on the 3-breach clause, which is an
# economic rule priced here). Official help centre help.blusky.pro, stored data/public/prop7_render*blusky*.json.gz.
BLU = "help.blusky.pro/en/articles/"
REGISTER["BluSky Launch 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", BLU + "12434004", "Country list (FCM/broker) does not name Malaysia (PROPSEARCH5)."),
    "bots_own_strategy": ("risk", BLU + "12069208", "No explicit bot permission; conduct policy bans automated software used "
                          "to unfairly influence outcomes. whichprop (third-party, 2026-12-07): 'No ban on bots'."),
    "coordination_other_people": ("risk", BLU + "12069208", "Copying other traders banned; Z/W are the friend's code (friend "
                                  "not trading, Jx 2026-12-07)."),
    "hedging_cross_account_firm_user": ("modelled", BLU + "12433943", "Long in one own account and short in another banned "
                                        "(CME 534): anti-hedge across own accounts; plan-level filter needed."),
    "account_caps": ("modelled", BLU + "12433943", "Evaluations unlimited; 3 Sim Funded at a time."),
    "purchase_limits_availability": ("modelled", "bluskytrading.com", "Launch 50K $59 per 30 days (list); Welcome26 50% off "
                                     "first Launch (not used)."),
    "fees_price_reset_activation": ("modelled", BLU + "16300846", "$59/30 days during evaluation only; renewal on a failed "
        "account includes a free reset; reset $49; $99 launch fee when passed (modelled as activation)."),
    "commission": ("risk", BLU + "16300846", "Commission not read: priced at $1.88/micro (conservative)."),
    "eval_target_drawdown": ("modelled", BLU + "16300846", "$3,000 target; $2,000 trailing (EOD), no lock stated; breach "
                             "checked on open P&L (conservative)."),
    "eval_consistency_min_days_time_limit": ("modelled", BLU + "14462222", "55% consistency in evaluation; no time limit."),
    "daily_loss_limit": ("ok", BLU + "16300846", "None in Launch evaluation or Buffer."),
    "funded_drawdown_lock": ("risk", BLU + "12434458", "Buffer Zone: $2,000 trailing, static once the +$3,000 buffer is "
        "built; Sim Funded floor level not stated: modelled as $2,000 below the $53,000 start (locks at +$1,000)."),
    "payout_rules": ("modelled", BLU + "12292284", "Withdraw above $53,000 (buffer not withdrawable), min $250, $250 new "
        "profit between requests, cap $3,000/week, 90%; 34% consistency in the Buffer (applied to every cycle: conservative)."),
    "scaling_plan_contract_caps": ("modelled", BLU + "12434458", "5 minis / 50 micros in evaluation and Sim Funded."),
    "move_to_live_or_callup": ("modelled", BLU + "17297032", "$10,000 total profit per account -> Brokerage Review: go live "
        "($0 start, Bonus Vault) or $1,000 buyout. Modelled as the account ending at ~$9,000 cash (buyout ignored)."),
    "activity_inactivity": ("risk", BLU + "17297032", "'Account activity requirements' mentioned, figure not stated."),
    "trading_hours_flat": ("ok", BLU + "16300846", "Intraday streams; no overnight holds."),
    "news_rules": ("risk", BLU + "11760172", "Brokers may cut size around news (margin); no news ban found."),
    "hold_time_microscalping_hft": ("ok", BLU + "12069208", "Latency/glitch exploitation banned; streams hold minutes."),
    "copy_trading_limits": ("ok", BLU + "12433943", "Trade copier allowed on every plan."),
    "device_ip_vps": ("ok", BLU + "12433943", "Household traders on different machines; one trader here."),
    "stacking_gambling_rolling": ("modelled", BLU + "17297032", "3+ funded breaches -> may be restricted to ONE Sim Funded "
        "account; 'creating accounts to immediately close them' may block new evaluations. Verdict priced on 1 account."),
}

# PROPSEARCH9 (2026-12-09): Boxcar Trading, new to the repo. Official pages boxcartrading.com (homepage pricing card and
# support centre), stored data/public/prop7_render_*boxcar*.json.gz. Third-party: thegodfunded.com (commission only).
BOX = "boxcartrading.com/support/"
REGISTER["Boxcar Prime 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", BOX + "country-eligibility", "Malaysia is on the supported trading-account address list."),
    "bots_own_strategy": ("ok", BOX + "automated-strategies-and-copy-trading", "'You may run automated strategies and copy "
                          "trades across your own Boxcar evaluation and simulated-funded accounts.'"),
    "coordination_other_people": ("risk", BOX + "hedging-rules", "Opposing positions with another trader's accounts banned; "
                                  "Z/W are the friend's code (friend not trading at Boxcar). No ban on using another's code found."),
    "hedging_cross_account_firm_user": ("risk", BOX + "hedging-rules", "Opposing positions in the same or correlated products "
        "across own accounts AND accounts at other firms banned: Jx's books at other firms must not be opposite (plan-level "
        "anti-hedge filter needed); 5 Boxcar accounts on one stream trade the same direction."),
    "account_caps": ("modelled", BOX + "account-and-position-limits", "Unlimited evaluations; 5 funded accounts across plans."),
    "purchase_limits_availability": ("modelled", "boxcartrading.com", "Prime 50K one-time $150 without DLL with code ONTRACK "
                                     "(shown on the pricing card; $120 with DLL; list $200)."),
    "fees_price_reset_activation": ("modelled", BOX + "billing-coupons-and-reset-fees", "One-time, no renewal, no activation; "
        "reset = today's price with ONTRACK ($150); a breached funded account needs a new evaluation at the current price."),
    "commission": ("risk", "thegodfunded.com/en/firms/boxcartrading/", "Third-party: micro equity $0.50/side ($1.00 round trip); "
                   "priced at the repo default $1.24/micro (conservative)."),
    "eval_target_drawdown": ("modelled", BOX + "boxcarprime-rules", "$3,000 target; $2,000 EOD-trailing MLL enforced in real "
        "time on open P&L (drawdown-and-daily-loss-limits); floor locks at +$100 once the EOD balance reaches +$2,100."),
    "eval_consistency_min_days_time_limit": ("ok", BOX + "boxcarprime-rules", "No evaluation consistency; one-day pass "
                                             "possible; no deadline."),
    "daily_loss_limit": ("ok", BOX + "boxcarprime-rules", "DLL optional at purchase; priced without DLL."),
    "funded_drawdown_lock": ("modelled", BOX + "drawdown-and-daily-loss-limits", "Funded: same $2,000 EOD trailing, locks at "
                             "+$100 at +$2,100, real-time enforcement."),
    "payout_rules": ("modelled", BOX + "boxcarprime-rules", "Cycle goal $500, best day <= 40% of cycle profit, keep $52,100 "
        "after payout, first max $2,000 then $2,500 (modelled $2,000 every time), min $500, 90%; 3 days to payout (pricing card)."),
    "scaling_plan_contract_caps": ("modelled", BOX + "account-and-position-limits", "4 minis / 40 micros, no funded scaling."),
    "move_to_live_or_callup": ("risk", BOX + "live-account-progression", "5 approved payouts per account, then live review "
        "(remaining sim profit forfeited): modelled as the account ending. Earlier discretionary live selection on lifetime "
        "history closes ALL sim accounts: not modelled; live income counted $0."),
    "activity_inactivity": ("ok", BOX + "inactivity-and-account-removal", "1 trade with >= $1 P&L per 30 days; streams trade "
                            "far more often."),
    "trading_hours_flat": ("ok", BOX + "news-trading-rules", "Intraday streams, flat before the session cutoff."),
    "news_rules": ("ok", BOX + "news-trading-rules", "News trading allowed on Prime (the flat window is BoxcarPayout funded only)."),
    "hold_time_microscalping_hft": ("ok", BOX + "scalping-and-high-frequency-trading", "Review only if >50% of profit from "
        "trades held <= 5 s; W's median hold 3 min (FFN check: 2.3% of trades exit in the entry minute)."),
    "copy_trading_limits": ("ok", BOX + "automated-strategies-and-copy-trading", "Platform and third-party copiers allowed "
                            "across own accounts."),
    "device_ip_vps": ("ok", BOX + "automated-strategies-and-copy-trading", "Own computer or VPS; free Chicago VPS offered."),
    "stacking_gambling_rolling": ("risk", BOX + "live-account-progression", "No rolling/stacking clause found; lifetime "
        "history across failed and replaced accounts is reviewed for live selection."),
}

# PROPSEARCH9 (2026-12-09): TradeDay Quick Pay 50K, re-opened (old "no API" reason lapsed: CrossTrade drives NinjaTrader).
# Official: tradeday.com pricing card, members.tradeday.com/membership-plans-pricing, tradeday.freshdesk.com articles,
# stored data/public/prop7_render_tradeday*.json.gz.
TDY = "tradeday.freshdesk.com/en/support/solutions/articles/"
REGISTER["TradeDay Quick Pay 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", TDY + "103000123294", "Malaysia not on the prohibited-countries list (Indonesia, Philippines, "
                        "Vietnam are)."),
    "bots_own_strategy": ("ok", TDY + "103000085101", "ATS allowed on NinjaTrader/Tradovate/TradingView/Jigsaw/Quantower; "
                          "no platform API (CrossTrade drives NinjaTrader); bots bought from third parties banned."),
    "coordination_other_people": ("risk", TDY + "103000085101", "'If multiple users are making the same trades, all the "
        "accounts will be shut down': friend not trading at TradeDay; Z is the friend's code (not purchased)."),
    "hedging_cross_account_firm_user": ("modelled", TDY + "103000354796", "Long in one account and short in another for "
                                        "the same product banned; one stream across 5 accounts trades one direction."),
    "account_caps": ("modelled", TDY + "103000354796", "10 accounts total, max 5 active Funded Sim; one broker."),
    "purchase_limits_availability": ("risk", TDY + "103000354796", "'When in Funded Live, you will not be able to purchase "
        "additional accounts.' Modelled as cashing out the graduated account and continuing (assumes closing it restores "
        "purchasing; unverified)."),
    "fees_price_reset_activation": ("modelled", "members.tradeday.com/membership-plans-pricing", "One-time per account, "
        "SALE60: 50K EOD-eval $69.60 (list $174), intraday-eval $49.60 (list $124); no activation (article 103000008894)."),
    "commission": ("risk", TDY + "103000008894", "Sim commission included in P&L, rate not stated: repo default $1.24/micro."),
    "eval_target_drawdown": ("modelled", TDY + "103000008855", "$3,000 target; $2,000 trailing (EOD or intraday variant), "
        "enforced in real time on open P&L; trails until the starting balance, then locks."),
    "eval_consistency_min_days_time_limit": ("modelled", TDY + "103000008849", "30% of total profit (target rises, no "
                                             "fail); min 5 trading days; no time limit."),
    "daily_loss_limit": ("ok", TDY + "103000008847", "None: 'just one rule - don't break the Maximum Drawdown'."),
    "funded_drawdown_lock": ("modelled", TDY + "103000335937", "Funded Sim: $2,000 intraday trailing (open equity), on gross "
        "profit (payouts do not lower it), locks at the starting balance."),
    "payout_rules": ("modelled", TDY + "103000335937", "Any time with positive balance, min $250, 1 day; 80% only on profit "
        "above $4,000 left in the account, else 50%. Policy: withdraw above +$4,000 at 80%."),
    "scaling_plan_contract_caps": ("modelled", "members.tradeday.com/membership-plans-pricing", "5 minis / 50 micros, no "
                                   "scaling."),
    "move_to_live_or_callup": ("modelled", TDY + "103000353468", "At $10,000 gross profit per account: paused, excess "
        "removed, moved to Funded Live. Modelled: account ends, balance left cashed at 50%; live income $0."),
    "activity_inactivity": ("ok", TDY + "103000008899", "Account removed after 30 days without a trade; streams trade more."),
    "trading_hours_flat": ("ok", TDY + "103000008889", "Permitted times; intraday streams. Funded: not within 2% of a price "
                           "limit (NQ limit events rare)."),
    "news_rules": ("risk", TDY + "103000008889", "Profits from tier-1 data releases not returned if a funded account is lost "
                   "with a positive balance; no news ban on trading."),
    "hold_time_microscalping_hft": ("ok", TDY + "103000121031", "Max 200 trades/day; no few-second tick scalps; streams "
                                    "hold minutes."),
    "copy_trading_limits": ("ok", TDY + "103000008833", "Copy across 2-10 evaluation/Funded Sim accounts allowed."),
    "device_ip_vps": ("risk", TDY + "103000121031", "VPN/VPS 'to mask the location' banned: run on Jx's own PC in Malaysia."),
    "stacking_gambling_rolling": ("ok", TDY + "103000121031", "No rolling clause; one username per household."),
}

# PROPSEARCH9 (2026-12-09): Elevate X Futures Titan TrueEdge 50K, new to the repo. Official: elevatexfutures.com home
# (pricing + account card), /faq (accordion opened), /terms (2026-11-25); stored data/public/prop7_render_*elevate*.
ELX = "elevatexfutures.com/"
REGISTER["Elevate X Titan TrueEdge 50K (Z, W or own streams)"] = {
    "malaysia_access": ("ok", ELX + "terms", "Restricted list (citizenship/residency) does not name Malaysia."),
    "bots_own_strategy": ("ok", ELX + "faq", "'Algorithmic trading is permitted on Atlas and Titan TrueEdge.'"),
    "coordination_other_people": ("risk", ELX + "faq", "Someone else trading on your behalf, group and coordinated trading "
        "banned; Z is the friend's code run by Jx (friend not trading at Elevate)."),
    "hedging_cross_account_firm_user": ("modelled", ELX + "terms", "Opposing positions across own accounts = hedging "
                                        "violation; one stream per 5 accounts trades one direction."),
    "account_caps": ("modelled", ELX + "faq", "10 Phase 1 + 5 active Phase 2; copy across all 15 allowed."),
    "purchase_limits_availability": ("modelled", ELX, "Standard: 5 accounts $143/month ($28.60 each); 2-account promo "
                                     "$35.50 each (not used)."),
    "fees_price_reset_activation": ("modelled", ELX, "Phase 1 monthly $28.60/account (5-pack), Phase 1 reset $53, Phase 2 "
        "activation $53 (Standard); Phase 2 no recurring fee (FAQ). Model bills the monthly fee on every day "
        "(conservative). No Activation Fee plan: $287/5 per month, $0 activation (information)."),
    "commission": ("risk", ELX, "Commission not stated on the pages read: repo default $1.24/micro."),
    "eval_target_drawdown": ("modelled", ELX + "faq", "$3,000 target; $2,000 trailing recalculated after closed winning "
        "trades (not open profit); account limit breach checked on open P&L (conservative); Phase 1 lock not stated: none."),
    "eval_consistency_min_days_time_limit": ("modelled", ELX + "faq", "40% of target; target rises to best/0.40, no fail; "
                                             "no time limit; 29-day inactivity."),
    "daily_loss_limit": ("modelled", ELX + "faq", "$1,000 both phases: positions closed, trading paused to next session, "
                         "not a fail: modelled as a $1,000 cap on a day's loss."),
    "funded_drawdown_lock": ("modelled", ELX, "Phase 2: same TrueEdge trail; locks at the starting balance once the $2,000 "
                             "buffer is built."),
    "payout_rules": ("modelled", ELX + "faq", "Transfer when net profit > 0, best session <= 40% of net profit (whole "
        "account), balance >= $52,000 after; min $500, max $2,000 per session, 100% to trader; $10,000 total per account."),
    "scaling_plan_contract_caps": ("modelled", ELX, "4 minis / 40 micros, no scaling."),
    "move_to_live_or_callup": ("modelled", ELX + "faq", "After $10,000 total transfers: live funding review. Modelled: "
                               "account ends; live income $0."),
    "activity_inactivity": ("ok", ELX + "faq", "29-day inactivity rule; streams trade far more often."),
    "trading_hours_flat": ("ok", ELX + "faq", "Flat by 4:59 PM ET; intraday streams."),
    "news_rules": ("risk", ELX + "faq", "Phase 2: flat 1 min before to 1 min after HIGH-impact news (ForexFactory). No "
        "historical calendar in the repo: not modelled; the bot must flatten/skip around releases (changes trades)."),
    "hold_time_microscalping_hft": ("ok", ELX + "faq", "No more than 50% of trades shorter than 8 s; streams hold minutes."),
    "copy_trading_limits": ("ok", ELX + "faq", "Copy across all 15 own accounts allowed."),
    "device_ip_vps": ("ok", ELX + "terms", "VPN/proxy to circumvent restrictions banned; Jx trades from Malaysia."),
    "stacking_gambling_rolling": ("risk", ELX + "terms", "Sole and final discretion over any account (section 5)."),
}

# PROPSEARCH9 (2026-12-09): FTMO Futures 50K Growth/Pro re-priced on the corrected engine with Z, W and own streams.
# Official ftmo.com/en/futures pages (render pass 2, data/public/prop7_render_*ftmofut2*).
FTF = "ftmo.com/en/futures/"
REGISTER["FTMO Futures 50K Growth/Pro (Z, W or own streams)"] = {
    "malaysia_access": ("ok", FTF + "faq/who-can-join-ftmo-futures/", "Available globally except Iran, Syria, Myanmar, North "
                        "Korea (and listed US states)."),
    "bots_own_strategy": ("ok", FTF + "forbidden-trading-practices/", "'Automated trading is permitted.'"),
    "coordination_other_people": ("risk", FTF + "forbidden-trading-practices/", "No replicating trading decisions that "
        "originate from someone other than the account holder: Z is the friend's algorithm (strong risk); W and the session "
        "streams are Jx's."),
    "hedging_cross_account_firm_user": ("risk", FTF + "forbidden-trading-practices/", "No opposing positions across FTMO "
        "accounts or ANY other operator, correlated products included: plan-level anti-hedge needed across firms."),
    "account_caps": ("modelled", FTF + "faq/ftr-how-many-accounts-can-i-have/", "Unlimited evaluations; 3 Sim-Funded."),
    "purchase_limits_availability": ("risk", FTF + "faq/ftr-how-many-accounts-can-i-have/", "While holding a Live Funded "
        "Account: no evaluations or Sim-Funded accounts; transfer to live is at FTMO's discretion, no opt-out. Not modelled."),
    "fees_price_reset_activation": ("modelled", FTF + "comparison-table/", "Monthly: Growth $119, Pro $139; reset $109 / $129; "
        "renewal issues a fresh evaluation; no activation; subscription stops on passing (model bills every day: conservative)."),
    "commission": ("risk", FTF, "Commission rate not read: repo default $1.24/micro."),
    "eval_target_drawdown": ("modelled", FTF + "comparison-table/", "$3,000 target; EOD trailing $2,000 (Growth) / $3,000 "
                             "(Pro), checked on open P&L (conservative)."),
    "eval_consistency_min_days_time_limit": ("modelled", FTF + "how-it-works/", "Best day <= 40% (Growth) / 50% (Pro), can "
                                             "always be passed later; no time limit."),
    "daily_loss_limit": ("modelled", FTF + "faq/how-do-the-growth-and-pro-products-differ/", "Pro: hard $1,000 (fail) in "
        "both stages; Growth: none in evaluation, soft $1,000 in Sim-Funded (modelled as a $1,000 daily cap throughout)."),
    "funded_drawdown_lock": ("risk", FTF + "comparison-table/", "Sim-Funded EOD trailing $2,000 / $3,000; lock level not on "
                             "the stored pages: modelled locking at the starting balance (as 2026-11-20)."),
    "payout_rules": ("modelled", FTF + "comparison-table/", "Growth: 4 days >= $150, every 4 days, 50% of available profit, "
        "cap $2,500; Pro: 5 days >= $200, every 5 days, 100%, cap $5,000; 90%; min $20."),
    "scaling_plan_contract_caps": ("risk", FTF + "faq/what-is-the-maximum-number-of-contracts-i-can-trade/", "5 minis / 50 "
        "micros in evaluation; Sim-Funded starts lower and scales (table not stored): modelled at 50 micros."),
    "move_to_live_or_callup": ("risk", FTF + "faq/how-does-the-transfer-to-a-live-funded-account-work/", "Discretionary, any "
                               "time, no opt-out; ends all sim accounts. Not modelled; live income $0."),
    "activity_inactivity": ("ok", FTF, "No inactivity figure on the pages read; streams trade most days."),
    "trading_hours_flat": ("ok", FTF + "faq/ftr-can-i-hold-positions-overnight-or-over-the-weekend/", "Intraday streams."),
    "news_rules": ("ok", FTF + "faq/ftr-can-i-trade-news/", "News trading allowed in every phase."),
    "hold_time_microscalping_hft": ("ok", FTF + "forbidden-trading-practices/", "Sim-exploiting strategies banned; streams "
                                    "hold minutes."),
    "copy_trading_limits": ("risk", FTF + "forbidden-trading-practices/", "Trade copiers named in the third-party ban; own-"
                            "account copying not stated: one bot per account via CrossTrade instead."),
    "device_ip_vps": ("ok", FTF + "faq/ftr-can-i-travel-or-use-vpn-vps/", "Read; Jx trades from Malaysia."),
    "stacking_gambling_rolling": ("ok", FTF + "forbidden-trading-practices/", "Drawdown as sole exit banned: streams use "
                                  "stops."),
}

# PROPSEARCH9 (2026-12-09): Livox Capital 50K one-phase evaluation (Spanish site, CME futures via Rithmic).
# Official livoxcapital.com pages (render pass 3, data/public/prop7_render_livox2_wild2_tenacity2.json.gz).
LVX = "livoxcapital.com/"
REGISTER["Livox Capital 50K 1-phase (Z, W or own streams)"] = {
    "malaysia_access": ("ok", LVX + "faqs/", "'No hay países restringidos.'"),
    "bots_own_strategy": ("ok", LVX + "faqs/", "'Los robots y sistemas automáticos están permitidos.'"),
    "coordination_other_people": ("risk", LVX + "faqs/", "No statement on trading another person's decisions; Z is the "
        "friend's algorithm (risk); W and the session streams are Jx's."),
    "hedging_cross_account_firm_user": ("risk", LVX + "faqs/", "Not stated on the pages read: plan-level anti-hedge kept."),
    "account_caps": ("modelled", LVX + "faqs/", "Up to 10 LIVE accounts at once; modelled 5."),
    "purchase_limits_availability": ("ok", LVX + "faqs/", "Extra evaluations can be bought; no stated block."),
    "fees_price_reset_activation": ("modelled", LVX + "producto/50-000-1-phase-challenge/", "$167 every 30 days until "
        "passed or cancelled; activation $169; data $37 once per user (not modelled, <$10/yr); 50K reset price not shown "
        "(20K reset $79.20 = 80% of $99): modelled $133.60, every reset paid (risk). Promo codes (LIVOX90/LIVOX70) ignored."),
    "commission": ("risk", LVX, "Commission rate not read: repo default $1.24/micro."),
    "eval_target_drawdown": ("modelled", LVX + "producto/50-000-1-phase-challenge/", "Target 6% = $3,000; max loss 5% = "
        "$2,500, 'dinámico', may include open gains (FAQ): modelled trailing intraday on open P&L, no lock (conservative)."),
    "eval_consistency_min_days_time_limit": ("modelled", LVX + "producto/50-000-1-phase-challenge/", "Best day <= 35% of "
        "total; min 5 trading days; no time limit."),
    "daily_loss_limit": ("modelled", LVX + "producto/50-000-1-phase-challenge/", "2.5% = $1,250 in both stages, modelled "
        "as a hard limit (fail)."),
    "funded_drawdown_lock": ("modelled", LVX + "producto/50-000-1-phase-challenge/", "Funded max loss 5% = $2,500 dynamic; "
        "no lock stated: modelled trailing forever on open P&L (conservative)."),
    "payout_rules": ("risk", LVX + "producto/50-000-1-phase-challenge/", "First 3 payouts $1,000 cap at 100%, then no cap "
        "at 90%; 10 'días efectivos' (modelled as 10 profitable days per payout), consistency 35% per cycle, weekly. "
        "Minimum buffer exists but amount not shown: modelled $2,500 (= max loss)."),
    "scaling_plan_contract_caps": ("modelled", LVX + "faqs/", "50K: 7 minis / 70 micros in evaluation and funded."),
    "move_to_live_or_callup": ("ok", LVX + "faqs/", "Funded is described as live capital; no forced move stated."),
    "activity_inactivity": ("risk", LVX + "faqs/", "Activity rule per account not shown; streams trade most days."),
    "trading_hours_flat": ("ok", LVX + "faqs/", "No overnight or weekend holds: streams are intraday."),
    "news_rules": ("ok", LVX + "faqs/", "Trading allowed during macro events."),
    "hold_time_microscalping_hft": ("ok", LVX + "faqs/", "No hold-time rule stated; streams hold minutes."),
    "copy_trading_limits": ("risk", LVX + "faqs/", "'No está permitido copiar operaciones (Copy Trading)': one bot instance "
        "per account via CrossTrade, no copier. Whether identical own bots on 5 accounts count as copying is not stated."),
    "device_ip_vps": ("risk", LVX + "plataformas/", "Rithmic + ATAS; a 'conector' to the account is allowed; NinjaTrader/"
        "CrossTrade via Rithmic not stated explicitly."),
    "stacking_gambling_rolling": ("ok", LVX + "faqs/", "Not stated; streams use stops."),
}

# EODREPRICE addendum A (2026-12-09): Goat Funded Futures EOD 50K. Own help centre captures
# (data/radar/snapshots/own_goatfut__d2df389d__3731d6b3.txt EOD Challenge, __48081c77.txt Drawdown, own_goatfut.txt).
GOAT = "help.goatfundedfutures.com/"
REGISTER["Goat Funded Futures EOD 50K (W or own streams)"] = {
    "malaysia_access": ("restricted", GOAT, "Jx 2026-12-09: Malaysia restricted at checkout. Own list not readable from the sandbox; "
        "PropFirmMatch and Trusted Prop list Malaysia as restricted. Jx checks the country list at checkout."),
    "bots_own_strategy": ("ok", GOAT, "'your own automated strategies and EAs are allowed' on EOD."),
    "coordination_other_people": ("risk", GOAT, "W and the session streams are Jx's own; Z is the friend's code "
        "(not 'your own'): Z priced as information only."),
    "hedging_cross_account_firm_user": ("modelled", GOAT, "Copying own trades across own accounts allowed; same "
        "direction across firms (plan-level anti-hedge)."),
    "account_caps": ("modelled", GOAT + "eod-challenge", "Up to 5 funded across all plans: modelled 5."),
    "purchase_limits_availability": ("risk", GOAT + "eod-challenge", "'Prices change with our promotions': 50K EOD "
        "'from $69' modelled; $138 shown (fails the cash bar)."),
    "fees_price_reset_activation": ("modelled", GOAT + "eod-challenge", "Activation $0; two evaluation resets per "
        "challenge, modelled at the purchase price; funded reset $499/$599 not used."),
    "commission": ("risk", GOAT, "Commission not read: $1.88/micro assumed."),
    "eval_target_drawdown": ("risk", GOAT + "drawdown", "$3,000 target; $2,000 EOD trailing, locks at start; own example: "
        "intraday dip below the floor with a higher close is no breach (modelled close-only). One troubleshooting line "
        "says drawdown includes unrealized P&L: live-check variant shown (fails)."),
    "eval_consistency_min_days_time_limit": ("modelled", GOAT + "eod-challenge", "50% best-day rule (or none for extra); "
        "no minimum days; no time limit."),
    "daily_loss_limit": ("modelled", GOAT + "eod-challenge", "Evaluation none; funded $1,250 soft (liquidate and pause): "
        "per-trade cap."),
    "funded_drawdown_lock": ("modelled", GOAT + "drawdown", "Same EOD trailing $2,000, locks at the starting balance; a "
        "payout does not move it."),
    "payout_rules": ("modelled", GOAT + "eod-challenge", "7 winning days >= $100; 30% best-day per payout period; request "
        "windows 5th-8th and 20th-23rd (modelled every 15 days); min $500; max 50% of profit, caps $1,500/$2,000/$2,500/"
        "$2,750 (modelled $1,500 then $2,000); 80% split."),
    "scaling_plan_contract_caps": ("modelled", GOAT + "eod-challenge", "5 minis / 50 micros, fixed."),
    "move_to_live_or_callup": ("risk", GOAT + "drawdown", "Live accounts check the breach in real time; the live "
        "transition rule was not read: funded sim modelled throughout."),
    "activity_inactivity": ("modelled", GOAT, "14-day inactivity limit."),
    "trading_hours_flat": ("ok", GOAT, "Flat by 15:55 CT: streams are intraday."),
    "news_rules": ("risk", GOAT, "Funded: 2-minute buffer around high-impact news (no open, close or trigger): not "
        "modelled."),
    "hold_time_microscalping_hft": ("ok", GOAT, "70% of trades and profit held > 1 minute: streams hold minutes."),
    "copy_trading_limits": ("ok", GOAT, "Copying own trades across own accounts allowed."),
    "device_ip_vps": ("risk", GOAT, "VPS banned (Jx's own PC); IP region must stay consistent; NinjaTrader/Tradovate "
        "'not available in some countries'."),
    "stacking_gambling_rolling": ("ok", GOAT, "100+ trades a day may trigger review: streams trade a few a day."),
}

# PROPSEARCH10 Addendum E (2026-12-15): FundedHero Futures Hero X 50K with Jx's own session streams, one per account.
# Official fundedherofutures.com/rules/* pages (render passes 6a/7, data/public/prop7_render_*nfhero*).
FH = "fundedherofutures.com/rules/"
REGISTER["FundedHero Hero X 50K (own streams, one per account)"] = {
    "malaysia_access": ("risk", FH + "who-can-trade-at-fundedhero-futures/", "'You do not reside in a restricted country': "
                        "no list published (passes 6a/7/10). Jx 2026-12-15: counted as a pass (nothing points to a "
                        "restriction); not written confirmation."),
    "bots_own_strategy": ("risk", FH + "can-i-automate-my-trading-with-fundedhero-futures/", "'A bot or EA built on your own "
        "strategy and your own code' allowed if actively monitored; fully hands-off 24/7 systems banned. Jx must watch it."),
    "coordination_other_people": ("risk", FH + "can-i-copy-trade-at-fundedhero-futures/", "Copying between different "
        "users banned; the copy page also lists 'Automated trading ... strictly prohibited' (conflicts with the bot page)."),
    "hedging_cross_account_firm_user": ("modelled", FH + "can-i-automate-my-trading-with-fundedhero-futures/", "'Multiple "
        "accounts ... running the same strategy ... may be breached': one different stream per account; no_cross_hedge."),
    "account_caps": ("modelled", FH + "how-many-accounts-can-i-have-at-fundedhero-futures/", "10 active, max 5 sim-funded "
                     "($450K combined)."),
    "purchase_limits_availability": ("risk", "fundedherofutures.com", "$135.80 = HOLIDAYHERO 65% off $388 (list fails the "
                                     "ROI bar: 36%)."),
    "fees_price_reset_activation": ("modelled", FH + "hero-x-one-step/", "Hero X 50K: no activation fee, eval reset $83, "
                                    "funded reset $599 (not used: a new evaluation is cheaper)."),
    "commission": ("risk", "fundedherofutures.com", "Commission not stated on the pages read: repo default."),
    "eval_target_drawdown": ("modelled", FH + "end-of-day-trailing-drawdown-rule/", "$3,000 target; $2,000 trailing on the "
        "6 PM ET closing balance only ('Intraday swings don't count'); never decreases; no lock stated."),
    "eval_consistency_min_days_time_limit": ("modelled", FH + "hero-x-one-step/", "50% evaluation consistency; no minimum "
                                             "days; no time limit."),
    "daily_loss_limit": ("ok", FH + "hero-x-one-step/", "Hero X: no daily drawdown limit."),
    "funded_drawdown_lock": ("risk", FH + "trailing-withdrawable-balance-policy/", "Funded $2,000 EOD trailing; after a payout "
        "the breach level is the original funded balance (official trailing-withdrawable-balance policy; its example is a "
        "Hero Live account, Hero X-specific wording not seen). Never-locking reading: 2024-26 $2,923, ROI 63%, fails."),
    "payout_rules": ("modelled", FH + "payout-eligibility-by-challenge-type/", "5 winning days >= $150; up to 60% of profit "
                     "since the last payout, max $2,000; no minimum; 90% split; 3-day cycle; no funded consistency."),
    "scaling_plan_contract_caps": ("modelled", FH + "what-s-the-max-contract-limit-per-account/", "Hero X 50K: 4 minis / "
                                   "40 micros, no scaling."),
    "move_to_live_or_callup": ("risk", "fundedherofutures.com", "Hero Live exists; no Hero X call-up rule read: funded sim "
                               "modelled throughout."),
    "activity_inactivity": ("ok", "fundedherofutures.com", "No inactivity rule read; streams trade most days."),
    "trading_hours_flat": ("ok", FH + "what-happens-if-i-don-t-close-my-trade-by-the-end-of-the-day/", "Auto-flat 4:10 PM ET; "
                           "intraday streams."),
    "news_rules": ("ok", FH + "is-news-trading-allowed-at-fundedhero-futures/", "News trading fully allowed."),
    "hold_time_microscalping_hft": ("ok", FH + "minimum-hold-duration-policy/", "30-second rule (profitable trades): 0 of "
                                    "6,822 stream trades closed in profit within 30 s."),
    "copy_trading_limits": ("ok", FH + "can-i-copy-trade-at-fundedhero-futures/", "Copying between own accounts allowed "
                            "(not used: one stream per account)."),
    "device_ip_vps": ("risk", FH + "what-can-get-your-account-flagged-or-terminated/", "One trader, own device/IP; logins "
                      "and trades must come from the profile address; travel must be reported BEFORE trading; VPN = termination."),
    "stacking_gambling_rolling": ("risk", FH + "prohibited-trading-practices-at-fundedhero-futures/", "'Account cycling or "
        "gambling. Recklessly blowing accounts and buying new ones to hit one lucky trade' banned; the plan re-buys after "
        "breaches at normal risk ($900 on a $2,000 limit). Ultra-short scalping (<2 min) banned: 0.0-0.2% of stream trades."),
}

# PROPSEARCH10 Addendum F (2026-12-16): Legends Trading 50K Apprentice, priced as an upper bound only. Official home/plans
# pages read (render pass 15); the rules knowledge base (knowledge.thelegendstrading.com) is behind a Cloudflare check
# and was not read, so every rule it holds is "unknown" and the product cannot count in a plan.
LEG = "thelegendstrading.com/"
LEGKB = "knowledge.thelegendstrading.com (Cloudflare, not read)"
REGISTER["Legends Trading 50K Apprentice (Z)"] = {
    "malaysia_access": ("restricted", LEGKB, "Jx 2026-12-16: Malaysia is not allowed. (Country list not on the public pages.)"),
    "bots_own_strategy": ("unknown", LEGKB, "Home/about pages list 'Automated Trading' and a 'visual automation builder' "
                          "(own dashboard) as features (pass 17); policy for third-party bots (NinjaTrader/CrossTrade) not read."),
    "coordination_other_people": ("unknown", LEGKB, "Not read; Z is the friend's code."),
    "hedging_cross_account_firm_user": ("unknown", LEGKB, "Not read; plan-level anti-hedge kept."),
    "account_caps": ("unknown", LEGKB, "Not read; modelled 5. One Trustpilot reviewer bought 10 on a promo (third-party)."),
    "purchase_limits_availability": ("ok", LEG + "plans", "Monthly subscription, promo code shown on the plans page."),
    "fees_price_reset_activation": ("modelled", LEG + "plans", "50K $59/mo list, $41.30 with the current code; activation "
                                    "$74; reset price not read: modelled one month's fee."),
    "commission": ("risk", LEGKB, "Not read: repo default."),
    "eval_target_drawdown": ("risk", LEG + "plans", "$3,000 target; $2,000 EOD trailing max loss, 'calculated at the end of "
                             "each trading day'. Whether open P&L touching the floor intraday breaches is not stated: "
                             "close-only modelled (verdict), open-P&L shown (fails the sensitivity)."),
    "eval_consistency_min_days_time_limit": ("ok", LEG + "plans", "No consistency in the evaluation; 'pass in 1 day'."),
    "daily_loss_limit": ("ok", LEG, "'No Daily Loss Limit'."),
    "funded_drawdown_lock": ("unknown", LEGKB, "Master drawdown/lock not read: modelled as Topstep (lock at start)."),
    "payout_rules": ("unknown", LEG, "Home: 30% consistency, payouts up to twice a month, 90/10. Minimum, cap and buffer "
                     "not read: upper bound uses no cap/no buffer; sensitivity with $2,000 cap / 50% of balance."),
    "scaling_plan_contract_caps": ("modelled", LEG + "plans", "50K: max 2 minis / 20 micros (applied in both phases)."),
    "move_to_live_or_callup": ("risk", LEG, "'Join live funded after 2nd payout': live terms not read; sim modelled."),
    "activity_inactivity": ("unknown", LEGKB, "Not read."),
    "trading_hours_flat": ("unknown", LEGKB, "Not read; Z is intraday."),
    "news_rules": ("unknown", LEGKB, "Not read."),
    "hold_time_microscalping_hft": ("unknown", LEGKB, "Not read."),
    "copy_trading_limits": ("unknown", LEGKB, "Not read; same Z book on 5 accounts."),
    "device_ip_vps": ("unknown", LEGKB, "Not read; platforms (Tradovate per its listing on prop.tradovate.com) not confirmed."),
    "stacking_gambling_rolling": ("unknown", LEGKB, "Not read; the model re-buys after breaches."),
}

# PROPSEARCH10 Addendum G (2026-12-16): Rev One Flex 50K (official home/rules/compare/terms, render passes 26-27) and two
# third-party-only firms. Kill-only upper bounds survived; NOT passes.
REV1 = "revonetrading.com "
REGISTER["Rev One Flex 50K (Z)"] = {
    "malaysia_access": ("risk", REV1 + "legal/terms 3.x", "Barred: comprehensive-US-sanctions countries (Cuba, Iran, North Korea, "
                        "Syria, Crimea/Donetsk/Luhansk, Russia, Belarus, Myanmar) and OFAC SDN. Malaysia not named; 'traders in "
                        "102 countries'; payout flow 'flags where payouts are not available yet' (changelog)."),
    "bots_own_strategy": ("risk", REV1 + "rules, compare", "'Automated systems: Allowed' (rules, compare vs Lucid). Platform is "
                          "BlackArrow (Nelogica) only, whose own Strategy Builder runs automation; no NinjaTrader/CrossTrade "
                          "route named. Z would have to be rebuilt inside BlackArrow. Terms 15.x ban automated software 'that "
                          "manipulate or exploit the Services, unless expressly permitted by the applicable Trading Rules'."),
    "coordination_other_people": ("risk", REV1 + "legal/terms 15.x", "Bans trades 'alone or in concert with any other person, "
                                  "between connected or unconnected accounts, or across accounts held with different entities, "
                                  "the purpose or effect of which is to ... mirror, copy, or coordinate trading results for "
                                  "unfair advantage'. Z is the friend's code; same book on 5 accounts and at Lucid."),
    "hedging_cross_account_firm_user": ("risk", REV1 + "legal/terms 15.x", "Hedge/mirror across accounts and entities banned; "
                                        "plan-level anti-hedge kept."),
    "account_caps": ("ok", REV1 + "(profile)", "Up to 10 active, at most 5 funded; one user account per person (terms 4.2)."),
    "purchase_limits_availability": ("ok", REV1, "Flex 50K $125 one-time; all sales final."),
    "fees_price_reset_activation": ("modelled", REV1, "$125 one-time, eval reset $112.50, funded reset $312.50 (not used), "
                                    "no activation. Terms also describe monthly 'Classic'/'Rally' variants (stale?)."),
    "commission": ("risk", REV1 + "(profile)", "$0.50-$2.40 per side (third-party): repo default used."),
    "eval_target_drawdown": ("risk", REV1, "Target 5% ($2,500), 'EOD Trail' 4% ($2,000). Whether open P&L touching the floor "
                             "breaches is not stated: close-only verdict; open-P&L sensitivity still 100% ROI."),
    "eval_consistency_min_days_time_limit": ("modelled", REV1 + "(profile)", "50% best day (profile; home banner says none), "
                                             "2 min days, 30 days extendable."),
    "daily_loss_limit": ("ok", REV1, "No daily loss limit."),
    "funded_drawdown_lock": ("risk", REV1 + "rules, compare", "Funded 8% ($4,000): past 4% the split drops, breach at 8%. "
                             "Lock level not published: modelled locking at start."),
    "payout_rules": ("modelled", REV1, "5 profitable days, $500 minimum, 50% of profit per period capped $2,000 (50K); max 5 "
                     "payouts then account ends (terms 9.3). Split 'up to 90%' set by a six-factor behaviour score (modelled 90%)."),
    "scaling_plan_contract_caps": ("modelled", REV1 + "(profile)", "50K: 4 minis / 40 micros."),
    "move_to_live_or_callup": ("risk", REV1, "After 5 payouts 'Rev One Live' (not modelled: account ends)."),
    "activity_inactivity": ("ok", REV1 + "(profile)", "One trade every 30 days."),
    "trading_hours_flat": ("ok", REV1 + "legal/terms 8.4", "Flat before close (Z is intraday)."),
    "news_rules": ("ok", REV1, "News allowed (lowers the behaviour score, never breaches)."),
    "hold_time_microscalping_hft": ("ok", REV1, "Heavy scalping lowers the score; Z is not a scalper."),
    "copy_trading_limits": ("risk", REV1 + "legal/terms 15.x", "Copy-trading services banned unless permitted; mirror/copy "
                            "across accounts 'for unfair advantage' banned."),
    "device_ip_vps": ("unknown", REV1, "Help centre has an invalid certificate (pass 27); VPS/IP rules not read."),
    "stacking_gambling_rolling": ("risk", REV1 + "legal/terms 15.x", "'gaming ... not a viable trading strategy' at the "
                                  "firm's sole discretion; firm is young (~$12K paid in total by Nov 2026, third-party)."),
}


# ---------------------------------------------------------------- CFD side (OD575 bot, `mt5/OpeningDriveScaled.mq5`)
# Added 2026-12-22 after two outside audits found rules the CFD model had missed: the CFD firms had never been put
# through this gate. Sources: renders under data/public/prop7_render_*.json.gz (Finotive terms: cfd54; FundingPips help
# centre API: cfd62/cfd63/cfd65; WSFunded: cfd56/cfd69/cfd80/cfd88; FunderPro: cfd71/cfd72/cfd88).
FT = "finotivefunding.com/terms-and-conditions"
FPH = "help.fundingpips.com/hc/en-us/articles/"
WSF = "wsfunded.com/en/faq"
_FIN_COMMON = {
    "malaysia_access": ("ok", FT + " s3.3", "Restricted list: Iran, occupied Ukraine regions, Abkhazia, S. Ossetia, N. Cyprus, "
                        "Somaliland, Transnistria, Nagorno-Karabakh, N. Korea, Palestinian Territories. Malaysia not listed."),
    "bots_own_strategy": ("risk", FT + " s7.10", "Own EA allowed; must be 'genuinely developed, owned and controlled by the "
                          "Trader'; may demand a live demonstration. The OD575 EA was written for Jx in this repo: keep source "
                          "+ git history as proof."),
    "coordination_other_people": ("ok", FT + " s7.10/7.18", "Only Jx trades; no signal service or other person."),
    "hedging_cross_account_firm_user": ("ok", FT + " s7.18", "Banned: >80% of positions hedged between accounts or copied "
        "between users. Same EA, same direction on Jx's own accounts (Pro + 1-Phase) is not hedging; s7.10 allows copying "
        "own trades between own accounts incl. other firms."),
    "account_caps": ("ok", FT + " s3.4/s11", "One profile; allocation limits in s11 (not reached by 2 x 100K)."),
    "purchase_limits_availability": ("risk", "finotivefunding.com", "Fees modelled at HOLIDAY65 promo (ends 23 Dec); list "
                                     "price is ~2.9x. Model's 'cash' figures assume the promo."),
    "commission": ("ok", "finotivefunding.com/trading-symbols (Indices tab, render r3ind 23 Dec)", "US100.spot commission 0% on "
        "Challenge, Instant and Pro (official). Spread shown 0.56-1.27 points."),
    "daily_loss_limit": ("modelled", FT + " s7.4", "1-Step 4.0% / 1-Step Pro 4.0% of previous day's closing balance, "
                         "floating included, hard breach."),
    "funded_drawdown_lock": ("modelled", FT + " s7.5", "Static max DD from initial balance: 1-Step 7.5%, 1-Step Pro 8.0%; "
                             "floating included."),
    "scaling_plan_contract_caps": ("modelled", FT + " s6.4/s7.6", "Notional Volume Limit 1,250% of 100K ($1.25M) = 12.5x (3,000% = 30x at $10K); "
        "breach = strike + reset (challenge). Model caps notional at 10x (stricter). Leverage 1:40 does not bind."),
    "move_to_live_or_callup": ("ok", FT + " s12.6", "Finotive may require a mandatory payout of all profits; no live move."),
    "activity_inactivity": ("ok", FT + " s7.20", "30 calendar days without a trade closes; bot trades every US day."),
    "trading_hours_flat": ("ok", FT + " s7.7/7.17", "Weekend rule only on Instant accounts; 21:00-22:59 UTC low-liquidity "
                           "window: bot is flat by 15:55 NY (19:55/20:55 UTC)."),
    "news_rules": ("ok", FT + " s7.9", "Only straddling/offsetting around news banned; one directional trade allowed."),
    "hold_time_microscalping_hft": ("ok", FT + " s7.14/7.13", "HFT: >=20% of positive profit from trades <120 s. Profit "
        "only comes from target hits (8 x stop = 1x the 20-day median daily range) or the 15:55 close: a full day's range "
        "in under 2 min does not happen in 2016-26. Revenge (<60 s after a loss or >=2x size): one trade a day; size after "
        "a losing day was at most 1.25x the previous day's (2013-26, `S` column of the tick table)."),
    "copy_trading_limits": ("ok", FT + " s7.10", "Copying own trades between own accounts allowed."),
    "device_ip_vps": ("risk", FT + " s5.4/7.19", "VPN, proxy, remote desktop banned where they impair verification; IP/"
                      "device monitored. Run from Jx's own PC/network; no VPS."),
    "stacking_gambling_rolling": ("risk", FT + " s7.25/7.26", "All-or-nothing sizing and 'increasing volume after a loss' "
        "are gambling indicators. Fixed 1-2% risk; lot size moves with volatility (1/S), up on 14.5% of post-loss days, "
        "never >1.25x. 7.16: trades may be reset in heightened volatility if profit is concentrated in one symbol and "
        " direction (discretionary). Reviews cut payouts to 10% (7.24-7.26); priced in CFDVERIFY."),
}
REGISTER["Finotive 1-Phase Pro 100K (CFD bot)"] = {**_FIN_COMMON,
    "fees_price_reset_activation": ("modelled", "finotivefunding.com", "$914 list in model sweeps; HOLIDAY65 $319.90."),
    "eval_target_drawdown": ("modelled", FT + " s10.2/7.5", "10% target, 8% static max DD."),
    "eval_consistency_min_days_time_limit": ("modelled", FT + " s7.21", "3 profitable days (>=0.5% closed at 17:00 NY); "
                                             "no time limit (CFDAUDIT4 min_pd)."),
    "payout_rules": ("modelled", FT + " s10.3/10.4/10.6/7.8.3", "First payout on demand, then 7-day cooldown; min 1%; "
        "2% floating loss per symbol = strike, payout cut to 10%, 5 strikes close (CFDAUDIT4). Split modelled at 80% and "
        "salary NOT modelled: s10.6 (from day 31, weekly trade count and volume within +/-25% of the challenge and first "
        "30 days) is broken by design because funded risk 1.25% < challenge 2.0%, so the account is downgraded and loses "
        "100% split, salary and Pro perks. Model never counted them."),
}
REGISTER["Finotive 1-Phase 100K (CFD bot)"] = {**_FIN_COMMON,
    "fees_price_reset_activation": ("modelled", "finotivefunding.com", "$650 list in sweeps; HOLIDAY65 $227.50. Terms 8.5/14.2: fee back if the funded account is in profit 30 days after it was granted; not counted (+0.6-0.7%)."),
    "eval_target_drawdown": ("modelled", FT + " s8.2/7.5", "10% target, 7.5% static max DD."),
    "eval_consistency_min_days_time_limit": ("modelled", FT + " s7.21", "3 profitable days (>=0.5%); no time limit."),
    "payout_rules": ("modelled", FT + " s8.3/8.4/7.8.3", "First on demand, then 7 days; min 1%; 80% split (scaling to "
                     "95% not modelled); 2% floating strike (CFDAUDIT4)."),
}
REGISTER["FundingPips 1-Step Flex 100K (CFD bot)"] = {
    "malaysia_access": ("ok", "FundingPips dashboard", "Jx opened a FundingPips free-trial account from Malaysia (2026-12)."),
    "bots_own_strategy": ("risk", FPH + "34505029138449", "Personal EA: full automation allowed with proof of ownership "
        "(uncompiled .mq5, version history, dev evidence or a live call); compiled file alone is not proof. Keep source + git."),
    "coordination_other_people": ("ok", FPH + "34505029138449", "Third-party management and inbound copying banned; only Jx."),
    "hedging_cross_account_firm_user": ("ok", FPH + "34505029138449", "'Trading the same directional strategy across your "
                                        "own personal accounts is not considered opposite account trading.'"),
    "account_caps": ("ok", FPH + "34501697434385", "Book uses one Flex 100K."),
    "purchase_limits_availability": ("ok", "fundingpips.com", "On sale."),
    "fees_price_reset_activation": ("risk", FPH + "34501697434385", "Fee modelled $666. Daily loss is '2% or 3% based on "
        "the configuration you purchased': the model uses 3%, so buy the 3% option; its price was not read separately."),
    "commission": ("ok", FPH + "34501697434385", "Indices: no commission (challenge and Master)."),
    "eval_target_drawdown": ("modelled", FPH + "34501697434385", "12% target, 12% static max loss incl. floating."),
    "eval_consistency_min_days_time_limit": ("ok", FPH + "34501697434385", "No minimum days, no time limit."),
    "daily_loss_limit": ("modelled", FPH + "34501697434385", "3% of the higher of opening balance/equity, floating "
                         "included; resets 00:00 platform time."),
    "funded_drawdown_lock": ("modelled", FPH + "34501697434385", "Same 12% static on Master."),
    "payout_rules": ("modelled", FPH + "34501697434385", "Bi-Weekly 80%, min 1% ($1,000). On Demand 100% (35% consistency, "
                     "7 profitable days, 1% strike) not used. Whether Bi-Weekly also strikes at a 1% loss is unpublished (consistry.com, 30 Nov 2026): funded risk 0.9%."),
    "scaling_plan_contract_caps": ("modelled", "CFDFPLEV", "Leverage challenge 1:20. Master index leverage is tiered by lots, cumulative: 1:50 to 0.05, 1:30 to 0.10, 1:25 to 0.15, "
                                   "1:20 to 0.25, 1:10 to 0.50, 1:5 above; NDX100 contract 20 (articles 34501697434385, 54054359324945). About 5x at 100K, "
                                   "10-15x at 25K / 10K (CFDTIER). Labelled temporary."),
    "move_to_live_or_callup": ("ok", FPH + "34501697434385", "None stated for Flex."),
    "activity_inactivity": ("ok", FPH + "34501697434385", "30 days without a closed trade breaches; bot trades daily."),
    "trading_hours_flat": ("ok", FPH + "34501697434385", "Master auto-close 20:45-21:00 UTC (summer) / 21:45-22:00 "
                           "(winter); bot flat 15:55 NY = 19:55/20:55 UTC."),
    "news_rules": ("risk", FPH + "34501697434385", "Master: profit from trades opened or closed within 5 min of high-impact "
        "USD news, or from 5 min before a high-impact speech to 5 min after it ends, may be deducted (trades opened <5 h "
        "before). Model zeroes winning exits 09:55-10:05 every day (upper bound for 10:00 releases); FOMC 14:00 and the "
        "14:30 press conference (8 days/yr) and Fed-chair speeches are NOT modelled. Dec 2026 calendar sample: the only "
        "high-impact USD items in 09:35-15:55 were FOMC. 'Purposely trading during news' = closure; the bot does not."),
    "hold_time_microscalping_hft": ("ok", FPH + "34505029138449", "HFT, tick scalping, server spamming banned; one trade "
                                    "a day held minutes to hours."),
    "copy_trading_limits": ("ok", FPH + "34505029138449", "Copying between own FundingPips accounts allowed; inbound copy "
                            "banned (bot runs natively, not copied)."),
    "device_ip_vps": ("risk", FPH + "34505029138449", "VPN and VPS banned; IP region must stay consistent. Run on Jx's PC."),
    "stacking_gambling_rolling": ("risk", FPH + "47328410434065", "$10K file at 1.55% once $308 ahead (AFTERPAY, 1 Jan 2027; 1.4% until then, as in the challenge): about $155 a trade, about 34% of the account as margin; official Bi-Weekly box (render cfd76): 'Consistency Score and Striking System apply to On Demand only'; go back to 0.8% at any warning. CFDONE: 3% version at 2.0% / 2.2% uses about two-thirds of the margin. Responsible Trading Policy (render cfd59): 'As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account'; no rule on changing size found in the 51 saved pages; "
                                  "fixed 1.1% to 1.55% risk, no size-up after losses."),
}
WU = "wsfunded.com/en/faq (Wall Street ULTRA section; render cfd56a raw, 2026-12-17)"
REGISTER["WSFunded Ultra 2-Phase 100K (CFD bot)"] = {
    "malaysia_access": ("ok", WSF, "Restricted: US, Singapore, Russia, UAE, FATF-listed and sanctioned. Malaysia not listed."),
    "bots_own_strategy": ("ok", "faq.wsfunded.com/en/articles/8717202", "EAs allowed if the strategy is permitted; not on "
                          "Instant plans. Ultra spec: 'EAs Allowed'."),
    "coordination_other_people": ("ok", "faq.wsfunded.com/en/articles/8717214", "Only Jx."),
    "hedging_cross_account_firm_user": ("risk", "faq.wsfunded.com/en/articles/8717214", "Copy trading = systematic "
        "similarity in instrument, direction, entry/exit and timing between accounts of the same or different traders; "
        "never between funded accounts or to $100K accounts. Hence ONE WSF account only; the same EA at other firms is "
        "outside WSF's accounts."),
    "account_caps": ("modelled", "faq.wsfunded.com/en/articles/8717214", "One account."),
    "purchase_limits_availability": ("ok", "wsfunded.com/en/", "On sale; 100K Ultra $529 list (site JS tiers)."),
    "fees_price_reset_activation": ("modelled", "wsfunded.com/en/", "$529 list / promo codes."),
    "commission": ("ok", "help.wsfunded.com (pages updated 14 Dec 2026)", "'$0 per lot for indices' on MT5, cTrader and MatchTrader; raw spread, no mark-up."),
    "eval_target_drawdown": ("modelled", WU, "Phase 1 10%, phase 2 5%; max DD 10% static incl. floating."),
    "eval_consistency_min_days_time_limit": ("ok", WU + " + wsfunded.com/en/faq (25 Dec)", "4 minimum trading days per phase; no time limit "
        "(CFDAUDIT4 CTX 'wsf'; help page, FAQ and challenge list all say trading days). Only the shop's plan box says 'Minimum "
        "profitable days 4': priced 24 Dec (CFDSWAP): 28.5K if >= 0.5% days per phase, 19.3K if also per payout, against 33.9K."),
    "daily_loss_limit": ("modelled", WU, "5% of floating equity with a trade open, else start-of-day closed balance."),
    "funded_drawdown_lock": ("modelled", WU, "10% static."),
    "payout_rules": ("modelled", WU, "First payout after 15 days, then every 10 days; 80%; min $100; account read-only "
                     "until paid (close trades first). Model: first 15, every 10, 4 days per payout (CTX 'wsf')."),
    "scaling_plan_contract_caps": ("modelled", "intercom.help/wsfunded/en/articles/8717472 + " + WU, "Ultra indices "
        "1:20. At most 70 index lots per idea on $100K (funded; FAQ). Max risk per trading idea 50% of daily DD (2.5%): bot risk 2.0% challenge / 1.25% funded, measured on the "
        "stop. SL required within 2 min of opening: bot places stop/target at the 60 s hold end. Growth (+25% after 15% in 3 months and 3 withdrawals) counted at $10K since 29 Dec."),
    "move_to_live_or_callup": ("ok", WU, "None in the Ultra spec."),
    "activity_inactivity": ("ok", WU, "Inactivity period 30 days; bot trades every US day."),
    "trading_hours_flat": ("ok", WSF, "Bot is intraday, flat 15:55 NY."),
    "news_rules": ("ok", "help.wsfunded.com (pages updated 14 Dec 2026)", "Funded only: no open/close within 4 min of red news (NFP, unemployment, Fed, "
                   "minutes, GDP, CPI, speeches, oil inventories); profit made in the window may be deducted, holding through is fine. Winning "
                   "exits 09:55-10:05 are zeroed in the model; other windows are rare."),
    "hold_time_microscalping_hft": ("modelled", "faq.wsfunded.com/en/articles/8772868", "Banned: HFT, trades <60 s, grid, "
        "arbitrage, hedge, latency, reverse, tick scalping, hyperactivity. Bot holds 60 s (InpMinHoldSec 60, v1.27 full 60 s)."),
    "copy_trading_limits": ("modelled", "faq.wsfunded.com/en/articles/8717214", "External copiers banned; bot runs natively."),
    "device_ip_vps": ("ok", WSF, "VPN/VPS allowed but discouraged; counts against you if harmful activity is found."),
    "stacking_gambling_rolling": ("ok", "faq.wsfunded.com/en/articles/8772868", "Banned list read; none applies."),
}

AF = "aifo.com/faq/"
AF2 = "aifo.com/challenges/two-step-challenge/"
REGISTER["AIFO 2-Step 100K (CFD bot)"] = {
    "malaysia_access": ("ok", "aifo.com/restricted-countries/", "Restricted list (US, Bangladesh, N. Korea, Syria, Grenada, "
                        "Chad, Belize, Antigua, Cape Verde, Tuvalu, Bouvet, Burundi, Cook Is., Eritrea, Sri Lanka, Fiji): no Malaysia."),
    "bots_own_strategy": ("ok", AF + "are-expert-advisors-allowed-at-aifo/ + aifo.com/trading-platform/", "EAs allowed if "
                          "private/custom; no public third-party EAs. Bot is Jx's own code."),
    "coordination_other_people": ("ok", AF + "what-trading-behaviors-are-prohibited/", "Only Jx; no account sharing."),
    "hedging_cross_account_firm_user": ("risk", AF + "are-expert-advisors-allowed-at-aifo/", "'No identical or substantially "
        "similar strategies across different accounts': ONE AIFO account only. Same EA at other firms is outside AIFO's accounts."),
    "account_caps": ("modelled", AF + "what-is-the-maximum-allocation-at-aifo/", "One account (above); firm cap $2M."),
    "purchase_limits_availability": ("ok", AF2, "On sale; 100K $449 (2nd account 10% off, not used)."),
    "fees_price_reset_activation": ("modelled", AF2, "$449, no activation fee; add-ons optional (not modelled)."),
    "commission": ("risk", "aifo.com (FAQ, spreads page, 541 posts searched 23 Dec: no figure anywhere)", "Index commission not published. $0: $25.9K/yr; "
                   "$8/lot RT: $4.7K (fails). Only the free-trial MT5 shows it."),
    "eval_target_drawdown": ("modelled", AF2, "8% then 5%; max loss 10% static."),
    "eval_consistency_min_days_time_limit": ("modelled", AF2 + " + " + AF + "how-do-consistency-scores-work-at-aifo/",
        "3 minimum trading days; 'Step accounts do not have a Consistency Score requirement'; no time limit."),
    "daily_loss_limit": ("modelled", AF + "what-is-the-aifo-daily-loss-limit/", "5% of the higher of previous close balance "
                         "or equity, incl. commission/swap."),
    "funded_drawdown_lock": ("modelled", AF2, "10% static on funded."),
    "payout_rules": ("modelled", AF2 + " + " + AF + "what-is-the-aifo-payout-buffer/", "First after 14 days, then biweekly, "
                     "80%; min $100; max $10,000 per request (not modelled; risk only in very big fortnights); trading "
                     "disabled during payout review; payout method = purchase method."),
    "scaling_plan_contract_caps": ("modelled", AF2, "Indices leverage up to 1:50 (2-Step page 'up to 1:100'); model sizes at "
        "1:20 (40% of 1:50, margin headroom). Scaling plan (x2 after 4 months + 4 payouts) counted at $10K since 29 Dec (FREEGROW), not at $100K."),
    "move_to_live_or_callup": ("ok", AF + "what-is-the-aifo-evaluation-account/", "All accounts simulated; none found."),
    "activity_inactivity": ("ok", AF + "why-can-my-aifo-account-be-frozen/", "21 days idle frozen, 30 closed; bot trades daily."),
    "trading_hours_flat": ("risk", AF + "what-trading-behaviors-are-prohibited/", "No trading within 30 min before market "
        "close: CFD closes 17:00 NY, bot flat 15:55 (ok on reading; wording loose). Weekend holding allowed."),
    "news_rules": ("risk", AF + "what-trading-behaviors-are-prohibited/", "US indices: no open/close ±5 min around Fed rate, "
        "FOMC minutes, NFP, advance GDP, CPI; 1st violation = excess profit confiscated. In bot hours only FOMC (14:00 NY): "
        "not modelled."),
    "hold_time_microscalping_hft": ("ok", "aifo.com challenges terms (render cfd82aifo)", "Scalping <1 min ≥50% of trades "
        "banned: bot holds ≥60 s and usually hours."),
    "copy_trading_limits": ("ok", AF + "are-expert-advisors-allowed-at-aifo/", "No copier; bot runs natively."),
    "device_ip_vps": ("ok", AF + "can-i-use-vpn-or-vps-at-aifo/", "VPN/VPS allowed with a fixed IP; personal device; "
                      "one MT5 login at a time."),
    "stacking_gambling_rolling": ("risk", "aifo.com terms (render cfd82aifo)", "Gambling = >40% margin in one instrument "
        "(model caps notional at 20x balance = 40% margin at 1:50, so never above; the EA must keep the same cap); one-sided betting ≥10 small positions "
        "(v1.28 split sends ≤ a few orders); account cycling banned (one account)."),
}

VF = "venusfunded.com/faq"
REGISTER["Venus Funded 1-Step 100K (CFD bot)"] = {
    "malaysia_access": ("ok", VF, "'We accept all countries.'"),
    "bots_own_strategy": ("ok", VF, "'EAs are allowed. You may use EAs that you set up to suit your own strategy.'"),
    "coordination_other_people": ("ok", VF, "Only Jx trades; group trading and account management services banned."),
    "hedging_cross_account_firm_user": ("risk", VF, "Bans hedging different accounts with other evaluation firms and "
        "opposite positions; the bot trades one direction everywhere (never opposite), so not triggered. Terms of Service "
        "page returns 'not found' (unread)."),
    "account_caps": ("modelled", VF, "One account priced. Multiple evaluations at once allowed; copiers between own "
                     "accounts allowed; merge up to $5M; one household/IP = one trader."),
    "purchase_limits_availability": ("ok", "venusfunded.com/ (configurator)", "On sale; 100K 1-Step $450 list."),
    "fees_price_reset_activation": ("modelled", "venusfunded.com/ + /offer", "$450 list (15% code not used); fee "
                                    "refund at first scale-up not modelled."),
    "commission": ("risk", "not on any public page", "$0: $50.3K/yr; $8/lot RT: $17.5K (still above the bar)."),
    "eval_target_drawdown": ("modelled", VF, "8% target; max loss 15% of initial on equity, static."),
    "eval_consistency_min_days_time_limit": ("modelled", VF, "'No, we do not have any consistency rules or hidden rules'; "
                                             "0 minimum days; unlimited time."),
    "daily_loss_limit": ("modelled", VF, "6% of initial below the higher of balance/equity at 17:00 NY (site table says "
                         "7%: stricter used)."),
    "funded_drawdown_lock": ("modelled", VF, "15% static from initial."),
    "payout_rules": ("modelled", VF, "First 14 days after the first funded trade, then every 14 days; 95%; min $100; "
                     "flat to request; 5 minimum trading days on funded (modelled per cycle)."),
    "scaling_plan_contract_caps": ("modelled", VF, "1:200; no lot limit; sizing cap 20x. Scaling +30% after 15% in 3 "
                                   "months not modelled (upside)."),
    "move_to_live_or_callup": ("ok", VF, "All accounts simulated."),
    "activity_inactivity": ("ok", VF, "One trade every 30 days; bot trades daily."),
    "trading_hours_flat": ("ok", VF, "Overnight/weekend holding allowed; bot flat 15:55 NY."),
    "news_rules": ("ok", VF, "Funded ±5 min red news: margin ≤25% of balance or profit removable (no breach). Bot "
                   "margin at 1:200 with a 20x notional cap ≤10%."),
    "hold_time_microscalping_hft": ("ok", VF, "HFT and tick scalping banned; bot holds ≥60 s, one trade a day."),
    "copy_trading_limits": ("ok", VF, "Copiers between own accounts allowed; bot runs natively."),
    "device_ip_vps": ("risk", VF, "No VPS/VPN statement found; one household/IP per trader. Run from one fixed machine."),
    "stacking_gambling_rolling": ("ok", VF, "Martingale/layering banned (bot uses neither); no lot limit monitored."),
}

CMC = "cmcmarketsfunded.com/rules + /terms-conditions + /payout-policy (render c91cmcfunded_n23)"
REGISTER["CMC Funded Direct 100K (CFD bot)"] = {
    "malaysia_access": ("risk", "cmcmarketsfunded.com, all public pages + sign-up form read 23 Dec", "Terms say the Restricted Jurisdictions list is 'published on the "
                        "Website', but no page shows one and the sign-up form asks no country. Take a screenshot at checkout."),
    "bots_own_strategy": ("ok", CMC, "'The Trader API, the MCP server, Expert Advisors, bots ... are allowed on every "
                          "account (General Terms 7.10).' Platform is Match-Trader: the bot needs a Trader API port."),
    "coordination_other_people": ("ok", CMC, "Only Jx trades; giving another person the login or API token is banned."),
    "hedging_cross_account_firm_user": ("ok", CMC, "Banned only as a scheme where one side's loss buys the other's pass; "
        "'positions that happen to be opposite is not enough'. The bot never trades opposite (poslink)."),
    "account_caps": ("modelled", CMC, "One account priced. Terms 3.12-3.13: more than one account allowed, no limit on "
                     "number or total size at present; identical trades, shared EA, shared IP 'never a breach on their own' (8.5)."),
    "purchase_limits_availability": ("ok", CMC, "On sale; Classic $99-$499 shown."),
    "fees_price_reset_activation": ("modelled", CMC + " /articles", "Direct 100K $549 official ($599 used in the run: "
                                    "conservative). Fee refunded at pass (modelled at the 1st payout)."),
    "commission": ("modelled", "cmcmarketsfunded.com/academy, spreads and trading costs (25 Dec)", "$25 per $1M of position value each way, on "
        "every symbol = 0.005% round trip (about 1.5 points on US100). Mark-up on some symbols is not published."),
    "eval_target_drawdown": ("modelled", CMC, "Direct: 10% target, 6% fixed max loss."),
    "eval_consistency_min_days_time_limit": ("modelled", CMC, "3 minimum trading days; no time limit; no consistency."),
    "daily_loss_limit": ("modelled", CMC, "4% of start-of-day equity, on equity (open loss counts)."),
    "funded_drawdown_lock": ("modelled", "Programme Rules PDF s.7 (data/public/cmc_funded_pdfs.txt.gz)", "'The same daily "
                             "and maximum loss limits apply in the Reward Stage': Direct 4% daily / 6% fixed, never moves."),
    "payout_rules": ("modelled", CMC, "Reward request from $50 once every rolling 24 h, 80%; no consistency, best-day, "
                     "profitable-day or win-rate test; 'gambling' is not a reason to refuse (11.9)."),
    "scaling_plan_contract_caps": ("modelled", CMC, "Leverage 1:10-1:500 same price; positions ≤70% of capacity "
                                   "(equity x leverage), ≤50% per market group; sizing cap 20x stays far inside."),
    "move_to_live_or_callup": ("ok", CMC, "Simulated only."),
    "activity_inactivity": ("ok", CMC, "'We do not close accounts for inactivity' (15.4)."),
    "trading_hours_flat": ("ok", CMC, "Overnight and weekend holding allowed; bot flat 15:55 NY."),
    "news_rules": ("ok", CMC, "News trading allowed (5.10)."),
    "hold_time_microscalping_hft": ("ok", CMC, "Latency/price-error abuse banned; bot holds ≥60 s, one trade a day."),
    "copy_trading_limits": ("ok", CMC, "Copy trading allowed."),
    "device_ip_vps": ("ok", CMC, "'Running your own Trading Tools on a server or VPS you control is not a breach'; VPN "
                      "to hide the country is."),
    "stacking_gambling_rolling": ("ok", CMC, "Recovery sequences monitored; no martingale: 1% risk, challenges 2% only while payouts lead fees (CFDHOUSE), back to 1% after losses. Terms 7.4.2: the published position limits are the only size limits enforced."),
}

# SAMEFIRM (29 Dec): bought once a payout has come; the first account stays Direct
REGISTER["CMC Funded Classic 10K (CFD bot)"] = {
    **REGISTER["CMC Funded Direct 100K (CFD bot)"],
    "account_caps": ("modelled", CMC, "One $10K account at a time; Terms 3.12-3.13: more than one allowed, no limit on number or total size at present."),
    "purchase_limits_availability": ("ok", CMC, "On sale: Classic $10K $99 (Direct $10K $149)."),
    "fees_price_reset_activation": ("modelled", "cmcmarketsfunded.com/payout-policy s.2", "$99; 'Your challenge fee is refunded automatically at the final pass' (modelled at the pass, not as a payout)."),
    "eval_target_drawdown": ("modelled", "Programme Rules PDF (data/public/cmc_funded_pdfs.txt.gz)", "8% then 5% on the same account, 'measured ... from the starting balance of that phase'; "
                             "maximum loss 10% 'set once from your starting balance'. Simulated with a fresh 10% in phase 2: careful."),
    "eval_consistency_min_days_time_limit": ("modelled", "Programme Rules PDF s.2-3", "3 separate trading days per phase (at least one trade each, day starts 00:00 UTC); no time limit; no consistency."),
    "daily_loss_limit": ("modelled", "Programme Rules PDF s.5", "5% of each day's starting equity, open positions count."),
    "funded_drawdown_lock": ("modelled", "Programme Rules PDF s.7", "'The same daily and maximum loss limits apply in the Reward Stage': 5% daily, 10% fixed, never moves."),
    "scaling_plan_contract_caps": ("modelled", CMC, "Leverage 1:10-1:500 at the same price, chosen at checkout and fixed: take 1:100. Positions at most 70% of capacity, 50% per market group; the bot's 20x is 20%."),
    "stacking_gambling_rolling": ("ok", CMC, "Fixed 2.4% planned loss a trade, one trade a day, no size-up after losses. Terms 7.4.2: the published position limits are the only size limits enforced."),
}


# CFDRESCUE2 (2026-12-22): FXIFY Pass Now Pay Later and Blueberry 1-Step Classic, official pages (renders cfdr4new, cfd70,
# cfd71, rsc1-rsc4). Run settings: FXIFY sizing 4, challenge 0.75% / funded 0.5%, keep 2% in the account at payouts;
# Blueberry sizing 8, challenge 0.75% / funded 0.75%.
FXF = "fxify.com/faqs/all-faqs/"
REGISTER["FXIFY Pass Now Pay Later 1-Step 100K (CFD bot)"] = {
    "malaysia_access": ("ok", "fxify.com/pass-now-pay-later (footer)", "Restricted list (US, Vietnam, Kenya, ...) omits Malaysia."),
    "bots_own_strategy": ("ok", "fxify.com/pass-now-pay-later", "'EAs Permitted: use Expert Advisors within FXIFY's trading "
                          "rules'. 'Pass your challenge' services banned (prohibited-strategies page); bot is Jx's own."),
    "coordination_other_people": ("ok", "fxify.com/fxifys-prohibited-strategies", "Group hedging / third-party passing banned; only Jx."),
    "hedging_cross_account_firm_user": ("ok", "fxify.com/fxifys-prohibited-strategies", "Bans offsetting positions across "
        "accounts (reverse/group hedging). Same direction everywhere is not offsetting."),
    "account_caps": ("ok", FXF + "pass-now-pay-later-plan-what-is-the-max-allocation", "1 account per size, up to 5; book uses one 100K."),
    "purchase_limits_availability": ("ok", "fxify.com/pass-now-pay-later", "On sale: $5 entry, $569 activation at pass (100K)."),
    "fees_price_reset_activation": ("modelled", FXF + "pass-now-pay-later-plan-how-does-this-plan-work", "$5 + $569 on pass."),
    "commission": ("ok", "fxify.com/faqs/all-faqs/do-you-charge-commissions (23 Dec)", "All-In feed: no commission on indices. Raw feed: $6/lot. Choose All-In at checkout; "
                   "its spread is wider (amount unread)."),
    "eval_target_drawdown": ("modelled", FXF + "pass-now-pay-later-plan-what-are-the-rules", "5% target; 8% trailing on the "
                             "closed-balance high-water mark, locks at start at +8%."),
    "eval_consistency_min_days_time_limit": ("ok", "fxify.com/pass-now-pay-later", "No minimum days, no time limit, no consistency rule."),
    "daily_loss_limit": ("modelled", FXF + "pass-now-pay-later-plan-what-are-the-rules", "4% of previous day's 17:00 EST balance."),
    "funded_drawdown_lock": ("modelled", FXF + "how-do-withdrawals-affect-drawdown-on-1-2-phase-standard-and-pass-now-pay-later-plans",
        "Locks at the starting balance at +8% or when a payout is processed; full withdrawal forfeits: keep 2% (modelled)."),
    "payout_rules": ("modelled", FXF + "pass-now-pay-later-plan-when-can-i-withdraw", "On demand after 7 days >= 0.5% each "
                     "payout; min $50; 90% split; KYC + Rise account + contract."),
    "scaling_plan_contract_caps": ("modelled", FXF + "what-are-the-rules-for-the-assessment-account", "Indices 10:1 (assessment "
        "FAQ; PNPL page says 30:1 generic): sizing 4. Funded 1% max risk per symbol per day incl. floating: funded risk 0.5%."),
    "move_to_live_or_callup": ("ok", "fxify.com/pass-now-pay-later", "None stated."),
    "activity_inactivity": ("ok", "fxify.com/faqs/rules/page/3", "60 days without a trade breaches; bot trades daily."),
    "trading_hours_flat": ("ok", FXF + "pass-now-pay-later-plan-can-i-hold-trades-over-the-weekend", "No weekend holding; "
        "Friday auto-close 15:45 EST. Bot flat 15:55: set the EA's Friday flat time to 15:44 at FXIFY (mechanical)."),
    "news_rules": ("risk", "fxify.com/pass-now-pay-later", "'News trading restricted two minutes before and after applicable "
        "news releases'. 10:00 releases and FOMC 14:00 can fall inside an open bot trade: not modelled."),
    "hold_time_microscalping_hft": ("ok", "fxify.com/fxifys-prohibited-strategies", "HFT banned; one trade a day. 12% of "
        "trades stop out within 2 min (2024-26 bars), all losers, 0% of profit."),
    "copy_trading_limits": ("ok", FXF + "is-copy-trading-allowed", "Copying between own FXIFY accounts and out to other accounts allowed."),
    "device_ip_vps": ("ok", "fxify.com/faqs/all-faqs/what-are-your-ip-rules (23 Dec)", "'You are free to use different IPs and different devices.' Only several users on one IP or computer are checked."),
    "stacking_gambling_rolling": ("ok", "fxify.com/fxifys-prohibited-strategies", "'YOLO'/high-risk gambling banned "
        "(discretionary). Fixed 0.5-0.75% risk, 0.4 x leverage, no size-up after losses."),
}
BBH = "help.blueberryfunded.com/en/articles/"
REGISTER["Blueberry 1-Step Classic 100K (CFD bot)"] = {
    "malaysia_access": ("ok", BBH + "9550574", "Restricted list (Australia, US, Russia, ...) omits Malaysia."),
    "bots_own_strategy": ("risk", BBH + "9550892", "EA must be self-built ('you wrote the code yourself... not commissioned'), "
        "run your own strategy, AND be disclosed to support and approved before the first trade. Jx's EA was written with "
        "an AI assistant to his spec: whether that is 'self-built' is Jx's call; disclosure is mandatory."),
    "coordination_other_people": ("ok", BBH + "9714626", "Third-party copy trading/account management banned; only Jx."),
    "hedging_cross_account_firm_user": ("ok", BBH + "9714626", "Bans opposing positions across accounts/platforms; the bot "
                                        "is one direction everywhere."),
    "account_caps": ("ok", BBH + "9774387", "One account per household IP; book uses one 100K."),
    "purchase_limits_availability": ("risk", "blueberryfunded.com/challenges (404 on 22 Dec)", "Fee $605 from the 17 Dec "
                                     "listing, not re-read."),
    "fees_price_reset_activation": ("modelled", "17 Dec listing", "$605."),
    "commission": ("ok", "help.blueberryfunded.com/en/articles/9715159-trading-commissions", "$7/lot is charged on FX pairs and gold; "
        "no index commission listed."),
    "eval_target_drawdown": ("modelled", BBH + "12076313", "10% target, 6% static max."),
    "eval_consistency_min_days_time_limit": ("modelled", BBH + "12076313/12076437", "3 active days >= 0.5% equity profit; no "
                                             "consistency rule; no time limit."),
    "daily_loss_limit": ("modelled", BBH + "12076313", "4%, higher of end-of-day equity or balance."),
    "funded_drawdown_lock": ("modelled", BBH + "12076313", "6% static."),
    "payout_rules": ("modelled", BBH + "9550911", "First reward 14 days after the first funded trade, then 14 days after each "
                     "approval; 80%; 3 active days >= 0.5% per cycle (engine min_pd)."),
    "scaling_plan_contract_caps": ("modelled", BBH + "12076313/14072474", "Indices 1:10, sizing 8 (no lot-size or margin-share "
        "rule on post-12-Mar accounts). Funded 1.5% per trade idea, live floating, hard breach: funded risk 0.75%."),
    "move_to_live_or_callup": ("ok", BBH + "12076313", "None stated."),
    "activity_inactivity": ("ok", BBH + "12076313", "30 inactivity days; bot trades daily."),
    "trading_hours_flat": ("ok", BBH + "12076313", "Weekend trading allowed; bot flat 15:55 daily."),
    "news_rules": ("modelled", BBH + "9715375", "No open/close (stop hits count) within 2 min of red news, both stages; profit removed, 3 in one payout "
                   "request void it. The bot sits out red-news days, as priced."),
    "hold_time_microscalping_hft": ("risk", BBH + "9714626", "Tick scalping banned (no time given). 12% of trades stop out "
        "within 2 min, all losers, 0% of profit."),
    "copy_trading_limits": ("ok", BBH + "12076313", "Copying between own accounts allowed; third-party copying banned."),
    "device_ip_vps": ("ok", BBH + "9774387", "Static VPN/VPS allowed; one household per IP; run from Jx's PC."),
    "stacking_gambling_rolling": ("ok", BBH + "9714626", "All-in trading, one-sided betting, lot-size limits removed from "
                                  "the prohibited list for accounts bought from 12 Mar 2026."),
}
REGISTER["Blueberry Flex 1-Step 100K (CFD bot)"] = {**REGISTER["Blueberry 1-Step Classic 100K (CFD bot)"],   # CFDVERIFY, 23 Dec 2026
    "purchase_limits_availability": ("ok", BBH + "16390472", "On sale since 17 Aug 2026, $5K-$100K."),
    "fees_price_reset_activation": ("modelled", BBH + "15285827", "$835 list; one reset per account within 7 days: challenge $585, "
        "funded $1,670 (starts funded again). Reset fee not refundable."),
    "eval_target_drawdown": ("modelled", BBH + "16390472", "12% target, 12% static loss limit on equity."),
    "eval_consistency_min_days_time_limit": ("modelled", BBH + "16390472/16387798", "None. If one trade makes over 60% of the target (7.2%), 4 profitable "
        "days before the first payout: impossible at 0.75% risk and 8x target (6%)."),
    "daily_loss_limit": ("modelled", BBH + "16390472", "3% from the higher of opening balance or equity."),
    "funded_drawdown_lock": ("modelled", BBH + "16390472", "12% static."),
    "payout_rules": ("modelled", BBH + "16387798", "Every 14 days, 85%, minimum 1% of the account."),
    "scaling_plan_contract_caps": ("modelled", BBH + "16390472", "Indices 1:10, sizing 8. Live loss of 1% on one idea closes the trade (2nd time closes the account), "
        "both stages: risk 0.75%, reached on 0.03% of trades. Growth (+25% after 10% in 3 months and 4 payouts, article 9762548) counted at $10K since 29 Dec."),
    "trading_hours_flat": ("ok", BBH + "16390472", "No weekend holding; bot flat 15:55 daily."),
    "news_rules": ("modelled", BBH + "16390472", "No open/close within 5 min of red news or an unscheduled market-moving event, losers count too; three strikes for "
        "life close the account. The bot sits out red-news days; unscheduled events cannot be modelled."),
    "hold_time_microscalping_hft": ("ok", BBH + "9714626", "Tick scalping = consistently tiny targets; the bot aims for 8x its stop. No minimum hold time."),
}
REGISTER["Blueberry Prime 2-Step 100K (CFD bot)"] = {**REGISTER["Blueberry Flex 1-Step 100K (CFD bot)"],   # CFDPLUS, 23 Dec 2026
    "purchase_limits_availability": ("ok", BBH + "12136509", "$2.5K-$200K, current terms since 17 Aug 2026."),
    "fees_price_reset_activation": ("modelled", BBH + "15285827", "$812 list (50K $406, 200K $1,462); one reset per account within 7 days: phase 1 $568, phase 2 $812, funded $1,624."),
    "eval_target_drawdown": ("modelled", BBH + "12136509/12136586", "8% then 6%; 10% static on equity."),
    "eval_consistency_min_days_time_limit": ("ok", BBH + "12136509/12136639", "No consistency rule, no time limit; the 3 active days apply per reward cycle."),
    "daily_loss_limit": ("modelled", BBH + "12136586", "4% of the initial balance from the higher of opening balance or equity."),
    "funded_drawdown_lock": ("modelled", BBH + "12136586", "10% static; does not rise with profit."),
    "payout_rules": ("modelled", BBH + "12136624/12136639", "Every 14 days, 80%, 3 days of at least 0.5% closed profit inside the cycle (days do not carry over). "
        "A 'risk limit adjustment' (1% per idea, 30% best day) may be applied to any funded account by email: not modelled."),
    "scaling_plan_contract_caps": ("modelled", BBH + "12136509/9762548", "Indices 1:10, sizing 8. No risk-per-idea limit, no lot limit. Scaling +25% per 3 months (10%, 4 payouts) counted at $10K since 29 Dec."),
    "news_rules": ("modelled", BBH + "12140938", "Only OPENING within 2 minutes of a scheduled high-impact release is banned; closing and stops always allowed. The bot opens at 09:35."),
}
TTP = "tentrade.com/wp-content/uploads/2026/06/funded-trader-2026.pdf"
REGISTER["TenTrade TenEdge Instant 100K (CFD bot)"] = {
    "malaysia_access": ("ok", "tentrade.com/wp-content/uploads/2026/11/Banned-Jurisdictions-2026-4.pdf", "Banned list (USA, "
                        "Russia, Iran, Myanmar, ...) omits Malaysia."),
    "bots_own_strategy": ("ok", TTP, "'EAs are allowed on Instant/Live accounts but not on evaluation accounts.' Instant only."),
    "coordination_other_people": ("ok", "tentrade.com/wp-content/uploads/2026/04/Funded-Terms-2026.pdf", "Hedging between "
        "accounts of any participant banned; only Jx trades; no offsetting positions."),
    "hedging_cross_account_firm_user": ("ok", "tentrade.com/wp-content/uploads/2026/04/Funded-Terms-2026.pdf", "Bans offsetting "
        "positions across TenTrade or other brokers' accounts, own or others'. Bot trades the same direction everywhere."),
    "account_caps": ("ok", TTP, "No account cap stated; book uses one 100K."),
    "purchase_limits_availability": ("ok", "tentrade.com/en/trade/funded-accounts/tenedge-instant/", "On sale: Legend 100K $3,200."),
    "fees_price_reset_activation": ("modelled", "tentrade.com/en/trade/funded-accounts/tenedge-instant/", "$3,200 one-time; a "
        "breached account is lost, a new one is bought."),
    "commission": ("risk", "not read", "Funded-account index commission/spread not published on the pages read; model cost only."),
    "eval_target_drawdown": ("ok", TTP, "No evaluation (instant). Overall drawdown 7% of starting balance (static)."),
    "eval_consistency_min_days_time_limit": ("ok", TTP, "No consistency, profit-score or 3-minute rule; no time limit."),
    "daily_loss_limit": ("modelled", TTP, "3% from starting equity at the 00:00 GMT+3 rollover."),
    "funded_drawdown_lock": ("modelled", TTP, "7% static from starting balance; account reset to start after each payout (modelled)."),
    "payout_rules": ("modelled", TTP, "Every 15 days (early at +10% after 5 active days); 10 minimum trading days at 100K; 70% "
        "split; payout capped at 10% of size, profit above forfeited and account reset."),
    "scaling_plan_contract_caps": ("modelled", "tentrade.com/en/trade/funded-accounts/tenedge-instant/", "Leverage 1:100 stated "
        "for forex/oil/gold only; index leverage unread: verdict = lower of sizing 4 and 12. Max 5 open positions (bot uses 1)."),
    "move_to_live_or_callup": ("ok", TTP, "Optional scaling instead of a payout; not used."),
    "activity_inactivity": ("ok", TTP, "30 days inactivity breaches; bot trades daily."),
    "trading_hours_flat": ("ok", TTP, "Overnight and weekend holding allowed; bot is flat by 15:55 NY."),
    "news_rules": ("ok", TTP, "'Permitted to engage in news trading without any restrictions.'"),
    "hold_time_microscalping_hft": ("risk", TTP, "'Ultra-fast scalping (1 minute)' prohibited (no minimum holding time "
        "otherwise). About 12% of bot trades stop out within 2 minutes, all losers: the EA's InpMinHoldSec=60 mode avoids them but was not priced for TenTrade "
        "(figures here are without it)."),
    "copy_trading_limits": ("ok", TTP, "Copy trading restrictions apply to 2-Phase accounts; the bot runs on each account directly."),
    "device_ip_vps": ("risk", "not read", "Device/IP/VPS policy not stated in the PDFs read. Run on Jx's own PC."),
    "stacking_gambling_rolling": ("risk", TTP, "No payout 'where profit targets are achieved primarily through one or a few "
        "oversized ... trades'; all-in and abnormal lot increases banned (discretionary). Fixed 0.5% risk, 0.4 x leverage, no "
        "size-up; the strategy's profits do come from a minority of large winners."),
}

AUD = "audacity.capital/terms-and-conditions/"
AUD1 = "audacity.capital/ability-one/"
AUDKC = "audacity.capital/knowledge-center/trading-guidelines/"
REGISTER["Audacity Ability One 100K (CFD bot)"] = {
    "malaysia_access": ("ok", "audacity.capital footer (23 Dec)", "Not available in 'Syria, Iran, Venezuela and North Korea' and where local law forbids; US only via DXtrade. Malaysia not named."),
    "bots_own_strategy": ("risk", AUD, "Ability One page: 'EAs Allowed'. T&C ban 'Third-party Expert Advisors: running an EA, "
        "bot or algorithm that you did not personally build'. The EA is Jx's own build (written for him), not bought or shared."),
    "coordination_other_people": ("ok", AUD, "Copy trading and third-party account management banned; only Jx trades."),
    "hedging_cross_account_firm_user": ("ok", AUD, "Bans opposing positions on the same instrument within or across accounts; "
        "the bot trades the same direction everywhere."),
    "account_caps": ("ok", AUD1, "Funded purchase up to $100,000; book uses one 100K."),
    "purchase_limits_availability": ("ok", AUD1, "On sale: Ability One 100K $549 list ($439 at the current 20% offer)."),
    "fees_price_reset_activation": ("modelled", AUD1, "$549 one-time (list price modelled); a breached account is lost."),
    "commission": ("modelled", "audacity.capital/trading-assets (23 Dec) + its published read-only MT5 login (26 Dec)", "TECH100 $5 per lot per side; "
                   "contract size 10, so $10 round trip = 1 point. At most 10 lots per order."),
    "eval_target_drawdown": ("modelled", AUD1, "10% target, 6% static maximum drawdown."),
    "eval_consistency_min_days_time_limit": ("modelled", AUD, "No consistency in the evaluation; no minimum days; no time limit."),
    "daily_loss_limit": ("modelled", AUD1, "3% static daily drawdown."),
    "funded_drawdown_lock": ("modelled", AUD1, "Funded 3% daily / 6% static from initial balance."),
    "payout_rules": ("modelled", AUD, "Bi-weekly payouts; consistency score (best day / profit) <= 50% in the funded stage; "
        "split up to 90% (75% (85% when the profit is 10% or more, own page read 26 Dec) modelled). Funded risk 0.5% keeps a day under the 5%-of-size guard."),
    "scaling_plan_contract_caps": ("modelled", AUDKC, "Indices 1:100 on Ability One challenge and funded (read by Jx on the "
        "Knowledge Center, 22 Dec); sizing 0.4 x 100 = 40 because of the lot-size-abuse clause."),
    "move_to_live_or_callup": ("ok", "audacity.capital/knowledge-center/general/", "Scaling doubles the account; no trading "
        "while doubling/payout is processed (bot pauses; not modelled, minor)."),
    "activity_inactivity": ("ok", AUD, "30 consecutive days without trading ends the account; bot trades daily."),
    "trading_hours_flat": ("ok", AUD1, "Weekend holding allowed; bot is flat by 15:55 NY. Weekend-gap exploitation banned (n/a)."),
    "news_rules": ("ok", AUD1, "News trading allowed; 'one-sided bets placed ahead of news purely for the spike' banned; the bot "
        "enters at 09:35 by a fixed rule, not ahead of releases."),
    "hold_time_microscalping_hft": ("risk", AUDKC, "Trades of two minutes or less 'or resembling arbitrage' are reviewed by the "
        "Risk Team; T&C define tick scalping as repeated <=2-minute trades for tiny moves. About 12% of bot trades stop out "
        "inside 2 minutes (losers, one trade a day, 8S target). EA hold mode is 60 s, not 120 s."),
    "copy_trading_limits": ("ok", AUD, "Copy trading banned; the bot runs on the account directly, no trade copier."),
    "device_ip_vps": ("risk", AUDKC, "'Are VPN and VPS permitted?' answer collapsed on the page read. Run on Jx's own PC."),
    "stacking_gambling_rolling": ("risk", AUD, "Lot-size abuse, 'uncritical directional trading' and 'gambling behaviour' are "
        "discretionary bans. Fixed risk, 0.4 x leverage, no size-up."),
}

# SAMEFIRM (29 Dec): the $10K plan at Audacity. Its page was read twice on 29 Dec
AUD2 = "audacity.capital/two-step-prop-firm-ability-challenge/ (29 Dec)"
REGISTER["Audacity Ability Challenge 2-Step 10K (CFD bot)"] = {
    **REGISTER["Audacity Ability One 100K (CFD bot)"],
    "bots_own_strategy": ("risk", AUD2 + " + " + AUD, "'Can I use Expert Advisors (EAs) or copy trading? Yes. Both are allowed'. T&C ban EAs 'that you did not personally build'. The EA is Jx's own build (written for him)."),
    "account_caps": ("ok", AUD2, "Up to $200K on this programme; one $10K account."),
    "purchase_limits_availability": ("ok", AUD2, "On sale: $10K $79 list ($68 with the 14% code shown on the page). ID check required."),
    "fees_price_reset_activation": ("modelled", AUD2, "$79 one-time; back with the first payout if that payout is larger than the fee."),
    "eval_target_drawdown": ("modelled", AUD2, "Phase 1: 10% target, 15% maximum loss. Phase 2: 5% target, 10% maximum loss. Static."),
    "eval_consistency_min_days_time_limit": ("modelled", AUD2, "4 trading days in each phase, no time limit, no consistency rule."),
    "daily_loss_limit": ("modelled", AUD2, "7.5% in phase 1, 5% in phase 2 and when funded, from the higher of balance and equity at server midnight."),
    "funded_drawdown_lock": ("modelled", AUD2, "Funded 5% daily, 10% static."),
    "payout_rules": ("modelled", AUD2, "First payout 14 days after the first trade on the live account, then every two weeks; 75%, 85% if more than 10% is withdrawn within 30 days. No consistency rule on this programme."),
    "scaling_plan_contract_caps": ("modelled", AUDKC, "Indices 1:100 on both Ability programmes, challenge and funded (read by Jx, 22 Dec); the bot's 20x is 20% of the margin. At most 10 lots an order. "
                                   "Growth counted: 2.5% in each of three months and one payout double the account (knowledge-center/general)."),
    "activity_inactivity": ("ok", AUDKC, "Inactivity limit six months on all programmes (29 Dec)."),
    "copy_trading_limits": ("ok", AUD2, "Allowed on this programme; the bot needs none."),
    "device_ip_vps": ("ok", AUDKC, "VPS allowed for EAs (read 29 Dec)."),
    "stacking_gambling_rolling": ("risk", AUD, "'Lot size abuse' (disproportionately large for the account) and 'excessive risk-taking' are discretionary bans. Fixed 2.4% planned loss, position usually 16-17x the account, never larger after a loss."),
}

# GROWNEXT (30 Dec): the bigger sizes of the same programme, bought after one year from payouts. Same page, same percentages.
REGISTER["Audacity Ability Challenge 2-Step 25K, 50K, 100K (CFD bot)"] = {
    **REGISTER["Audacity Ability Challenge 2-Step 10K (CFD bot)"],
    "account_caps": ("ok", AUD2, "Up to $200K on this programme; one account at a time, $100K at most."),
    "purchase_limits_availability": ("ok", AUD2, "On sale: $25K $195, $50K $329, $100K $549. ID check required. To be read again before any purchase."),
    "fees_price_reset_activation": ("modelled", AUD2, "$195 / $329 / $549 one-time; back with the first payout if that payout is larger than the fee."),
    "payout_rules": ("modelled", AUD2, "First payout 14 days after the first trade on the live account, then every two weeks; 75%, 85% if more than 10% is withdrawn within 30 days. No payout cap in the terms, "
                                       "prohibited practices or programme pages (saved pages, 30 Dec); its homepage names traders with $2,850 to $43,576 (own claim)."),
    "scaling_plan_contract_caps": ("modelled", AUDKC, "Indices 1:100 at every size; at most 10 lots an order: the bot's $100K trade is 5.7 to 6.2 lots. Growth by scaling not counted at these sizes."),
    "stacking_gambling_rolling": ("risk", AUD, "'Lot size abuse' (disproportionately large for the account) and 'excessive risk-taking' are discretionary bans and matter more here: payouts are typically $8,000 to $10,000. "
                                                "Same 2.4% planned loss and 16-17x as at $10K. Half the size: docs/jx_runs/grownext_half_20261230.txt."),
}

# CFDKEEP2 (23 Dec): the $200K size has the same page, percentages and rules as the 100K; only the price differs.
_FX1 = "FXIFY Pass Now Pay Later 1-Step 100K (CFD bot)"
_FX2 = "FXIFY Pass Now Pay Later 1-Step 200K (CFD bot)"
REGISTER[_FX2] = dict(REGISTER[_FX1])
for _c, _st, _tx in (
    ("fees_price_reset_activation", "modelled", "$5 + $1,029 on pass (official PNPL page and FAQ)."),
    ("purchase_limits_availability", "ok", "On sale: $5 entry, $1,029 activation at pass (200K)."),
    ("commission", "modelled", "Passes at 0-3 points extra round-trip spread and at $6/lot (raw feed, third-party figure): CFDKEEP2."),
):
    REGISTER[_FX2][_c] = (_st, REGISTER[_FX1][_c][1], _tx)

# CFDNEWS2 (23 Dec): news rules priced by sitting out red USD news days (EA InpNewsHold).
_BB = "Blueberry 1-Step Classic 100K (CFD bot)"
REGISTER[_BB]["news_rules"] = ("modelled", BBH + "9715375", "No open, close, stop/target hit or order change within 2 minutes of red news "
    "(US100: USD news); 3+ in a payout request voids it and resets the account. Bot skips those days; JOLTS/CB/UMich dates are estimates.")
REGISTER[_BB]["bots_own_strategy"] = ("ok", "Jx, 23 Dec 2026", "Jx reports that Blueberry approves the bot (AI-written code disclosed). Written reply not "
    "seen by us; rule 9550892 requires consent before the first trade.")
for _k in (_FX1, _FX2):
    REGISTER[_k]["news_rules"] = ("modelled", "fxify.com/pass-now-pay-later", "Restricted 2 minutes each side of 'applicable' news; bot skips red USD days.")
REGISTER[_FX2]["commission"] = ("risk", REGISTER[_FX1]["commission"][1], "With news days skipped it passes only on the All-In (commission-free) feed "
    "and up to about 1 point of extra spread; fails at $6/lot. Whether Pay Later offers All-In is unread.")

# CFDNEWS3 (23 Dec): FXIFY trades every day; only ~4 trades a year close inside a news window, all losers.
for _k in (_FX1, _FX2):
    REGISTER[_k]["news_rules"] = ("risk", "fxify.com/pass-now-pay-later", "Restricted 2 minutes each side of 'applicable' news; penalty not stated and not among the "
        "FAQ's three account-failing rules. 12 of 727 trades (2024-26) exit in a window, all losers. Stress (each one kills the account): 200K $12,452/yr.")
REGISTER[_FX2]["commission"] = ("modelled", REGISTER[_FX1]["commission"][1], "Passes at 0-3 points extra round-trip spread and at $6/lot (raw feed, third-party figure): CFDNEWS3.")
# CFDBIG2 (23 Dec): two more CFD firms; rules from the firms' own pages through web search of those sites (23 Dec) and the 17 Dec page render.
_FT, _BF = "ftmo.com/en/", "help.brightfunded.com/en/articles/"
REGISTER["FTMO 2-Step Swing 100K (CFD bot)"] = {
    "malaysia_access": ("ok", _FT + "faq/who-can-join-ftmo", "Restricted-country list does not name Malaysia."),
    "bots_own_strategy": ("ok", _FT + "faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use", "'algorithmic trading or EAs' allowed; under 2,000 server requests a day; warning only about third-party EAs."),
    "coordination_other_people": ("ok", _FT + "forbidden-trading-practices", "Only Jx trades; no third party."),
    "hedging_cross_account_firm_user": ("risk", _FT + "forbidden-trading-practices", "No opposite positions across accounts or 'other operators/providers'. Bots linked, never opposite."),
    "account_caps": ("modelled", _FT + "faq/how-many-accounts-can-i-have", "One account priced; $400,000 in total per trader or strategy."),
    "purchase_limits_availability": ("ok", _FT + "2-step-challenge", "On sale."),
    "fees_price_reset_activation": ("modelled", _FT + "2-step-challenge", "EUR 540 list ($594) in every figure; EUR 432 on sale now; fee back with the first reward."),
    "commission": ("modelled", _FT + "blog/zero-commissions-on-indices", "$0 on indices; +1 and +2 points of extra cost shown."),
    "eval_target_drawdown": ("modelled", _FT + "comparison-table", "10% then 5%; max loss 10%, static."),
    "eval_consistency_min_days_time_limit": ("modelled", _FT + "trading-objectives", "4 trading days a phase, no time limit; the best-day rule is for other products."),
    "daily_loss_limit": ("modelled", _FT + "trading-objectives", "5% of the start size from the midnight balance (from 17 Dec 2026 in selected countries, not named: Swing has 3% and a 6% second target. Never reached at 0.75%; the $10K sizes of 2.3-2.4% lose 4-6% of the profit there, docs/jx_runs/firms10k_extras_20261229.txt)."),
    "funded_drawdown_lock": ("modelled", _FT + "comparison-table", "10% static."),
    "payout_rules": ("modelled", _FT + "faq/how-do-i-withdraw-my-profits", "14 days after the first trade, 80%."),
    "scaling_plan_contract_caps": ("modelled", _FT + "blog/a-few-answers-to-your-questions", "Swing: indices 1:15; sizing capped at 6x. Scaling plan (+25% and 90% after 4 months, 10%, 2 rewards) counted at $10K since 29 Dec. Standard type: 1:50, but no US news trades once funded; a choice at $10K (docs/PREREG_SAMEFIRM_20261229.md)."),
    "move_to_live_or_callup": ("ok", _FT + "faq/ftmo-account", "Simulated accounts."),
    "activity_inactivity": ("ok", "FTMO Challenge T&C (12 Oct 2026)", "One trade every 30 days; bot trades daily."),
    "trading_hours_flat": ("ok", _FT + "faq/what-is-the-swing-account-type-and-how-does-it-work", "Holding allowed; bot flat 15:55 New York."),
    "news_rules": ("ok", _FT + "faq/can-i-trade-news", "Swing has no news rule. Standard: any fill, stops included, within 2 minutes of news can end a funded account: use Swing."),
    "hold_time_microscalping_hft": ("ok", _FT + "forbidden-trading-practices", "One trade a day."),
    "copy_trading_limits": ("ok", _FT + "forbidden-trading-practices", "Bot runs natively on one FTMO account."),
    "device_ip_vps": ("ok", _FT + "faq/can-i-travel-or-use-vpn-vps", "VPS/VPN generally allowed outside the US."),
    "stacking_gambling_rolling": ("risk", _FT + "forbidden-trading-practices", "'overleveraging, overexposure, one-sided bets, account rolling' at its own judgement. Reviews: one buyer of many challenges refused at payout, one warned for one-sided betting. "
                                  "Use 0.75%, one account, stop after three failed challenges."),
}
REGISTER["BrightFunded 2-Step Bright 100K (CFD bot)"] = {
    "malaysia_access": ("ok", _BF + "9286630", "Restricted: Cuba, Iran, North Korea, Syria, Vietnam, Pakistan."),
    "bots_own_strategy": ("ok", _BF + "18450320", "EAs allowed on MT5 (not on DXtrade); no HFT, tick scalping, grid or arbitrage."),
    "coordination_other_people": ("ok", _BF + "9436443", "Only the owner may use the account."),
    "hedging_cross_account_firm_user": ("ok", _BF + "9680850", "No hedging across accounts, prop firms or platforms (soft breach first, then hard); the linked bots are never opposite."),
    "account_caps": ("modelled", _BF + "18450320", "One account priced; $400,000 funded per trader (help article 9241621)."),
    "purchase_limits_availability": ("ok", "brightfunded.com/2-step-bright", "On sale, $5K to $200K."),
    "fees_price_reset_activation": ("modelled", "price read 17 Dec", "$524.70 for 100K."),
    "commission": ("modelled", _BF + "9268221", "Indices $0."),
    "eval_target_drawdown": ("modelled", _BF + "18450320", "8% then 5%; 8% static."),
    "eval_consistency_min_days_time_limit": ("modelled", _BF + "18450320", "3 profitable days a phase (taken as 0.5% each); no consistency rule."),
    "daily_loss_limit": ("modelled", _BF + "18450320", "4% of the start size below the higher of balance and equity at the daily reset."),
    "funded_drawdown_lock": ("modelled", _BF + "18450320", "8% static."),
    "payout_rules": ("modelled", _BF + "18450320", "14 days after the first funded trade, every 14 days, 80%, no buffer or minimum."),
    "scaling_plan_contract_caps": ("modelled", _BF + "9268380", "Indices 1:20 in challenge and funded; sizing capped at 8x. Growth (+30% per fixed 4 months, article 9268774) counted at $10K since 29 Dec. Not counted: 15% of the challenge profit after 10% on the funded account (article 13367202, must be asked for): +8-10%."),
    "move_to_live_or_callup": ("ok", _BF + "18450320", "Simulated accounts."),
    "activity_inactivity": ("ok", _BF + "18450320", "One trade every 30 days."),
    "trading_hours_flat": ("ok", _BF + "18450320", "Bot flat 15:55 New York."),
    "news_rules": ("modelled", _BF + "9241694", "Funded: profit of a trade opened or closed within 5 minutes of news is removed (soft breach); wins closed 09:55-10:05 on news days count zero."),
    "hold_time_microscalping_hft": ("ok", _BF + "18450320", "One trade a day."),
    "copy_trading_limits": ("ok", _BF + "9241709", "Copying from other people banned; the bot is Jx's own."),
    "device_ip_vps": ("ok", _BF + "9436443", "VPN/VPS permitted when the owner trades."),
    "stacking_gambling_rolling": ("risk", "brightfunded.com/terms-and-conditions", "Asks for normal, steady position sizes. Reviews (Prop Firm Match 4.4 from 146) praise fast payouts, but several funded accounts were ended for unexplained 'internal risk'; Trustpilot page flagged for soliciting reviews."),
}

# EXTRAS (29 Dec): the stronger versions, bought only from payouts already received (docs/PREREG_EXTRAS_20261229.md)
REGISTER["FTMO 2-Step Standard 10K, later accounts (CFD bot)"] = {
    **REGISTER["FTMO 2-Step Swing 100K (CFD bot)"],
    "account_caps": ("modelled", _FT + "faq/how-many-accounts-can-i-have", "One $10K account at a time; $400,000 in total per trader or strategy."),
    "fees_price_reset_activation": ("modelled", _FT + "2-step-challenge", "$98 for Swing or Standard; fee back with the first reward. Bought only once $882 ahead at FTMO."),
    "daily_loss_limit": ("modelled", _FT + "trading-objectives", "5% of the start size from the midnight balance; with the 3% limit and 6% second target of some countries 3,534 / 3,914 a year instead of 3,891 / 4,150 "
                         "(docs/jx_runs/extras_ftmo3_20261229.txt)."),
    "payout_rules": ("modelled", _FT + "faq/how-do-i-withdraw-my-profits", "14 days after the first trade, 80%; opening of the next account 1-4 business days (4 in the slow case)."),
    "scaling_plan_contract_caps": ("modelled", _FT + "blog/a-few-answers-to-your-questions", "Standard: indices 1:50; position capped at 20x (40% of the margin). Scaling plan counted as on Swing."),
    "news_rules": ("modelled", _FT + "faq/can-i-trade-news", "Funded Standard: no order may be executed, stop and target included, within 2 minutes of the listed releases; holding is allowed. Inside the bot's trade "
                   "(09:36-15:55 New York) only the Fed decisions and minutes at 14:00: no trade on those 16 days (mt5/news_fed_2027.csv). Challenge and Verification have no news rule."),
    "stacking_gambling_rolling": ("risk", _FT + "forbidden-trading-practices", "'overleveraging, overexposure, one-sided bets, account rolling' at its own judgement, no number. 2.4% planned loss a trade, position up to 20x: larger than on Swing. "
                                  "Only payouts are at stake, never the own cash."),
}
REGISTER["FTMO 2-Step Swing GBP 10,000 (CFD bot)"] = {          # SPAREDAYS (29 Dec)
    **REGISTER["FTMO 2-Step Swing 100K (CFD bot)"],
    "account_caps": ("modelled", _FT + "faq/how-many-accounts-can-i-have", "One account at a time; the total limit is GBP 280,000 per trader or strategy."),
    "fees_price_reset_activation": ("modelled", _FT + "2-step-challenge (price data of the page, 29 Dec 2026)", "One fee per size, always in euros: EUR 89 for 10,000 in USD, EUR, GBP or CHF. GBP 10,000 = $12,770 at 1.277; also "
                                    "tested at 1.15. FAQ: 'Our accounts can be denominated in USD, EUR, GBP, CHF, CZK, CAD or AUD.' Fee back with the first reward."),
    "payout_rules": ("modelled", _FT + "faq/how-to-start", "'The chosen account currency does not determine the currency in which we send you a reward.' Exchange rate at each payout not fixed: risk. "
                     "The bot closes at +3% until the first payout (InpPassPct 2.95 on the funded account), then the reward is asked for 14 days after the first trade."),
}
REGISTER["CMC Funded Classic 10K with both extras (CFD bot)"] = {
    **REGISTER["CMC Funded Classic 10K (CFD bot)"],
    "purchase_limits_availability": ("ok", CMC, "On sale: Classic $10K $99, Reward Split Boost +20%, No Minimum Trading Days +15% ($133.65 together). Bought only once $1,203 ahead at CMC."),
    "fees_price_reset_activation": ("modelled", "cmcmarketsfunded.com/payout-policy and refund policy", "$133.65; the whole order comes back at the final pass, 'including any add-ons' (modelled at the pass, not as a payout)."),
    "eval_consistency_min_days_time_limit": ("modelled", "Programme Rules PDF s.2-3 and checkout", "No minimum days with the extra; no time limit; no consistency. The bot asks for it (config nodays)."),
    "payout_rules": ("modelled", "Programme Rules PDF, checkout", "As Classic, 90% instead of 80%."),
}
REGISTER["Finotive 1-Phase 10K at 20x, later accounts (CFD bot)"] = {
    **REGISTER["Finotive 1-Phase 100K (CFD bot)"],
    "fees_price_reset_activation": ("modelled", "finotivefunding.com", "$110. Bought only once $1,870 ahead at Finotive. Fee back after 30 days in profit not counted (+0.6-0.7%)."),
    "scaling_plan_contract_caps": ("modelled", FT + " s6.4/s7.6", "Notional limit 3,000% = 30x at $10K, leverage 1:40; the bot stays at 20x or below."),
    "payout_rules": ("modelled", FT + " s8.3/8.4/7.8.3", "First on demand, then 7 days; min 1%; 80%. Funded risk 1.65% keeps the open loss of a normal stop below the 2% per symbol that counts as a strike; strikes are modelled."),
}
