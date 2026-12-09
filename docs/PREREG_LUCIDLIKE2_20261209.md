# PREREG LUCIDLIKE2 (2026-12-09): find a futures firm whose loss limit ignores open P&L

## Why
- Goat was the only Lucid-like firm found. Jx checked Goat's checkout: Malaysia is restricted.
- LUCIDLIKE part A: the loss limit ignoring open P&L is about 85% of Lucid's edge.

## Stage 0: a firm survives only if all of these hold
1. Its own pages say an intraday dip below the floor is no breach, i.e. the breach is judged on closing balance.
2. Bots allowed, for W (Jx's settings on the friend's code) or the session streams.
3. Malaysia not restricted on its own list. Unreadable: priced as allowed and marked risk.
4. Reachable without a VPN, with a platform our bridge can drive (NinjaTrader/CrossTrade, Tradovate or TopstepX-like API).

## Data
- Breach-basis tables and new names from directories (cryptoslate, aurafy, thepropfirmguide, damnpropfirms,
  tradersunion, Tradovate's prop list, pipback).
- Official pages for Atlas Funded Futures and Hydra Futures.
- All fetched via `scripts/prop7_render.py` (GitHub Actions; public pages only, no login, no geoblock workaround).
- Directory claims only pick names. The verdict on criterion 1 needs the firm's own wording.

## Pricing
- Survivors get:
  - a 22-category register entry, written BEFORE pricing;
  - an addendum pushed before the run;
  - the FIRMFIT method (Z, W, Session × $900/$1,300, the firm's cap or 5 accounts, worse of on-time and 1-min-late,
    choice on 2021–23).
- Pass: 2021–23 ≥ $0, 2024–26 ≥ $3,000/yr, cash ≤ $15K. Coin flip on 1 account. Re-run identical.
- Decision times as FIRMFIT.

## Records
- Ledger, CANDIDATES and NOTES_JX rows; the Stage 0 table goes here.

## Stage 0 so far (2026-12-09)
- **FFN Standard MAX 50K meets all four criteria, from its own rules pages** (captures in `data/public/propverify/`):
  - Article 3.1: "An intraday dip below the drawdown during an open trade is NOT caught by the system (unlike live
    drawdown systems)"; "updates once at the END of each trading session". This is Lucid's rule.
  - Article 12.1: Malaysia is not on the restricted list.
  - FAQ: "Automated trading is allowed but at the discretion of FFN" (risk).
  - Article 7.1: the same bot may run on at most 5 FFN accounts.
  - Live funding comes only by promotion review, not forced. FFN's live accounts check the floor continuously.
- **Already priced:** FFN2 PASS priced as allowed. W $1,300: 2024-26 $10,626/yr on $11,600 cash.
  - coin flip real $6,995 vs median −$1,655 (4% > 0);
  - $178 list price → $8,920/yr.
  - Source: `docs/jx_runs/ffn2a_20261209.txt`, re-run identical.
- Pending: render of breach-basis directories, Atlas Futures and Hydra Futures (GitHub Actions).

## Stage 0 kills (render landed, 62 pages, `data/public/prop7_render_dirbreach_atlasfut_hydrafut.json.gz`)
- Atlas Funded Futures: the official rules page breaches on equity in real time. KILL on criterion 1.
- Hydra Futures: official pages breach on equity and ban automated trading. KILL on criteria 1 and 2.
- The breach-basis directories named no close-only firm that is not already checked.

## Addendum B (2026-12-09, written before any run): FFN STEADY 50K, and the Promotion Review fix for Standard MAX
**New fact from FFN's own article 4.3 (captured 2026-12-09):** a Promotion Review starts at a trader's 4th payout
request on one Sim Funded account, OR at 10 payouts in total since the last review. In every outcome **all** the
trader's Sim Funded accounts close. The payout that triggered the review is still paid. The optional $1,000 for
declining an offered promotion is discretionary, so it is counted as $0. This covers every FFN Sim Funded account, so
the FFN2 Standard MAX result ($10,626/yr) did not model it. That is a mechanical fix, not a parameter change.

**How the review is modelled.** The engine runs each account chain on its own and cannot close all five chains at
once, so two readings are used:
- **Verdict:** each funded account ends after its **2nd** payout. 10 per review across 5 accounts works out to 2 each.
  A new evaluation is then bought.
- **Information:** each funded account ends after its **4th** payout. This ignores the 10-in-total trigger and is an
  upper bound.

**FFN STEADY 50K (article 2.5):**

| Phase | Rule | Model |
|---|---|---|
| Price | $229 list, "often" 50% off at $114.50; no activation | Verdict $114.50; information $229 |
| Reset | $180 list, $90 at 50% off | $90 with $114.50; $180 with $229 |
| Evaluation | Target $3,000; $2,000 EOD trailing drawdown, locks at start + $100 | |
| Evaluation | No daily loss limit | No per-trade cap |
| Evaluation | 52% consistency; at least 2 winning days of $150 or more | |
| Funded | Buffer $2,000; no consistency | |
| Funded | 5 winning days of $150 or more per payout cycle | The counter resets after each payout |
| Funded | Net rule | The balance must exceed the balance left after the last payout |
| Funded | Payouts | Min $500; cap $1,000 for payouts 1–3, $1,250 from the 4th; 90% split |
| Funded | $10,000 global cap per payout event | Not binding with 5 × $1,250 |
| All | Activity rule as Standard MAX: 3 days with realised P&L in every 29 | |
| All | Contract cap not stated for STEADY | Standard MAX's 4 minis / 40 micros used (risk) |
| All | News flat ±1 min for T1 events | Not modelled (risk, as FFN2) |
| All | Funded reset ($625) | Not used |

**Breach basis.** The STEADY page contradicts itself:
- "intraday swings don't fail the account, only the EOD trailing balance matters";
- "If you hit your drawdown at any point at all this will result in a failed account".

So the verdict uses close-only (FFN's general article 3.1), and **live check** is run as information. If live check
fails the bar, the STEADY result is marked as depending on the close-only reading.

**Cells and bar:** same as FFN2 and FIRMFIT:
- Cells: Z / W / Session × $900 / $1,300, on 5 accounts. Every figure is the worse of on-time and 1-min-late entry.
- Choice is made on 2021–23.
- PASS: 2021–23 ≥ $0, 2024–26 ≥ $3,000/yr, cash ≤ $15K.
- Coin flip: 1 account, 200 runs, seed 1.
- Also reported: Standard MAX re-priced under the verdict and information review readings (same cells, FFN2's $89 price).

**Script and output:**
- Script: `scripts/ffn_steady_20261209.py`. Output: `docs/jx_runs/ffn_steady_20261209.txt`.
- Run twice and check the output is identical. The register entry is written before the run.
