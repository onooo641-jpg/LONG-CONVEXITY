# Re-evaluation 2026-11-29: why new passes have stopped, and where to look next

Jx's instruction: "if you can't find a pass in a long time, re-evaluate". The trigger is three batches in a row with nothing new passing
(D12 #397, D13 #555, NF48 Bursa). Before that, NF44–NF46 and D7–D11 also passed nothing; NF47 is still running.

## 1. What has actually passed (CANDIDATES #1–#778, ~800 ideas)
| Source of profit | Edge | Survives older eras? |
|---|---|---|
| **Firm rules cap your loss** (prop recycling) | Topstep, Lucid | yes (2016–26; coin flip positive) |
| **Exchanges force-sell leveraged traders at any price** | #529 family: #389, #520 and #522 combined, on HL, Binance, dYdX, Paradex, Luno | **yes: every era tested** (Binance spot 2018–19, perps 2020–26, HL 2023–26) and every R check |
| **Approved roles paid by order flow** | UniswapX quoting, CoW solving | needs approval |
| **Issuers underprice public sales** | NF43 hedged token sales | too few events to test old eras |

Everything else that "passed" at some point was later found to be one of three things:
- **regime-dependent:** #397, #555, #569;
- **fragile or concentrated:** #536, #683;
- **capital-heavy:** #351 futures momentum, parked.

## 2. Why new ideas keep failing (the pattern)
1. **Multi-day directional holds** (#397, #555, D7–D11) pass on 2023–26 and fail in 2018–22. The recent era rewards them; older
   eras punish them. **They are bets on market regime, not structural edges.**
2. **Public price gaps between venues have closed** (funding gaps, basis, cross-copy gaps, NF17/NF19/#208).
3. **New venues are thin.** Data is noisy, and prints are not fillable (NF14–NF19).
4. **The forced-selling mechanism works only where the forced seller is mechanical:** crypto liquidations. When the forced seller is
   human or institutional, it fades with the era. On Bursa (NF48) it was strong in 2019–23 and negative in 2025.
5. **Most remaining ideas are too small or too rare:** a few events a year, or prize pools shared by many.

## 3. Conclusion
- The search has reached **diminishing returns**. Each new batch has a low chance of a durable pass.
- The edges that work are already found and validated: **prop + #529**, with approval-gated upside from UniswapX, CoW and NF43.
- **The expected value now lies in executing and scaling those edges, not in more searching.**

## 4. Redirect (in order)
1. **Make the forward tests that start 2026-12-01 run correctly**:
   - dry-run the radar jobs (N10/N10b/N10c, N18, N15, N19) on current data now, so the #529 paper test cannot fail silently.
     The Jan 26 go/no-go depends on it.
2. **Scale #529 within the rules:**
   - more SC-unlisted venue capacity (the dYdX 300-order route via short-term orders: forward-measured in N18);
   - Luno capacity (N19).
3. **Approval-gated roles:** the UniswapX benchmark (running), and the CoW solver build when onboarding reopens.
4. **NF43:** check each sale as it opens.
5. **Further NF batches only in the "mechanical forced seller, exit within a day" family,** and only where data is clean:
   - NF47 (DEX-only tokens) is the last open one;
   - next would be **lending-liquidation flows on-chain** (Aave/Morpho liquidation sell-offs into DEX pools), which are mechanical forced
     sellers.
6. **Stop:**
   - D-track re-tests of directional ideas;
   - TradFi forced-selling ideas (they fade);
   - cross-venue gap ideas (closed).

## Step 1 done (2026-11-29): forward-test readiness
- **Dry run:** the radar jobs ran on GitHub from 2026-11-15 into a scratch folder (`scripts/radar_forward_dryrun.py`, summary
  `data/public/radar_dryrun_summary.json`). The real logs were not touched.
  - **No errors** in N10/N10b, N10c, N13, N14, N15, N17, N18 or N19.
  - Each job produced fills: N10 31, N10b 14, N18 345 (dYdX 8), N19 6, N15 2. N10c confirmed 93% of fills at minute level.
  - The dYdX order-priority log wrote 3,848 rows.
- **Preview** (not part of any registered test, two weeks only): HL #389 −2.41% over 31 fills; #520 same-day −3.59%;
  N18 other venues +1.59%. A weak fortnight is within the backtest's range (worst harsh month on $15K ≈ −$1.8K).
- **Review scorer:** written now, exactly as registered in WK2 addendum 1 (`scripts/review_529_forward.py`, unit test
  `tests/test_review_529_forward.py`), so the 2027-01-26 go/no-go is computed by code fixed in advance.

## Correction 2026-12-01: the #529 row of section 1 was wrong
The "survives older eras: yes, every era tested" entry for #529 rested on a merged book with a look-ahead
(`docs/PREREG_529_EXECUTOR_20261201.md`). The executable part (#522 alone) has a bad year (Binance 2022, −5.92%/fill) and a
start-risk 1 in 10 of −$25K on a $15K pot. The only own-capital edge class that survives every era is now **none**. What
survives: prop recycling (firm rules cap the loss) and approval/event-gated roles.
