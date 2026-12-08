# PREREG #860 (2026-12-02): Jx's own five streams (#829) at Finotive Futures and IQ Capital Futures

**Why.** Jx corrected the summary of prop search 4 (#821): the friend does not trade the strategy. Re-reading #821, its kills
were mostly ownership rules ("a system obtained from a friend", "your own strategies", source code), which still exclude the
friend's strategy but **never applied to Jx's own streams**. #841 priced the own streams at every other modelled product
open to Malaysia. Goat and Tradeify are excluded there (Malaysia restricted), and Blueberry was priced. **Finotive Futures
and IQ Capital Futures were never checked for own streams.** Third-party directories (propfirmmatch, saveonpropfirms,
thegodfunded) suggest neither restricts Malaysia; Finotive allows bots on Instant/One-Step; IQ Capital allows bots with full
source access. All of this is unverified until official pages are read.

**Stage 0 (desk, official pages; fetched by GitHub job `uprop6pages` into `data/public/prop6_pages.json.gz`).** KILL a firm
if any of these fails:
1. Malaysia not restricted (official list);
2. fully automated own bots allowed on the product (exact wording recorded);
3. an execution path the repo supports: ProjectX, or NinjaTrader via CrossTrade (Rithmic or Tradovate);
4. rules published in enough detail to model.

Then **rules gate:** a `backtest/rules_register.py` entry covering all 22 categories, with
`uv run python -m scripts.rule_gate` showing no unknown. Every "risk" becomes a written support question.

**Stage 1 (pricing): exactly the #841 method, nothing re-optimised.**
- #829 book (`scripts/p5_robust_829_20261201.book`);
- 5 accounts, one stream each;
- trades scaled to product risk/900;
- `recycle()` with the product's rules, loss limit on open P&L in real time;
- JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

**PASS (per product, same as #841):**
1. 5 accounts ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash on hand ≤ $5,000.

**Knowable at decision:** the replay-gated #829 orders; account rules act on closed trades and open P&L as they happen.

**Compliance read first:**
- account caps;
- copy trading between own accounts;
- one account per IP / device;
- hedging across firms (Jx's streams also run at Lucid);
- news windows.

A clause that bans running the same own strategy at another firm kills that firm for this plan.

```
uv run python -m scripts.own_streams_860_20261202 | tee docs/jx_runs/own_streams_860_20261202.txt
```

## Stage 0 result (2026-12-02, official pages: `data/public/prop6_pages.json.gz`, `data/public/prop6_render.json.gz`)
| Check | Finotive 1-Step 50K | IQ Capital Flex 50K |
|---|---|---|
| Malaysia | OK (on neither the sim nor the live restricted list, help art. 8) | OK (named under "Accepted Jurisdictions") |
| Own bots | OK (art. 29) | OK (terms 7.8; source code on request) |
| Execution path | NinjaTrader (art. 14) → CrossTrade | "NinjaTrader Prop" tile on the product page → CrossTrade |
| Rules published | yes (70 help articles) | yes (rulebook + product data); two values missing |
| **Stage 0** | **PASS** | **PASS** |

**Rules gate** (`uv run python -m scripts.rule_gate`):
- **Finotive:** 1 unknown (commission) and 4 risks: the account-rolling clause, funded news windows, cross-firm hedging,
  promo price.
- **IQ Capital:** 2 unknowns (commission on NinjaTrader Prop; Flex contract cap) and 4 risks: account rolling,
  cross-firm hedging, promo price, payout-day semantics.

**Stage 1 is not run** until the unknowns are answered (support Q21 and Q23 in `docs/SUPPORT_QUESTIONS_20261201.md`).
CLAUDE.md: a product with an unknown category is not backtested or quoted.

Both firms carry an **account-rolling clause**: re-buying evaluations "in the expectation that one will eventually produce
a payout" is reviewed or banned. That is the same family as Topstep's account stacking (Q19). Q22 and Q24 ask it in
writing.

## Addendum A (2026-12-08 04:00 UTC, before running Stage 1): IQ only
- **Gate:** IQ Capital Flex 50K now has 0 unknown categories (support answer 2026-12-07, Q23). Finotive still has 1 unknown
  (commission, Q21), so Finotive is **not** priced.
- **IQ rules:** exactly #874's `IQ_BASE` (`scripts/iq_friend_874_20261207.py`): $3,000 target, $2,000 end-of-day trailing
  loss limit, payout after 5 days ≥ $250, 50% share, $1,000 cap, 90% split, $139 price and reset, $49/mo API fee, 50-micro
  cap. Commission +$0.26 per micro round turn above the engine's $1.24 (IQ $0.75 per side).
- **Drawdown model:** IQ's limit trails the end-of-day closing balance (register, IQ general rules), so the verdict uses
  `realtime_mll=False` (as #837 for TTP). The real-time figure is printed as information.
- **Daily loss limit $1,300:** both readings, soft (per-trade cap) and hard (a hit ends the account). The verdict uses the
  worse of the two.
- **Book:** the #829 book. Risk $900 (1R = 45% of the $2,000 limit, as Lucid). Fills: touch (the #841 method) and through
  (the #850 planning basis). **PASS needs both** to meet the three #841 bars. `certain_only` is not needed: #876 showed
  same-bar exits of 0.0–0.1%.
- **Compliance still open** whatever the result: account rolling (Q24), cross-firm hedging (the streams also run at Lucid;
  anti-hedge across firms required), own-bot terms 7.8, and the 15-second hold rule (≥ 50% of trades held > 15 s; to be
  checked on the book and printed).
- Script `scripts/own_streams_860_20261202.py`; output `docs/jx_runs/own_streams_860_20261202.txt`; re-run identical;
  ledger OWN860; CANDIDATES #860.

## Stage 1 result, IQ (2026-12-08; `docs/jx_runs/own_streams_860_20261202.txt`, re-run identical; ledger OWN860): FAIL
| Fill rule | 2021–26 $/yr (EOD model) | Holdout $/yr | Cash |
|---|---|---|---|
| touch | −$1,888 | −$773 | $20,800 |
| through | −$1,284 | −$949 | $19,939 |

- Soft and hard DLL readings are identical (a one-trade-a-day stream at $900 risk never reaches $1,300). Real-time model
  (information): −$5.1K to −$7.2K. Fill-minute exits 0.03%, so the 15-second rule is not a problem.
- Reading: IQ's payout cap ($1,000 at 50% of profit), $3,000 target and $49/mo API fee per account (~$2.9K/yr for 5
  accounts) consume the streams' edge. The same book makes $12.9K/yr at Lucid. IQ is not added to the plan.
  Finotive stays unpriced until its commission is known (Q21).

- **Correction (2026-12-08):** the run charged IQ_BASE's $49/mo API fee to each of the 5 accounts (~$2,940/yr). The fee is
  CrossTrade's, per user (AUDITW C4), so about $2,350/yr too much was charged. Corrected estimate about +$1.1K/yr
  (2021–26) and +$1.4K/yr (holdout): still FAIL against the $5,000 / $3,000 bars. Cash needed (~$20K) is unaffected.
