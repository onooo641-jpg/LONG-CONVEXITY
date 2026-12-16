# PREREG CFDNEW (2026-12-16): a NEW strategy built for CFD/perp prop rules (not W, not Z)

Jx: "Should be completely new strategy not W or Z because completely different thing, try."
Lessons kept from CFDSWEEP/CFDSWEEP2/CRYPTOSTOCK: firm rules from the firm's own pages before any pass; real leverage
caps and per-trade rules; one account (copy bans); out-of-sample check on data not used to choose anything; no rule
evasion (no all-in "binary" bets, martingale, grid, account cycling: these are banned at Propr/MFP and most CFD firms).

Data: NQ 1-minute bars (`ict.data.load("1m")`) as the US100 CFD price. US100 cost 1.5 index points per round trip per
micro-equivalent (2× = 3 pts). FX 1.5% on positive $/yr. Overnight financing (CFD swap) 7%/yr of notional per night
held, ×3 on Fridays (0% reported as context only). Engine: `recycle()` via the CFDSWEEP helpers, leverage cap applied.

Products (one account each; rules as recorded in CFDSWEEP Addenda B/D and CRYPTOSTOCK; any pass still needs the
firm's own pages + rules gate):
| key | product | floor | daily | cons | split | payouts | lev (US100) | price |
|---|---|---|---|---|---|---|---|---|
| OFP | OFP Instant 100K | 5% static (equity) | 3% | – | 80% | 30 d | 1:20 | $1,499 |
| BG | Blue Guardian Instant Standard 100K | 6% trailing | 3% | 20% | 80% | on demand | 1:10 | $779 |
| IFUNDS | IFUNDS Instant 100K | 6% static | – | – | 50% | on demand | 1:20 | $2,200 |
| EVER | Evercrest Static Instant 100K | 5% static | 3% | 20% | 80% | 14 d | 1:20 | $1,699 |
| PROPR | Propr 1-Step Max 50K, DLL on | 5% static; target 10% | 3% | – | 80% | on demand | 1:40 | $495 |
| VELO | Velotrade Classic 1-Step 100K | 7% static; target 10% | 4% | – | 80% | on demand | 1:20 | $499 (assumed) |
| TPL-H | template: instant 6% static, balance-based | 6% | 4% | 20% | 80% | 14 d | 1:20 | $1,000 |
| TPL-C | template: 2-step 8/4, 8% static, balance-based | 8% | 4% | – | 90% | 14 d | 1:20 | $500 |

## Stage 1: does the rule structure itself pay? (zero-edge strategy)
Strategy R (random brackets): each trading day, one entry at a random minute 09:35–14:30 New York time, random
direction (seeded), stop S points, target k·S points, exit at 15:55 if neither is hit; same-bar stop and target →
stop. Grid S ∈ {15, 30, 60}, k ∈ {1, 2, 4}, risk per trade ∈ {0.5%, 1%, 2%} of account size (≤ daily limit),
20 seeds. Window 2016-01..2026-10. Statistic: median over seeds of $/yr (worse leverage case is the product's own cap).
Reported per product: the best cell's median $/yr and share of seeds positive. **Kill-only use:** this stage decides
nothing on its own. If no product has a cell with median > 0, the structure does not pay by itself, and a new strategy
must carry its own edge (Stage 2 judges that).
Inputs known at each decision: entry minute and direction from the seed (fixed before the day); size from risk %.

## Stage 2: three new strategies, fixed in advance (published index anomalies, no parameter search)
- **N1 overnight long:** buy US100 at 15:55 NY, sell at 09:35 next session, every session.
- **N2 overnight long in uptrend:** as N1, only when the 15:55 price is above the 200-session average of 15:55 prices
  (known at entry).
- **N3 turn of month:** buy at 15:55 on the last trading day of the month, sell at 15:55 on the 3rd trading day of the
  new month.
No stop (time exits); MAE/MFE from 1-minute bars while held (gaps included). Size = notional exposure L × account size,
L ∈ {0.5, 1, 2, 3, 5, 10}, capped at the product's leverage. Costs: 1.5 pts per round trip per micro-equivalent + swap.
Windows: L chosen on **2016-2020** (best ROI with $/yr ≥ 0); then **2021-23** and **2024-26** read once.
**PASS (per strategy × product):** 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49%, 2024-26 at 2× cost > 0, both
neighbouring L steps > 0 in 2024-26, and the same strategy on own capital (no prop, L = 1, 2016-26) has a positive
return net of costs (an edge that exists without the firm). Context also reported: swap at 0%.
Inputs known at each decision: entry/exit clock times fixed; N2's filter uses prices up to entry; L from 2016-20 only.
A PASS then goes to the firm's own pages (overnight/weekend holding allowed, swap rate, Malaysia, EAs) and the rules gate.

## Stage 1/2 first run (`docs/jx_runs/cfdnew_20261216.txt`), BEFORE the firm's own rules: not a verdict
Stage 1: zero-edge random brackets have a positive median at OFP ($39,948/yr), VELO, TPL-H, IFUNDS, BG, TPL-C, EVER
(all at 2% risk). Stage 2: N3 (turn of month) "PASS" at OFP (L=5: 2016-20 $20,449, 2021-23 $14,461, 2024-26 $17,774/yr,
cash $10,493, 169%); N1/N2 fail everywhere (own-capital net negative after swap); N3 own capital +$1,140/yr.
**OFP's own T&C (`prop7_render_inst39`, ofpfunding.com/terms-and-conditions, Schedule A) then showed the 1% Rule:**
"your floating PnL must not exceed −1% of the account size ... the account will be closed immediately", on Instant
Lite/Classic/Pro/Prime (and the homepage's current instant product). Only **Instant Plus** has no risk limit
(100K: leverage 1:100*, daily 3%, overall 6%, no target, min 5 trading days, no consistency; price not on the page).
Restricted jurisdictions: Russia, Iran, Iraq, North Korea, Syria, Afghanistan, Yemen, Somalia (Malaysia not listed).
Prohibited: news-gap trading, "unusual trading behaviour" at OFP's discretion, abuse via software/AI.
So the OFP "PASS" above used rules OFP does not have; it is void.

## Addendum A (2026-12-16, before running): OFP on its own rules
Products (100K, one account, 80% split judged though Schedule A says 100%, payouts every 28 days, index leverage 1:20
because "1:100*" is starred):
- **OFP-R** (1% Rule products, e.g. Instant Pro: 3% daily, 5% overall): 1% Rule modelled as an immediate account
  breach whenever a trade's floating loss (MAE, gaps included) reaches 1% of account size.
- **OFP-PLUS** (Instant Plus: 3% daily, 6% overall, no risk limit, no consistency).
Prices are not yet read from OFP's page (render `ofp41` queued): each product is priced at $300/$600/$1,000/$1,500/$2,000
and the highest fee that still passes is reported as the breakeven.
Strategies: Stage 1 random brackets (risk 0.25/0.5/0.75% for OFP-R; 0.5/1/2% for OFP-PLUS) and N1/N2/N3 (L grid as
before). Same windows and PASS bar as Stage 2 (risk or L chosen on 2016-20; 2021-23 and 2024-26 read once; 2× cost;
neighbours). For the random brackets this is a structure-only test: a pass there means the payout rules pay a zero-edge
strategy, which then needs OFP's discretion clause ("unusual trading behaviour") weighed before any money.
Minimum trading days (5 or 10 per 28 days) are not modelled (N3 trades about 5 days a month: flagged).

## Addendum A result (`docs/jx_runs/cfdnew_ofp_20261216.txt`) and why it is not a verdict
Random brackets and N1/N2/N3 "passed" widely at OFP (e.g. random OFP-PLUS $1,000 fee: 2024-26 $39,836/yr; N3 OFP-PLUS
L=3: $16,340/yr). An independent simple simulator (payout only at each 28-day review) gave much less for the same trades
(seed 1-3, OFP-PLUS, 2016-20: $13-32K/yr vs the engine's $38-49K): `recycle()` lets an account's **first** payout happen
at its first profitable close (it only spaces payouts after the first). OFP pays at the 28-day review. Mechanical fix:
`XFARules.payout_review_days` (default off; test `tests/test_payout_review.py`).
OFP's own homepage (render `ofp41`): Instant **Lite** 100K costs **$200** (80% split) / $240 (100%): 3% daily, 5% overall,
"1% Rule (soft rule)", 5% profit target, 5 min days, 28-day account duration, monthly payout, no consistency.
"Instant Plus" is still sold (homepage tab; a Plus payout is advertised). Plus and Classic 100K prices: render `ofp42p/c`.
The homepage calls the 1% Rule a "soft rule"; the T&C says the account "will be closed immediately": the hard reading is judged.

## Addendum B (2026-12-16, before running): OFP with review-day payouts
As Addendum A, with `payout_review_days=28` (and no other payout spacing), products:
OFP-R (5% overall, 3% daily, 1% Rule), OFP-CLASSIC (T&C: 10% overall, 5% daily, 1% Rule, 25% consistency),
OFP-PLUS (6% overall, 3% daily, no risk limit, no consistency). Fees $300-$2,000 as before; verdict at the real price
once read (Plus/Classic from `ofp42p/c`). Lite is not modelled (one-shot 5% target in 28 days; rules for what happens
after a Lite reward are not on the pages read). Everything else unchanged.

## Addendum C (2026-12-16, before running): OFP "Classic" as sold on ofpfunding.com today
Render `ofp42p_ofp42c` (homepage price table after clicking Classic, $100,000, 80%): **$335**; profit split 80%,
"minimum withdrawal 5%", leverage 1:100*, daily 3%, overall 6%, **1% Rule: no**, no profit target, no min/max days,
news allowed, **bi-weekly payouts, consistency 20%**. (This differs from the T&C's Schedule A "Classic"; the live table
is used. The Plus click did not register; Plus stays unpriced.)
Model: 100K, $335, 6% static floor (from start/after reward), 3% daily, consistency 20% (best day ≤ 20% of profit since
the last payout), payouts on 14-day reviews (`payout_review_days=14`), 80% split, index 1:20.
"Minimum withdrawal 5%" read two ways: (a) a payout needs ≥ 5% of size in profit ($5,000) — **judged**; (b) no minimum —
context. Strategies and selection as Addendum A/B (random brackets = structure test; N1/N2/N3; risk/L chosen on 2016-20;
2021-23 and 2024-26 read once; same PASS bar).

## Addendum D (2026-12-16, before running): OFP "Plus" as sold today
Render `ofp43` (homepage after clicking Plus, $100,000, 80%): **$670**; split 80%, minimum withdrawal 5%, 1:100*,
daily 3%, **overall 5%**, **1% Rule: no**, no target, **min 5 trading days**, no max, news allowed, **bi-weekly**
payouts, **no consistency**. Platforms (T&C 6.1): cTrader, Match Trade, TradeLocker, OFPTrader (cTrader/TradeLocker allow
automation; bots are not named in Schedule B, which bans software that "might manipulate, abuse, or give an unfair
advantage": priced as if allowed, flagged). OFP's trading-rules page has sections (prohibited strategies, instruments
and leverage, payouts, account merging, IP address) that did not render: still to read.
Model: 100K, $670, 5% static, 3% daily, 14-day reviews, 80%, index 1:20, no consistency.
Judged reading (strictest): payout needs ≥ $5,000 profit (min withdrawal 5%) AND ≥ 5 days with a trade close since the
last payout. Context readings: no minimum withdrawal; no minimum days. Strategies/selection/PASS bar as Addendum A.

## OFP: KILLED at Stage 0 re-check (before Addendum D's verdict)
PropFirmMatch lists OFP as unlisted with **14 warnings** (render `ofp44`, third-party): payouts denied at OFP's
discretion as "gambling" (one case: largest loss 1% of account), as "copy trading" by an automated system, and after
"strategy verification" videos; support changing reasons. TradeLocker's OFP listing (search snippet; the page 404'd
in the render) marks Expert Advisors "No ... termination". A strategy whose profit comes from OFP's payout structure is
exactly what this discretion targets, and Jx's standard needs the own bot permitted. Addendum D is recorded as context.

## Addendum E (2026-12-16, before running): the bot-friendly firms where the zero-edge test was positive
- **BG** Blue Guardian Instant Standard 100K (PropFirmStats, third-party; official pricing page 404): $779, 6% trailing
  (closed balance, locks at start as the template), 3% daily, 20% consistency, 80%, on-demand payouts, index 1:10,
  Guardian Shield = trade closed at 1% floating loss (modelled as the loss capped at 1%, not a breach). EAs allowed
  (third-party). Not modelled: Instant Standard bans news trading.
- **VELO** Velotrade Classic 1-Step 100K (own pages, `cryoff36`): 10% target, 4% daily, 7% static, equity-based, 80%,
  on-demand; Nasdaq only via the **QQQ perp at 5×** (no NAS100 CFD); cost = 2.7 bps of notional per round trip;
  funding 0.03% of notional per day held over 00:30 UTC (weekends included); API/algos allowed ("genuine market
  risk"); bans overleveraging, account rolling, grid/HFT/tick scalping. Price not read → $300/$500/$800 grid.
Strategies: random brackets (structure test) and N3 (only Stage 2 strategy with an own-capital edge). Selection and
PASS bar as Addendum A (risk/L on 2016-20; 2021-23, 2024-26 read once; 2×cost; neighbours). A random-bracket "pass" is a
structure finding only: before money it needs a real rule-based strategy and the firm's payout record checked.

## Addendum E result (2026-12-16)
Output `docs/jx_runs/cfdnew_bgvelo_20261216.txt`.
- **BG** at $779: random brackets best S=60 k=4 1%: 2016-20 $905, 2021-23 $5,406, 2024-26 $5,325/yr, ROI 49%,
  cash $10.9K: judged **fail** by the script (ROI at the 49% bar, not above it; Topstep baseline).
  N3 fails (−$551/yr in 2024-26). **BG: KILL.**
- **VELO Classic 1-Step**: N3 L=5 passes only at a $300 fee (2024-26 $9,096/yr, 2021-23 $814). It fails at $500 and
  $800. The real price (search snippets of Velotrade's own table, 2026-12-16) is **$1,075 list, $806 discounted**, so
  the judged cell is $800: **fail**. Random brackets fail at every fee (2024-26 ≤ $289/yr).

## Addendum F (2026-12-16, before running): Velotrade PRO 1-Step 100K
Own pages (render `cryoff36`, velotrade.com/challenges and FAQ): PRO 1-Step = 10% target, 3% daily (from the higher of
balance/equity at 00:30 UTC), **3% static** max drawdown on equity, min 5 trading days, no consistency rule, 80% split,
API/EAs allowed. Price (search snippets of Velotrade's table): **$558 list**, $446 with the 20% code. Same instrument,
costs and funding as Addendum E. Fees judged: $558 (list) and $446 (context). Strategies, selection and PASS bar as
Addendum E. Min 5 trading days is not modelled (it only delays passing; optimistic).

## Addendum F result and CFDNEW verdict (2026-12-16)
Output `docs/jx_runs/cfdnew_velopro_20261216.txt`: Velotrade PRO at $446/$558: no random-bracket or N3 cell has 2016-20
≥ 0 (3% static equity floor at 5× QQQ). **KILL.**

**CFDNEW: KILL.** N1/N2 lose on own capital; N3 (turn of month) has a small own-capital edge (+$1,140/yr at L=1 on
$100K) but passes only on paper at OFP (killed: 1% rule, EA ban on TradeLocker, discretionary "gambling" payout
denials) or at a Velotrade Classic fee of $300 (real $806–1,075). Blue Guardian and Velotrade PRO fail. The structure
finding stands: instant CFD rules with on-paper payouts can pay a zero-edge strategy, but the firms where that holds
defend with discretionary payout denial; the bot-friendly firms with a payout record do not pay.

## Addendum G (2026-12-16, before running): independent re-check of the OFP live figures (Jx asked)
Context only (OFP stays killed on payout record unless Jx decides a live probe). A new simulator written from the
rules text, not calling `recycle()` or `M.series`, replays the same trades (same 20 seeds, same cells: Classic S=30 k=1
2% at $335; Plus S=15 k=4 2% at $670; 1.5 pts cost, 1:20) per window (each window starts with a fresh account):
- account bought at the window start and after each breach (fee charged then); reviews every 14 days from the
  account's first trade; at a review the trader is paid 80% of profit since the last payout if eligible, and the
  balance and floor reset;
- breach when balance − trade MAE ≤ −floor (Classic 6%, Plus 5%) or trade MAE ≥ 3% (one trade per day);
- eligibility: profit ≥ $5,000 (judged; $0 context); Classic best day ≤ 20% of profit since last payout; Plus ≥ 5 days
  with a close since the last payout;
- $/yr = cash at window end / years, 1.5% FX on positive; cash needed = worst dip of the cumulative cash line.
Report: medians and per-seed comparison with the engine. If any window's median differs from the engine by > 25%, the
independent figure is the one quoted to Jx and the gap is explained.

### Addendum G result
Output `docs/jx_runs/cfdnew_indep_20261216.txt`. Medians, independent | engine: Classic $335: 16-20 $11,135 | $11,057;
21-23 $23,541 | $24,037; 24-26 $26,739 | $23,084 (cash $3,015 | $3,350). Plus $670: $44,547 | $44,204; $73,088 |
$67,947; $37,615 | $33,854 (cash $8,375 | $8,710). All windows within 16%; the engine is the lower figure, so the
engine figures stand. 100% of seeds positive in every window. Turnover: Classic buys ~12 accounts/yr, Plus ~20/yr.

## Addendum H (2026-12-16, before running): "normal-looking" risk (context only)
OFP's official rules page (render `ofp44`, ofpfunding.com/trading-rules) has no written "gambling" rule; it lists
news straddling, cross-account hedging/martingale, arbitrage, HFT, copy trading (including across one's own accounts),
public third-party EAs and platform exploits, and reserves holistic evaluation of "the spirit" of trading. The
third-party denials cite one loss far larger than typical wins and very uneven lot sizes. Question: what does the same
structure earn at risk 0.5% and 1% per trade (the T&C's 1% Rule level), same 20 seeds, independent simulator, best
S∈{15,30,60} and k∈{1,2,4} chosen on 2016-20 median? Context only; no pass verdict.

### Addendum H result
Output `docs/jx_runs/cfdnew_lowrisk_20261216.txt` (medians, $/yr): Classic 0.5%: 2024-26 $5,662; Classic 1%: $7,814;
Plus 0.5%: $4,227; Plus 1% (S=15 k=4): 16-20 $13,220, 21-23 $25,288, 24-26 $24,387, cash $6,365, 46 accounts bought in
2024-26. Correction to the OFP kill note: OFP's own rules page bans only *public/commercial third-party* EAs built to
exploit the platform, not a trader's own bot (the TradeLocker snippet was third-party); copy trading across one's own
accounts is banned. OFP stays out on the discretionary payout-denial record unless Jx decides a live probe.
