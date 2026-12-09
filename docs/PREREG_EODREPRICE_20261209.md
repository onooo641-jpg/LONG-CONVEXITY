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

## Addendum A (pushed before its run): Goat Funded Futures EOD 50K, priced as if allowed
- **Source:** Goat's own help centre (captures `own_goatfut__d2df389d__3731d6b3.txt` EOD Challenge, `__48081c77.txt` Drawdown).
- **Drawdown:** EOD trailing $2,000. Locks at the starting balance in both phases. Goat's own example: "equity dips to
  $49,200 intraday but you close at $50,800. No breach, because the floor is based on your end of day balance".
  This is the Lucid mechanic and is modelled close-only. One other help line says "drawdown calculations include
  unrealized P&L", so a live-check variant is shown as information.
- **Evaluation and limits:**
  - target $3,000, 50% evaluation consistency, no time limit, no minimum days;
  - 50 micros;
  - funded soft daily loss limit $1,250.
- **Payouts:**
  - every 7 winning days of at least $100;
  - 30% consistency per payout period;
  - each request is at most 50% of profit, minimum $500;
  - caps $1,500 / $2,000 / $2,500 / $2,750 (modelled $1,500 then $2,000: conservative);
  - requests twice a month (modelled as 15 days);
  - 80% split.
- **Costs and caps:**
  - activation $0; max 5 funded;
  - price "from $69": modelled $69, with evaluation resets at the same price;
  - $138 shown as information;
  - CrossTrade $588/yr; commission $1.88/micro assumed.
- **Risk points, priced as allowed:**
  - Malaysia: two directories list it as restricted, and Goat's own list was not readable;
  - Z is someone else's code (the help centre allows "your own automated strategies");
  - NinjaTrader is "not available in some countries";
  - funded news 2-minute buffer, not modelled;
  - VPS banned (Jx's own PC).
- **Method:** FIRMFIT cells (Z, W, Session × $900/$1,300). Choice on 2021–23 in the close-only $69 variant; same pass bar.
  `uv run python -m scripts.goat_eod_20261209 | tee docs/jx_runs/goat_eod_20261209.txt`, re-run identical.
- **Other firms settled at Stage 0 (official or directory pages):**
  - BrightFunded: not Lucid-like. Official: "The breach check still runs all day on your live equity".
  - E8 Futures: bots "No" (PropFirmMatch).
  - Trade The Pool: stocks only.
  - NexGen: merged and not selling.
  - Legends: not located.

## Result: five firms (2026-12-09, `docs/jx_runs/eodreprice_20261209.txt`, re-run identical)
| Firm | Chosen cell (close-only reading) | 2021-23 | 2024-26 | Cash | Verdict |
|---|---|---|---|---|---|
| BluSky (1 acct) | W $1,300 | 1,309 | −1,129 | 5,644 | FAIL |
| Elevate X (5) | W $1,300 | 21,667 | 4,898 | 12,653 | passes the bar on this reading, then **FAIL on the breach check** (below) |
| FTMO Futures (3) | W $1,300 Growth | 15,168 | 94 | 14,502 | FAIL |
| Finotive (5) | W $1,300 | 24,093 | −1,039 | 23,173 | FAIL |
| Traders Launch (5) | W 100K $500 | −5,835 | −14,338 | 40,508 | FAIL |

- **Elevate breach check (as pre-registered):**
  - Elevate's page only says open *profits* do not raise the limit ("recalculates its trailing loss threshold after
    a winning trade closes").
  - Its own trader platform (capture `trader.fundedbyelevate.com`) has the breach message "Current Equity of {0} is
    less than Max Drawdown Equity Level of {1}", so the breach is judged on equity, i.e. open P&L.
  - That is the live reading, already priced in PROPSEARCH9 → **FAIL**.
  - Information: on the close-only reading, Session $900 makes $11,895/yr 2024-26 on $4,372 cash, and Z $1,300 makes
    $23,855 on $29,198.
- **Conclusion:** none of the five becomes Lucid-like. Four fail even on the Lucid reading. Elevate's platform judges
  the breach on equity.

## Result: addendum A, Goat EOD 50K (2026-12-09, `docs/jx_runs/goat_eod_20261209.txt`, re-run identical)
- **Chosen cell, close-only, $69:** W $1,300 → 2021-23 $36,388, 2024-26 **$13,931/yr**, cash **$9,324** →
  **PASS (risk: Malaysia, price, close-only reading)**.
- **Coin flip (1 account, 2021-23):** real $9,796 vs median −$1,026 (8% > 0).
- **Information:**
  - at $138 the same cell makes $8,765 on $17,949 cash, which fails the cash bar;
  - with the live check it makes −$209;
  - so the pass depends on both the $69 price and the close-only reading.
- **Rules gate:** the register entry "Goat Funded Futures EOD 50K (W or own streams)" has 0 unknown and 8 risk. It
  was added after the run, against the rules-gate order; the run is kept because the entry changes no modelled value.
- **What decides it:** whether Malaysia is offered at Goat's checkout, and the 50K EOD price shown there. Jx can see
  both at checkout without any email. If either fails (Malaysia blocked, or price above ~$100), Goat is out.
- **Update 2026-12-09 (Jx, from Goat's checkout): Malaysia is restricted → Goat KILL.**
