# Repo map: what each folder is (updated 2026-12-18)

**Start with [`DASHBOARD.md`](DASHBOARD.md).**

Files are not moved, because about 600 scripts and 45 GitHub workflows load them by their exact path. Moving them
would break reproducing figures. This page tells you which parts matter and which are history.

## Folders that matter now

| Folder / file | What it is |
|---|---|
| `docs/DASHBOARD.md` | What works, the numbers, the last checks, and what is waiting on Jx |
| `docs/FIRST_PAYOUT_ALL_20261218.md` | One account at every passing firm: $/yr, cash, first payout |
| `docs/CFD_EA_SETUP.md` | How to install and set up the CFD bot, with per-firm settings |
| `mt5/` | The CFD bot `OpeningDriveScaled.mq5` (v1.23), `early_close_2026_27.csv`, plus test helpers (`SimBroker.mqh`, `HarnessMain.mqh`, `ExportM1.mq5`) |
| `bridge/` | Live futures bot (Z via CrossTrade / NinjaTrader). `poslink.py` keeps it from trading opposite a CFD position. |
| `ninjatrader/` | NinjaTrader versions of Z and Jx's session strategy |
| `backtest/` | Engine: `engine.py` (fills), `recycle.py` (prop-firm rules), `rules_register.py` (each firm's rules) |
| `docs/FIGURES_LEDGER.md` | Every number plus the command that produces it |
| `docs/CANDIDATES.md` | One row per tested idea, with its verdict |
| `docs/NOTES_JX.md` | Running log for prop firms; the newest entries are at the bottom |
| `CLAUDE.md` | The rules every test follows |

## Supporting folders (look here only to check a number)

| Folder | What it is |
|---|---|
| `scripts/` | About 600 test scripts, named `<test>_<date>.py`. The ledger says which one made each figure. |
| `docs/jx_runs/` | Raw output of every run (about 1,700 text files), named like the script |
| `docs/PREREG_*.md` | Pre-registrations: the question and the pass rule, written before each test |
| `data/` | `processed/` (market data), `public/` (fetched by GitHub), `forward/` (daily paper logs), `cache/` |
| `.github/workflows/` | Jobs that run on GitHub: data fetches, MT5 compile and tests, daily forward logs, page renders |
| `strategies/`, `ict/` | Strategy code: Z (`ltf_sweep.py`), session ORB and others; ICT building blocks |
| `tests/` | `uv run pytest -q` |

## History and archive (safe to ignore)

| Folder / file | What it is |
|---|---|
| `docs/START_HERE.md`, `docs/OTHER_RESULTS.md`, `docs/INDEX.md` | Old front pages (7 Dec), replaced by the dashboard |
| `docs/updates/`, `docs/archive/` | Old daily summaries and pages |
| `docs/NOTES_NONPROP.md`, `docs/HANDOFF_NONPROP.md`, `docs/RADAR_*` | Non-prop search, parked since 7 Dec |
| `contracts/`, `cow_shadow/`, `tools/`, `data/uniswapx_*`, `data/wick529/`, `data/shadow/`, `data/pumpfun/` | Non-prop experiments: liquidation contract, CoW, UniswapX, wick bids, Pump.fun |
| `reports/`, `research_notes/` | Research reports on non-prop alternatives |
| `docs/*_report.html/pdf`, `docs/*explainer.html` | Old generated reports (the Topstep era, November) |
| `docs/SEND_THESE_*`, `docs/SUPPORT_*`, `docs/EMAILS_*` | Support-email drafts, no longer used (no-email rule) |
| `tradingview/` | Old TradingView scripts |
