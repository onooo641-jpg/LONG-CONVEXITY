# PREREG EODREPRICE (2026-12-09): re-price "end-of-day" firms on the Lucid reading

## Why
- LUCIDLIKE part A showed that whether open losses count is most of Lucid's edge. W at Lucid makes $24.0K/yr with
  the loss limit on closed balance and $7.7K/yr with it checked live on open P&L.
- Lucid's page says "Unrealized gains and losses do not affect the drawdown calculation" (support.lucidtrading.com 16033858).
- Five firms whose pages say "end-of-day" drawdown were priced with the loss limit checked live on open P&L. The
  register calls that the "conservative" choice; their pages read so far do not say open P&L breaches.
- CLAUDE.md (2026-12-08) says an unclear point is priced as if allowed and marked risk. These firms were never priced
  that way.
- LUCIDLIKE part C also wrongly said "no other firm is Lucid-like". FFN, TTP and IQ were already modelled close-only.

## Firms (each firm's own script, rules and pass bar unchanged; only `realtime_mll` and `realtime_eval` set to False)
| Firm | Script | Why the live check was an assumption |
|---|---|---|
| BluSky Launch 50K | `ps9_blusky_20261209` | register: "breach checked on open P&L (conservative)" |
| Elevate X Titan TrueEdge 50K | `ps9_elevate_20261209` | register: "trailing recalculated after closed winning trades (not open profit); breach checked on open P&L (conservative)" |
| FTMO Futures Growth / Pro | `ps9_ftmo_20261209` | register: "EOD trailing, checked on open P&L (conservative)" |
| Finotive 1-Step 50K | `finotive_20261209` | own help: 1-Step "End of Day trailing" (the Instant account is intraday); breach timing not stated |
| Traders Launch | `traderslaunch_20261209` | own page: "EOD drawdown, no intraday trailing"; register: "breach checked on open P&L (conservative)" |

- Not re-priced:
  - FFN, TTP, IQ and Lucid are already close-only.
  - Topstep, DayTraders, TradeDay, Boxcar and NextPropTrader state a live or intraday breach on their own pages.
  - Bulenox Opt 2: separate check after this run.
- Goat Funded Futures gets its own addendum, written and pushed before it is priced: register entry, Malaysia marked risk.

## Rule
- Each firm's script runs unchanged (cells, account count, worse of on-time and 1-min-late, choice on 2021–23,
  coin flip, pass bar).
- The only change is `realtime_mll=False, realtime_eval=False` on every rules object the script uses.
- Decision times are those of each firm's own script.
- The 22-category register entries stay. The "drawdown" category for each firm becomes **risk**: close-only priced,
  not verified.

## Verdict
- A cell that passes on the close-only reading is a **PASS (risk: close-only reading)**.
- For each pass, I then read that firm's official pages for breach timing:
  - pages say open P&L breaches → FAIL;
  - pages silent → stays risk, and the firm goes into the one batched question only if it beats the marginal option.

## Records
- `uv run python -m scripts.eodreprice_20261209 | tee docs/jx_runs/eodreprice_20261209.txt`, re-run identical.
- Ledger row EOD-RP, CANDIDATES row, NOTES_JX line.
