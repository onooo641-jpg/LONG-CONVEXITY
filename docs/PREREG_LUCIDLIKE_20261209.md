# PREREG LUCIDLIKE (2026-12-09): why Lucid earns ~3x the others, W at Topstep, and a search for Lucid-like firms

Jx asked:
- why every firm except Lucid earns about a third as much;
- whether the session streams are really the best use of Topstep;
- to find more firms with Lucid-like profits.

## A. Decomposition (information only, no pass/fail)
- **Base:** the FIRMFIT Lucid pipeline (`FF.price("Lucid", …)`, 5 accounts), cells W $1,300, Z $1,300 and Session $1,300.
- **Variants, each worse-of on-time and 1 min late, all four windows:**
  - (i) as modelled: the loss limit is checked on end-of-day closed balance (`realtime_mll=False` in `L.RULES`,
    `L.FUNDED` and `L.LIVE`);
  - (ii) the loss limit is checked on open P&L in real time in all three stages (`realtime_mll=True`, `realtime_eval=True`);
  - (iii) = (ii) minus $49/month per account ($2,940/yr for 5), the typical monthly fee elsewhere; $/yr only, cash
    not recomputed.
- **Reported:** 2024–26 $/yr and max cash for each. The share of the gap explained by (ii) versus (iii) is stated as
  arithmetic on these figures.

## B. W at Topstep (test)
- **Why now:** W was kept out of Topstep only for its ~70% same/opposite overlap with the friend (#884). The friend will
  not trade until 2028 (Jx, 2026-12-09), and W is Jx's own setting.
- **Method:** FIRMFIT Topstep branch exactly as TOPSTEPZ:
  - `C892.TS_RULES`, API $174/yr, FX;
  - 5 accounts, worse of on-time and 1-min-late;
  - cells W $900 and W $1,300, choice by 2021–23.
- **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash 2021–26 ≤ $15,000.
- **Comparison (information):** the existing Topstep figures:
  - Session $1,300: +$9,702 / $8,029 cash;
  - Z $1,300: +$11,679 / $23,929.

## C. Lucid-like firms (Stage 0, then FIRMFIT pricing for survivors)
**Lucid-like means all of:**
- bots allowed (own strategy at least);
- Malaysia not restricted, and the site reachable without a VPN;
- the loss limit is judged on closed end-of-day balance, not open P&L;
- at most $150 per account one-time, or $60/month.

**Firms checked:**
- Re-opened because their kill reason was the friend clause, and W and the session streams are Jx's own:
  - Goat Funded Futures;
  - Blueberry Futures (Z stays out: "system obtained from a friend").
- Apex Trader Funding: its bot policy is unresolved in the repo.
- Any firm a directory scan for "end of day drawdown" futures firms surfaces that is not already in
  `docs/radar/prop_firms.csv` or PROPSEARCH4–9.
- **Out:**
  - The Trading Pit: site not reachable from Malaysia without a VPN;
  - Tradeify, MFFU, FundedNext and Alpha: Malaysia restricted on their own pages.

**Steps:**
- Official pages are rendered via `scripts/prop7_render.py` (GitHub Actions).
- Each survivor gets:
  - a 22-category register entry (0 unknown; unclear points priced as allowed and marked risk);
  - an addendum here pushed before its run;
  - the FIRMFIT method (Z, W, Session × $900/$1,300, the firm's cap or 5 accounts, worse-of, choice by 2021–23, same pass bar).

### C result: Stage 0 (2026-12-09)
**Correction (same day, after Jx challenged it):** the line "no new Lucid-like firm" was wrong.
- FFN, TTP and IQ were already modelled close-only.
- Five end-of-day firms had been priced as if open P&L breached, as an assumption, not a verified rule. They are
  re-priced in `docs/PREREG_EODREPRICE_20261209.md`.
- Goat was dropped on directory listings, against the official-pages rule. It is re-opened, priced as if Malaysia is
  allowed, and that point is marked risk.
- E8 Futures, BrightFunded, Trade The Pool, Legends and NexGen were never settled.

The table below only covers firms checked in this pass.
| Firm | Verdict | Reason (source) |
|---|---|---|
| Goat Funded Futures | KILL | Malaysia is on the restricted list in two directories: PropFirmMatch capture `dir_pfm_goat_funded_futures.txt` and Trusted Prop (Oct 2025). The official help pages confirm "restricted-country rules" are enforced, but the list itself was not captured, and the site's DNS is blocked from the sandbox. The official pages also contradict each other: an EOD example says an intraday dip is no breach, yet another line says "drawdown calculations include unrealized P&L". **Re-open** only if Malaysia is offered at Goat's checkout. |
| Blueberry Futures | KILL | Official help pages: the only platform is BlackArrow (Nelogica; "we do not offer Tradovate, Rithmic, or NinjaTrader"), so our bots have no route in. Bots must be self-built with source code owned and disclosed in advance. Z is banned and W is too (W runs on the friend's code, and "being able to change the settings does not make one yours"). Even on the EOD plan, "live equity … must never fall below the current Minimum Balance at any time", which is not Lucid-like. Malaysia is not restricted. |
| Apex Trader Funding | KILL | Full bot ban, already in the repo (PROPSEARCH8 table). |
| AquaFunded Futures | KILL | "fully automated systems … strictly prohibited" (PropFirmMatch capture). |
| TradersYard | KILL | Its own web and mobile platform only, so there is no bot route. VPN/VPS banned. |
| OneUp | not Lucid-like | $75/mo + $75 activation. The drawdown is not stated as EOD. |
| Directory and web scan | nothing new | Every futures firm the scan surfaced is already in the repo: PROPSEARCH4–9, #878, and the `dir_pfm_*` captures. |

## Result A and B (2026-12-09, `docs/jx_runs/lucidlike_20261209.txt`, re-run identical)
**A. Why Lucid earns ~3x (information only, 5 accounts at $1,300, 2024-26 $/yr):**
| Strategy | (i) EOD, as modelled | (ii) loss limit checked live on open P&L | (iii) = (ii) + $49/mo per account |
|---|---|---|---|
| W | 24,046 | 7,663 | 4,723 |
| Z | 31,321 | 22,139 | 19,199 |
| Session | 9,156 | 1,877 | −1,063 |
- The end-of-day loss limit is most of the edge: it is worth $16.4K of W's $19.3K gap and $7.3K of Session's $10.2K gap.
- Monthly fees are the rest (−$2.9K/yr on 5 accounts).
- With a live check, W's cash need also rises ($7.2K → $8.4K), and Z's more than doubles ($10.4K → $24.7K).

**B. W at Topstep:**
- Chosen W $1,300: 2021-23 $16,964, 2024-26 $3,723, cash $12,627 → **PASS** (bar: ≥ $0, ≥ $3,000, ≤ $15K).
- W $900: 2024-26 $199.
- Coin flip (1 account, 2021-23): real $4,457 vs median −$142 (46% > 0).
- W passes but is the weakest of the three at Topstep on 2024-26. The session streams stay first: +$9.7K on $8.0K cash (FIRMFIT). Z $1,300 makes +$11.7K but fails on cash ($23.9K).

## Decision times
As FIRMFIT:
- trade entries and exits come from each strategy's own bars;
- account events from account state at each close;
- the cell is chosen on 2021–23.

## Records
- `uv run python -m scripts.lucidlike_20261209 | tee docs/jx_runs/lucidlike_20261209.txt` (A and B), re-run identical.
- Ledger rows LL-A, LL-B (+ one per priced firm), CANDIDATES rows, NOTES_JX line.
