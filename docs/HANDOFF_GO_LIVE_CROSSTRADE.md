# Handoff: going live beyond Topstep (Lucid / DayTraders via CrossTrade) — status and next steps

**Read this first if you are picking up the go-live work.** Updated 2026-11-27. Workstream A (prop firms).
Detailed technical guide: `docs/GO_LIVE_MULTIFIRM.md`. Topstep's own path: `docs/GO_LIVE.md`.

## 1. Where things stand (one line each)
| Item | Status |
|---|---|
| Which products qualify | 6 products (Lucid, DayTraders, Topstep 50K …), from `docs/PREREG_PROP_SEARCH3_20261126.md`; the Topstep $3K Challenge dropped out 2026-11-27 (the $49 version was a past Labs drop; $199 on sale fails, ledger CR1) |
| Bot connector for Lucid / DayTraders / FFN | **Built**: `bridge/crosstrade.py` (NinjaTrader 8 via the CrossTrade NT8 Add-On). First run against the real server 2026-11-27 (sim): check and round trip pass after two fixes |
| Cross-account anti-hedge check | **Built**: engine-scoped claims in `bridge/hedge.py`, shared file `BRIDGE_HEDGE_REGISTRY` |
| Firm rules in the bot | **Built**: `FIRM_PRESETS` in `bridge/config.py` (LucidFlex/LucidDaily 50K, DayTraders 100K/150K Static, Topstep $3K) |
| Practice test (free) | **Running.** 2026-11-27: connected check and Sim101 round trip pass; Sim101 bracket test passes; daily dry run scheduled until 2026-12-05; no dry-run day finished yet |
| Live trading on the new firms | Not before the practice test and a dry run reconcile |

## 2. Facts and where they come from
| Fact | Source |
|---|---|
| CrossTrade's trading API (REST) needs the **Pro plan or above** | Official: crosstrade.io/docs/api/overview (rendered 2026-11-27, run 45929437254) |
| Pro = **$49/month or $469/year**; Standard $29/month has no API | Third-party: Jx's Google search 2026-11-27 (citing CrossTrade pricing page, QuantVPS, Copygram). Confirm at checkout |
| **Verified 2026-12-11 on crosstrade.io/pricing** (rendered by GitHub Actions, `data/public/render_nt_crosstrade_cost.json.gz`): Standard $29/mo (webhooks; REST API listed under Pro), Pro $49/mo (full REST API, which the bot uses), Elite $99/mo; "Pay yearly and save up to 20%"; unlimited accounts on every plan | Official page. Paying Pro yearly saves about $118/yr. Dropping CrossTrade entirely: `ninjatrader/LtfSweepZ.cs` (saves $588/yr) |
| CrossTrade **7-day free trial**, no card, does not auto-renew, includes the REST API | Jx, 2026-11-27 (third-party). The connected check confirms API access on day one |
| Jx's NinjaTrader account: simulation account `DEMO10100109`, $50K sim balance, free trial "expires in 13 days" on 2026-11-27 (ends ≈ 2026-12-10) | Jx's screenshot, 2026-11-27 |
| Lucid commission MNQ **$0.50 per side ($1.00 round trip)**; the model uses $1.24, so Lucid figures are slightly conservative. Whether exchange fees are included is not stated | Official: support.lucidtrading.com article 11508978 (read in the planning chat 2026-11-27) |
| Rate limit 3 requests/s per CrossTrade user (burst 20), shared by every engine | Official: crosstrade.io/docs/api/rate-limiting |
| NT8 stamps a bar at its close (connector shifts to the open) | The server says `timestampConvention: bar_close` (2026-11-27). Checked against Yahoo 1-minute bars (ledger XT1); NT8 chart not looked at |
| No direct Rithmic client: Rithmic needs conformance testing for a custom app | Reason CrossTrade was chosen for all three firms |

**History of the price statement:** the "~$49/month" figure was first given from memory, without a check. The docs read on
2026-11-27 showed only "Pro or above" and no price. Jx's search then confirmed $49/month for Pro (third-party).

## 3. How the connector differs from Topstep (accepted risks)
- The stop and target are placed **after the first fill** (`cancel_and_bracket`), so each trade is unprotected for about 2 s.
- If the bracket fails three times, the connector flattens the position.
- **A resting entry is unprotected if the engine process dies.** Cancel it by hand in NinjaTrader.
- A partial fill counts as the whole fill; the rest of the entry is cancelled.
- Fills for reconciliation come from a NinjaTrader export. CrossTrade's executions endpoint only covers the last 15 minutes.

## 4. Next steps (checklist; tick in this file as they happen)
Only Jx can do sign-ups, type passwords and spend money. Everything else is for a Claude session.

- [x] 2026-11-27 Jx made a NinjaTrader account (sim `DEMO10100109`, trial ends ≈ 2026-12-10).
- [x] 2026-11-27 Jx turned on Remote Control in the Claude desktop app. The cloud session could not use any of the PC's folders
      (`list_computer_folders`: every folder `not_available`; likely the Windows app version). So a **local session on Jx's PC** was
      offered instead (desktop-app card "Set up CrossTrade practice test on this PC"; prompt in section 6).
- [x] 2026-11-27 Jx chose to continue with NinjaTrader over pausing for Topstep-only (offered: Topstep 50K + $3K Challenge on the
      existing connector). Jx's part is done in **one sitting on Sun 29 / Mon 30 Nov**: install NT8 and log in, CrossTrade trial and
      Add-On, key as a user environment variable, then "done" to the PC session. After that the PC stays on with NinjaTrader open on
      US trading nights (21:15–05:15 Malaysia time).
- [x] 2026-11-27 (cloud session) Prepared the PC side so the local session only has to run it: Jx's click-by-click guide
      `docs/CROSSTRADE_PRACTICE_JX.md`; the check now prints the newest bar and the NT8 chart label to compare; `-Collect` on
      `scripts/crosstrade_test.ps1` copies the day's journal, logs PASS/FAIL in NOTES_JX, commits and pushes;
      `scripts/crosstrade_schedule.ps1` registers the Mon–Fri 09:25 New York task. The .ps1 files were not executed (no PowerShell
      in the cloud container); fix them on the PC if they error.
- [x] 2026-11-27 (local session) Repo cloned to `C:\trading\LONG-CONVEXITY`; 29 CrossTrade/multifirm tests pass. NinjaTrader
      8.1.9.1 and the CrossTrade Add-On 1.14.2 were found already installed (details in `docs/NOTES_JX.md`).
- [x] 2026-11-27 NinjaTrader 8 desktop installed and logged in. MNQ 12-26 1-minute bars arrive live (372 bars via the
      connector, newest closed bar 1.5 min old). No purchase was needed.
- [x] 2026-11-27 CrossTrade Add-On installed and connected. Trial started **2026-11-27** (Jx), earlier than the
      planned 29/30 Nov, so it should end about 4 Dec; the exact expiry time has not been checked.
- [x] 2026-11-27 Key saved on the PC as the Windows user variable `CROSSTRADE_API_KEY`.
- [x] 2026-11-27 `-Step check -Account Sim101`: 17/17 PASS, after the bar-request fix.
  - [x] 2026-11-27 Bar timing confirmed without the chart (Jx could not see it): against Yahoo's 1-minute MNQ bars, shift 0 matches
        and no other shift does (ledger XT1). The NT8 chart itself was not looked at.
- [x] 2026-11-27 `-Step roundtrip` on Sim101: PASS, after the instrument-name fix.
- [x] 2026-11-27 Daily `-Step dryrun` scheduled: Mon-Fri 22:25 Malaysia time, until 2026-12-05. First run 2026-11-27.
- [x] 2026-11-27 **Bracket test on Sim101** (added by the cloud session; run by the local session, 16:14 PC time): **PASS**, first
      try. `scripts\crosstrade_test.ps1 -Step brackettest -Account Sim101 -Collect`. 1 contract bought and filled; one stop and one
      target (OCO) appeared at the intended prices; flatten left no position and no order (also checked by a separate read and
      NinjaTrader's log). Not covered: the stop or target actually triggering, a partial fill, a short entry.
- [ ] **Exit test on Sim101** (added 2026-11-27 by the cloud session): `scripts\crosstrade_test.ps1 -Step exittest -Account Sim101 -Collect`
      while MNQ trades (not near the close). It sells 1 contract with a stop and target 3 points away, then waits up to 10 minutes
      for the position to close by itself, with the other order cancelled (OCO). This covers the short side and a stop/target
      actually triggering. If nothing is hit in time, it flattens and fails as inconclusive; re-run it then.
      **Runs by itself:** the nightly scheduled dry run on Sim101 runs it first, every night until it passes (marker
      `data\exit_test_passed.txt` on the PC). From the first run after the PC pulls this change (the pull happens at the end of each
      nightly run), so most likely Mon 30 Nov. Look for `exit_probe_ok` in that night's line in `docs/NOTES_JX.md`.
  - 2026-11-30 first try: **inconclusive**. Protected, then every positions read was reset by CrossTrade's server for 33 min,
    so the exit could not be confirmed and the probe flattened. Fixed 2026-12-01: the probe now also accepts the exit orders'
    own states (one Filled, the other Cancelled) and says which evidence it used; the engine flattens blind at 16:00 if
    positions cannot be read. Re-runs by itself nightly. If `exit_probe_positions_unreadable` appears again on a short, ask
    CrossTrade support about `GET /positions` resets (NOTES_JX 2026-11-30 entry).
  - The 16:00 flat uses the same `close_position()` (flatten with `cancelOrders`) that the bracket test exercised, so it is
    covered at the API level. The engine's own call to it is seen only in a dry run or live day that reaches 16:00 holding a position.
  - Partial fills cannot be forced with 1 contract on sim. This stays an accepted risk: the rest of the entry is cancelled when
    the bracket goes on, and reconciliation will show it.
- [ ] Save each day's journal to `docs/jx_runs/crosstrade_test_journal_<YYYYMMDD>.jsonl` and add a dated line to `docs/NOTES_JX.md`
      (done by `-Collect`; tick after the last dry-run day).
- [ ] Reconcile the dry run against the research engine (`scripts/reconcile.py`). Fills come from NinjaTrader's export.
  - Signal level done 2026-12-03: 30 Nov and 1 Dec match `generate_orders` on Databento (time and side exact, prices within
    1 point; NOTES_JX 2026-12-03 03:10). Fill level still open: needs a sim fill and NinjaTrader's export.
- [ ] Decide (Jx): buy CrossTrade Pro ($49/month) and the first evaluation(s), then `--live`.

**Open question for Jx:** whose computer and accounts will run Lucid / DayTraders, Jx's or the friend's? The friend's existing
Topstep trading stays on the friend's computer (CLAUDE.md).

## 5. Files
| File | What |
|---|---|
| `bridge/crosstrade.py` | The connector (endpoints listed in its header) |
| `bridge/config.py` | `BRIDGE_BROKER`, `FIRM_PRESETS`, CrossTrade variables (`CROSSTRADE_API_KEY`, `_ACCOUNT`, `_INSTRUMENT`, `_PROTECT_POLL_S`) |
| `bridge/live.py` | `make_broker()`; preflight, roundtrip, dry run and live for either broker |
| `bridge/roundtrip.py` | One proof file per engine (`proof_path`) |
| `bridge/preflight.py` | CrossTrade checks (payloads offline; account, connection, bars when connected) |
| `tests/test_crosstrade.py`, `tests/test_multifirm.py` | Tests from the documented request/response shapes |
| `scripts/crosstrade_test.ps1` | Windows script: `-Step check`, `roundtrip`, `dryrun`, `-Collect` (not yet run on Windows) |
| `scripts/crosstrade_schedule.ps1` | Registers the daily dry run in Windows Task Scheduler (`-Remove` deletes it) |
| `scripts/crosstrade_collect.py` | Copies one New York day's journal rows to `docs/jx_runs`, refuses secrets, logs PASS/FAIL |
| `docs/CROSSTRADE_PRACTICE_JX.md` | Jx's click-by-click steps on the PC |
| `data/public/propverify/expand_osstrade_io_docs_*.json` | The rendered CrossTrade docs the connector was written from |
| `docs/GO_LIVE_MULTIFIRM.md` | Full technical guide |

## 6. Prompt given to the local session on Jx's PC (2026-11-27)
> You are running on Jx's own Windows PC. Goal: get the free practice test of the bot's new CrossTrade connector running here, doing
> everything yourself except sign-ups, passwords and spending (those are Jx's; ask him in one short line and wait).
>
> Repo: github.com/onooo641-jpg/LONG-CONVEXITY, branch `claude/ict-trading-resources-ugh07b`.
> - Read `CLAUDE.md` first. Standing rules: never commit secrets; no spending without Jx; `git pull --rebase` before every
>   commit/push; never force-push; no strategy-parameter changes; no help evading prop-firm rules.
> - Then read `docs/GO_LIVE_MULTIFIRM.md` (the plan) and `bridge/crosstrade.py` (the connector, written from CrossTrade's API docs
>   and never yet run against a real server).
>
> Jx is not technical: keep messages to him short and concrete, one action at a time, with exactly what to click.
>
> State as of 2026-11-27:
> - Jx has a NinjaTrader account: web platform, simulation account DEMO10100109, $50K sim, free trial with 13 days left (ends
>   about 2026-12-10). NinjaTrader 8 DESKTOP is not installed yet; CrossTrade needs the desktop app.
> - No CrossTrade account yet. CrossTrade's 7-day trial needs no card, does not auto-renew, and (per Jx) includes the REST API.
> - No Lucid/DayTraders account. Do not buy one. If NinjaTrader's free sim data turns out not to be enough for 1-minute bars, stop
>   and tell Jx (buying a LucidFlex 50K, about $80, is his decision).
>
> Steps:
> 1. Clone the repo (if no clone exists) to `C:\trading\LONG-CONVEXITY` and check out the branch.
>    - Install `uv` if missing (astral.sh installer).
>    - Run `uv run --with pytest python -m pytest -q tests/test_crosstrade.py tests/test_multifirm.py`; all must pass.
> 2. Install NinjaTrader 8 desktop (download from ninjatrader.com; the web platform's "Download" button).
>    - Jx logs in himself.
>    - Confirm a chart of MNQ 12-26 shows live 1-minute bars (NinjaTrader's own sim data connection).
>    - Note the exact NT8 account name to trade on (Sim101 or the DEMO account).
> 3. Only once step 2 works: tell Jx to start the CrossTrade 7-day trial, ideally on a Sunday/Monday, so it covers 5 US trading days
>    and ends before the NinjaTrader trial (about 2026-12-10). Then guide him through installing and connecting the CrossTrade NT8
>    Add-On (follow CrossTrade's own docs at crosstrade.io/docs).
> 4. Run `scripts\crosstrade_test.ps1 -Step savekey` in a PowerShell window Jx can see. He pastes his CrossTrade key into its
>    prompt; it is saved as the Windows user variable `CROSSTRADE_API_KEY`. Never read it into chat, a file in the repo, or a commit.
> 5. From the repo folder run `powershell -ExecutionPolicy Bypass -File scripts\crosstrade_test.ps1 -Step check -Account <NT8 account>`,
>    then `-Step roundtrip`.
>    - On any failure, find the cause.
>    - If the connector disagrees with the real CrossTrade responses, fix `bridge/crosstrade.py` mechanically, add or adjust a test in
>      `tests/test_crosstrade.py`, and keep all tests passing.
>    - Compare the newest bar the check prints with the NT8 chart for the same minute. The connector assumes NT8 stamps bars at their
>      close and shifts them to the open; confirm or fix.
> 6. Create a Windows Task Scheduler task that runs `-Step dryrun` every US trading day (Mon–Fri) at 09:25 America/New_York (21:25 or
>    22:25 Malaysia time, depending on US daylight saving) for the trial's duration. The PC must stay awake, with NinjaTrader and the
>    Add-On running then; tell Jx.
> 7. After each run:
>    - copy `data\journal_crosstrade_test.jsonl` to `docs/jx_runs/crosstrade_test_journal_<YYYYMMDD>.jsonl` (journals never contain
>      secrets; check anyway);
>    - add a short dated entry to `docs/NOTES_JX.md` (what ran, PASS/FAIL, any fix);
>    - commit with `git pull --rebase` first, and push to the branch.
> 8. Finish with a plain summary for Jx: what works, what failed and was fixed, what still needs him.

**Why a separate session on the PC (2026-11-27):** the cloud session runs on a server and cannot reach Jx's PC. Remote Control was
on, but the Windows Claude app offered none of the PC's folders to cloud sessions. A session started on the PC itself can install
and run things there. This file carries the context between them.

**How Jx starts it** (if the suggested-task card is not visible):
1. In the Claude desktop app, click **+ New** (top left).
2. Pick the PC (local), not the cloud environment "LONG-CONVEXITY". Choose or create a folder such as `C:\trading`.
3. Send: "Clone github.com/onooo641-jpg/LONG-CONVEXITY (branch claude/ict-trading-resources-ugh07b), then do section 6 of
   docs/HANDOFF_GO_LIVE_CROSSTRADE.md."

**Local session, also:** tick the checklist in section 4 of this file as steps complete.

## Phone alerts (added 2026-12-01, `bridge/notify.py`)
- **What it does:** the live bot can push alerts to your phone through ntfy.sh (free, no account).
  - It alerts on orders placed, flattens, broker errors, a stale data feed, any failed check, and an unproven session end.
  - Alerts run on a background thread and can never stop the bot.
  - The same problem alerts at most once per 10 minutes.
- **Setup (one time, on the trading PC):**
  1. Install the ntfy app on your phone.
  2. Make a random topic:
     `python -c "import secrets;print('jx-bot-'+secrets.token_hex(8))"`
  3. Subscribe to that topic in the app.
  4. Set it before starting the bot: in PowerShell, `$env:BRIDGE_NTFY_TOPIC="<topic>"`, or set it permanently with `setx BRIDGE_NTFY_TOPIC <topic>` (new windows only).
  5. Anyone who knows the topic can read the alerts, so keep it random.
- **Not covered:** if the PC itself dies, nothing is sent. Check the app once a day; a session with no "session done" alert means
  the bot did not finish.

## Restart and crash safety (added 2026-12-01, `bridge/live.py`)
- **Restart mid-session:** on start the bot reads today's journal for the same account, contract and mode.
  - Setups already placed, skipped or blocked are not sent again.
  - Orders it placed earlier are still cancelled at the entry deadline.
  - Before this, a restart after the entry would have sent the same entry a second time: two positions, double the risk.
- **Unknown position at start:** if the account already holds an order or position on the contract that today's journal can't
  explain, the bot sends no new entries that day. It journals `startup_found_open` and alerts your phone. It still flattens at
  the close.
- **Unexpected error in one minute's work:** the bot records `tick_crash`, re-reads the journal and carries on.
  - After 10 errors in a row it cancels what is resting, journals `gave_up`, alerts and exits 1.
  - Before this, any unexpected error ended the process mid-session, so an entry could rest past the deadline and nothing would
    flatten at the close.
- Tests: `tests/test_live.py` (restart, deadline after restart, other-account rows ignored, unknown position, crash
  tolerance).
- **TopstepX connection (`bridge/topstepx.py`):**
  - An expired token (HTTP 401) triggers one fresh login and one repeat of the call.
  - A network blip on a read-only call is retried twice.
  - Order placement and the flatten are never repeated after a timeout, because a repeat could double the position.
  - Tests: `tests/test_topstepx_retry.py`.
- **Failed order placement (`LiveEngine.retry_is_safe`):** after any placement error, the bot looks at the account before it
  retries the next minute.
  - If an order or position of ours is there, the entry counts as placed (`placed_unconfirmed`) and is still cancelled at the
    deadline.
  - If the account can't be read, or an empty answer can't be trusted, the setup is not retried (`place_outcome_unknown`, phone
    alert). Missing one trade costs its expected value; doubling one can breach the loss limit.

## #822 own-strategy engines (added 2026-12-01) — NOT RECOMMENDED: #822 FAILED after the Lucid 40% consistency correction; the code is kept for testing only
- **What:** 5 of the repo's own strategies, one per Lucid account, run with `BRIDGE_STRATEGY=<name>`:
  silver_bullet, turtle_soup, ob_retest, breaker_retest, sfp_reversal.
  - Results and evidence: `docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md`.
- **Dry run on the practice account:**
  `powershell -ExecutionPolicy Bypass -File scripts\own822_dryrun.ps1 -Account Sim101`
  - It starts the 5 engines with separate journals and one shared hedge registry.
  - **Start it before 06:55 New York**: these strategies can enter from 07:00 ET, and the friend's starts at 09:30.
  - This script is not tested on Windows. Send back any error it prints.
- **Live, later:** one engine per Lucid account, each with its own `CROSSTRADE_ACCOUNT`, and the **same**
  `BRIDGE_HEDGE_REGISTRY` file for all of them (and for the friend's engine, if it runs on this PC).
- **A free forward log runs every weekday on Actions** (`data/forward/own822_log.csv`). The first real account waits for 20
  clean sessions there.

## #828 session engines (added 2026-12-01; PASS, forward log first)
- **What:** 3 of Jx's own strategies, one per Lucid account. Each trades one session a day: `BRIDGE_STRATEGY=` one of
  `session_orb_ASIA_30`, `session_orb_LONDON_30`, `session_orb_NY_15`.
  - The entry cutoff and flat time are set automatically from the session (`bridge/signals.session_minutes`).
  - The Asia engine crosses midnight; the engine compares times from the 18:00 roll.
- **When the PC must be on** (start 5 minutes before):

  | Session | New York time | Malaysia time |
  |---|---|---|
  | ASIA | 19:55 → 01:30 | 08:55 → 14:30 |
  | LONDON | 02:55 → 08:30 | 15:55 → 21:30 |
  | NY | 09:25 → 15:55 | 22:25 → 04:55 |

  Malaysia is 13 hours ahead of New York in winter and 12 in summer.
- **#829 adds 2 ES engines** for Lucid's 4th and 5th accounts: `session_orb_ES_NY_15` and `session_orb_ES_LONDON_30`.
  - Run them with `BRIDGE_MARKET=ES` and the MES contract.
  - All 5 engines must share one `BRIDGE_HEDGE_REGISTRY`: NQ and ES move together, so opposite sides at once count as a hedge.
- **Not before:** 20 clean sessions in the daily forward log (`data/forward/own822_log.csv`, the session_orb rows).
- **Practice dry run on your PC, per session** (records orders, sends none):
  `powershell -ExecutionPolicy Bypass -File scripts\own829_dryrun.ps1 -Session NY -Account Sim101`
  - Use `-Session LONDON` or `-Session ASIA` for the other sessions; start 5 minutes before the open.
  - NY and LONDON run one NQ and one ES engine (MES instrument `MES 12-26`).
  - Not tested on Windows here; send back any error it prints.
- **Tests:** `tests/test_bridge_session_orb.py`. The live engine sends exactly the generator's order on 3 days × 3 sessions,
  Asia across midnight included.

## Lucid funded scaling plan (added 2026-12-01, #842)
- Lucid's page (12945808): a **funded** LucidFlex 50K may trade 20 micros until $1,000 profit, 30 until $2,000, then 40.
  The evaluation has no scaling plan (40 micros).
- The bot now knows Lucid's tiers (`bridge/guards.FIRM_SCALING`). **On a funded Lucid account, set
  `BRIDGE_SCALING_PLAN=1`** (or run `scripts\own829_dryrun.ps1 -Funded`): it then cuts an oversized order to the tier
  instead of sending one Lucid rejects. Leave it off on an evaluation.
- The bot reads the tier from realised profit, which it tracks itself. After a payout, profit drops and so does the tier,
  as on Lucid's dashboard.

## Inactivity warning (added 2026-12-02, #848)
- Lucid deletes an account with no trade for 30 calendar days; TTP breaches one after 21. A quiet stream can go that long:
  ES LONDON's longest gap since 2021 is 41 days.
- At each start the bot checks when this account last held a position of ours. From 18 days on, it journals and sends
  `inactivity_warning` to the phone.
- **Then place one small trade by hand** (1 micro, in and out, P&L at least $1 either way). The bot never does this itself.

## Topstep $3K Challenge drops with your own streams (added 2026-12-02, #853)
- When the radar reports a new Topstep Labs drop: buy about 2–3 Challenges per stream per month, until the next expected
  drop. Use NQ NY and ES NY first (about $180 profit per $49 attempt); skip ES LONDON (about $0).
- Run them through TopstepX, not CrossTrade, one Challenge per stream:
  `BRIDGE_PRESET="Topstep $3K Challenge"`, `BRIDGE_STRATEGY=session_orb_NY_15` (or `session_orb_ES_NY_15` with
  `BRIDGE_MARKET=ES`), `BRIDGE_USE_GUARD=0`, plus that account's `TOPSTEPX_ACCOUNT_ID`.
- The bot caps every order at 10 micros (tested). After a fail, switch the account ID to the next Challenge.
- Same caveat as Lucid: the NY streams are sometimes opposite the friend's trades (Q17); ask Topstep the same question.

## News blackout for Topstep accounts (added 2026-12-02)
- Topstep bans "trading your full Maximum Position Size directly into a scheduled major news event".
- On Topstep engines set `BRIDGE_NEWS_FILE=data\public\fomc_calendar.json`. The bot then sends no new entry from 5
  minutes before to 1 minute after each FOMC decision and minutes release (2:00 PM ET); open positions are left alone.
  Next decision: **9 Dec 2026**.
- The calendar comes from the Federal Reserve's own page (fetch job `ufomc`); re-run it once a year. Tested in
  `tests/test_news.py`.
- Measured exposure without it: about 2 friend trades a year at full size across 14:00.
- **All high-impact US releases (added 2026-12-02, for Finotive funded accounts and as a margin elsewhere):**
  - `data/public/news_calendar.json` holds every high-impact USD release (CPI, NFP, retail sales and so on). It comes
    from the public ForexFactory weekly feed (third-party), refreshed daily by the radar workflow (job `unewscal`).
  - Give the bot both files: `BRIDGE_NEWS_FILE=data\public\fomc_calendar.json,data\public\news_calendar.json`.
  - Window per firm:
    - Topstep keeps 5 / 1 (default);
    - Finotive needs no orders 2 minutes either side of a release on funded accounts, so set
      `BRIDGE_NEWS_BEFORE_MIN=3` and `BRIDGE_NEWS_AFTER_MIN=3`.
  - Resting stop and target orders can still fill inside the window. Finotive removes profit made there (losses stay).

## Launch scripts (added 2026-12-02; not tested on Windows here)
- **Lucid own streams:** `scripts\own829_dryrun.ps1 -Session NY|LONDON|ASIA -Account <name> [-Funded] [-Live]`. Dry run by
  default; `-Live` asks you to type LIVE. The FOMC blackout and the shared hedge registry are on.
- **Topstep stop-bracket check (once, before any -Live):** `scripts\topstep_bracket_check.ps1 -AccountId <practice id>` (~30 s, market open). FAILED with "position gone" → re-run with `-StopType 4`; if that is OK, save the Windows USER variable `TOPSTEPX_STOP_BRACKET_TYPE=4`.
- **Contract roll (TopstepX):** the bot now picks the front MNQ contract itself (Z26 until Wed 9 Dec, H27 from Thu 10 Dec; `bridge.config.front_mnq`). Re-run the `--roundtrip` proof after each roll (it is keyed to the contract). CrossTrade/NinjaTrader: update `CROSSTRADE_INSTRUMENT` to `MNQ 03-27` by 10 Dec.
- **Topstep, friend's strategy:** `scripts\topstep_friend.ps1 -AccountId <id> [-Strategy original|W] [-Funded] [-Live]` (`-Strategy W` = ltf_sweep#868W at $1,300; default is his original at $900. Two bots = run the script twice on two different accounts; the script refuses a second bot on the same account, and the shared hedge registry stops either bot entering opposite the other's open position. In 2024–26 a W order overlapped an opposite original order on about 1 day in 5 (`docs/jx_runs/two_bots_overlap_20261207.txt`), so original + W loses trades to that block; two W bots do not, but they place the same trades on both accounts, which waits on Topstep's written answer on stacking (Q2)) (before the first `-Live` run, do the one-off round-trip proof: `uv run python -m bridge.live --roundtrip`). Only after Topstep's
  written OK (Q1). Same hedge registry, so it never holds the opposite side to your Lucid engines.

## Friend's strategy: size and target opt-ins (added 2026-12-02; OFF until Jx decides)
- **#863 size:** `--risk 1300` instead of `--risk 900` on the friend's engines only.
  - Per account, HOLDOUT: Topstep $11.4K vs $7.3K/yr, Lucid $13.0K vs $6.4K.
  - It is 65% of the $2,000 loss limit per trade: mention the size in Topstep Q1 (account stacking) and to Lucid.
  - At Lucid, every full stop above $1,200 is cut by the soft daily limit (flat for the day).
- **#866 target:** environment `BRIDGE_TARGET_R=0.75` (unset = the frozen 1:1).
  - With trade-through fills, a further +17% at Lucid and +22% at Topstep.
  - It changes the friend's rule: agree it with him first.
  - Tested in `tests/test_target_optin.py`; the default is unchanged.
- **Together (backtest, one account, HOLDOUT 2024–26):** about $15.2K/yr at Lucid and $13.7K/yr at Topstep.
  - Both were chosen on the same history; the forward log is the real test.
  - Turn on one at a time if unsure (size first).

## Lucid with Z, 1 account (Jx decision 2026-12-10)

**Settings on the PC.** The PC runs the bot with these Windows user variables and arguments:

| Setting | Value |
|---|---|
| `BRIDGE_BROKER` | `crosstrade` |
| `BRIDGE_PRESET` | `LucidFlex 50K` |
| `BRIDGE_STRATEGY` | `ltf_sweep` (Z, the friend's default settings) |
| `CROSSTRADE_INSTRUMENT` | `MNQ 03-27` (the March contract is the front month from 10 Dec) |
| `CROSSTRADE_ACCOUNT` | the Lucid account name, as shown in NinjaTrader |
| Risk argument | `--risk 1300` (the size the figures use). Every full stop above $1,200 is cut by Lucid's soft daily limit. |
| Target | `BRIDGE_TARGET_R` stays unset: the friend's frozen 1:1 target |
| `BRIDGE_USE_GUARD` | `0` (**required**, added 2026-12-10). With the guard ON, a $1,300 stop is over Lucid's $1,200 daily limit, so the bot blocks nearly every signal. The figures take every trade and let Lucid's soft daily limit cut the loss at $1,200. Preflight now fails with the guard ON at this risk (`guard vs risk`). |

**Order of steps.**
1. Jx buys 1 LucidFlex 50K and confirms the price at checkout.
2. Jx renews CrossTrade at $49/mo. The trial ended about 4 Dec, so the nightly sim dry runs have stopped since then.
3. Jx checks whether the NinjaTrader trial ended about 10 Dec, and whether Lucid's account comes with a NinjaTrader
   or data connection. This is not verified here; Lucid's setup email or help centre says.
4. On the PC: `git pull`, then `uv run python -m bridge.live --preflight --risk 1300` with the variables above. The expected result is `PREFLIGHT PASSED` with one `[WARN] consistency target`: a $1,300 winning day lifts the evaluation target to about $3,250, which the model already prices. Then
   `--exit-test` on Sim101, which is still open: there is no `exit_probe_ok` in NOTES_JX.
5. Run `--roundtrip` once on the Lucid account; it places one far-off 1-lot order and cancels it.
   **This is also the licence check (2026-12-12):** CrossTrade places orders through NinjaTrader itself, so a
   `roundtrip_ok` proves NinjaTrader can trade the Lucid account. If it fails, or NinjaTrader shows a plan/licence
   prompt, do not pay anything: stop and push the journal (`git pull` then run the bot once; it uploads itself).
6. Run a dry run for 1–2 nights on the Lucid account without `--live`. **Automatic since 2026-12-12:** after each
   session the bot pushes a redacted copy of its journal to `data/live/journal_<market>_<strategy>_<hash>.jsonl`
   (bridge/journal_upload.py; account names, tokens and e-mails removed; from a temporary worktree, so the checkout is
   not touched; `BRIDGE_JOURNAL_PUSH=0` turns it off). The 2-hourly check-in runs `uv run python -m scripts.live_check`,
   which compares each day with the forward_822 `ltf_sweep` row and flags late orders (> 45 s). STOP on any day means
   stop trading until that day is explained. Needs: `git push` works from the PC without a password prompt (it
   fails fast if not; then the journal is copied by hand).
7. Then add `--live`.

**Facts confirmed 2026-12-10.**
- Jx's screenshot shows the 50K FLEX at $80.50 with coupon (list $115), reset $80, DLL $1,200 on, consistency 40%.
  This matches the model.
- Lucid's platform page (11404614) lists NinjaTrader under its "CQG supported platforms". It does not say whether a
  NinjaTrader licence is needed. Jx checks for a licence prompt when he connects, and sends a screenshot before paying
  anything.

**Platform choice at checkout (added 2026-12-12, official pages rendered on GitHub, `data/public/render_nt_licence_api.json.gz`).**
- ninjatrader.com/ufc: new Lucid traders get **50% off any two evaluations** when they choose **NinjaTrader Prop or
  Tradovate Prop** as the platform at checkout; no promo code. prop.ninjatrader.com/find-a-prop-firm lists the same offer
  for Lucid as code NINJAPROP (one-time use). Whether it stacks with the coupon Jx used ($80.50 vs $115 list) is not stated.
- "Lucid provides you the credentials to log in to NinjaTrader Prop" (ufc page). NinjaTrader Prop is described as
  "mobile app, web, and desktop ... custom indicators, and automated trading strategies" (find-a-prop-firm page).
  Reading: with NinjaTrader Prop chosen, the Lucid login itself opens NinjaTrader Desktop, so no paid NinjaTrader
  licence should be needed for the account. **Not verified**: that NinjaScript strategies and the CrossTrade add-on run
  under a NinjaTrader Prop login, and whether commissions differ from the CQG route. Step 5's `--roundtrip` settles
  it: a `roundtrip_ok` means NinjaTrader trades the account.
- So: at checkout pick **NinjaTrader Prop** (not CQG/other platforms). This gets the discount and the NinjaTrader access
  in one step.

**Expected timeline if bought on Thu 10 Dec (Malaysia time).** Steps 1–5 can be done the same day while the market is
open (CME Globex runs Mon 07:00 – Sat 06:00 MYT, with a daily break 06:00–07:00). Dry runs are Fri 11 Dec night and Mon
14 Dec night. Live from Tue 15 Dec if both dry runs match the forward_822 rows.

**Day-one cash.** $129.50 ($80.50 eval + $49 CrossTrade), plus any NinjaTrader licence. Plan $530 for month 1 and
$2,700 in total (ROLLSTART2 worst hole, FIRSTMONTH worst first month).

## Running the Lucid account like the model (added 2026-12-10)

The figures follow these rules (`L.FUNDED`, `Policy.LOCK_FIRST`, `recycle()`). Doing the same by hand keeps live
results comparable with the backtest.

**Evaluation**
- Settings: the table above, plus `BRIDGE_SCALING_PLAN=0` (40 micros flat in the evaluation).
- The bot stops once the target is made. A $1,300 winning day can lift the target to about $3,250 under the 40%
  consistency rule; preflight warns about this.
- After an evaluation bust, buy the $80 reset at once. The model re-buys immediately.

**When the evaluation passes (Lucid upgrades within 5–30 minutes)**
1. The funded account will probably have its own account name in NinjaTrader (not verified). Set
   `CROSSTRADE_ACCOUNT` to it and run `--roundtrip` on it once, so the bot trusts its empty order book.
2. Set `BRIDGE_SCALING_PLAN=1` and `BRIDGE_ACCOUNT_PROFIT=0`.
3. Lucid's funded ladder is 20 micros below +$1,000, 30 below +$2,000, then 40. With `BRIDGE_PAYOUT_ALERT=lucidflex`
   (step 4) the bot reads the profit from the account at each session start and sets the ladder itself (journal
   `scaling_profit_read`). Without step 4, raise `BRIDGE_ACCOUNT_PROFIT` by hand to the dashboard profit, at least
   when it first passes +$1,000 and +$2,000, or the bot stays at 20 for the life of the account.
4. Set `BRIDGE_PAYOUT_ALERT=lucidflex` (only on the funded account, never on the evaluation). At each day's close the bot
   reads the balance and checks the payout rules below. When a payout is allowed, your phone gets a priority alert
   "PAYOUT ALLOWED" with the amount (needs `BRIDGE_NTFY_TOPIC`, see Phone alerts). **Request it the same evening,
   before the next session.** Waiting costs real money: in the backtest a 3-day delay cost $1,911/yr in 2024–26 and
   every delay cut 2016–20 (PAYDELAY). The bot notices the payout itself the next morning (the balance drops between
   sessions) and restarts the count. Its state is in `data/payout_<account>.json`; delete that file only when the
   account changes.

**Payouts (request by hand, after the bot is done for the day; the payout alert above checks these for you).** Request
one only when **all** of these are true:
1. **First payout only:** the account has closed a day at or above +$2,100 at least once. This locks the loss limit
   at +$100; the model waits for the lock before taking money out.
2. **At least 5 days with ≥ $150 profit each since the last payout.**
3. **The balance is above where it was just after the last payout.**
4. **Amount:** 50% of the profit above $50,000, at most $2,000. If 50% is under $500, wait.

Lucid pays 90% of the amount. After the 5th payout Lucid moves the account to live; that is modelled. Follow Lucid's
email and point `CROSSTRADE_ACCOUNT` at the live account the same way.

**Funded bust.** Buy a new evaluation at once, as the model does.

**Automatic protections added 2026-12-10**
- **Leftover exit orders.** If Lucid's daily limit, or a hand close, flattens the position, the bot cancels the stop
  and target left working after 3 checks (one per minute). A later touch could otherwise open a new trade with no
  stop. The same sweep runs at the 16:00 flat time.
- **Contract roll.** Preflight and the session start warn within 7 days of the roll and fail after it. MNQ 03-27 rolls
  on Thu 11 Mar 2027; switch `CROSSTRADE_INSTRUMENT` to `MNQ 06-27` by then.
- **`guard vs risk` preflight check.** It blocks a launch with the guard ON when the guard would refuse every trade.
