# Batch NF58 #804 (2026-12-01): US odd-lot tender offers (re-opening parked #326)

**Why this idea, from what has worked and failed.** Edges that survive share three things: someone else pays, the capacity cap
shuts out large players, and the rule is fixed rather than a forecast. Prop recycling has all three; the wick family turned out
to be a market forecast.
- In an issuer tender offer (Form SC TO-I, often a "Dutch auction" buyback), shares tendered by holders of **fewer than 100
  shares** are usually accepted in full, without proration ("odd-lot priority").
- The issuer pays a premium over the market. Buying 99 shares after the announcement and tendering them collects it.
- Size is capped at 99 shares per deal per identity, which is why it is not competed away by funds.
- #326 was parked on 2026-11-22 only because SEC EDGAR asks automated clients for a contact e-mail. This batch uses a generic,
  non-personal client name (no personal data is sent).

**Decision-time table (CLAUDE.md rule of 2026-12-01).**
| Decision | Input | Known when |
|---|---|---|
| Select the event | SC TO-I filed; offer document contains an odd-lot priority clause | at filing (day 0) |
| Enter | buy 99 shares at the **close of the first trading day after** the filing date | day 1 close |
| Skip | day-1 close ≥ the maximum offer price (no premium left) | day 1 close |
| Exit (outcome) | final purchase price from the final results (SC TO-I/A or results press release); a terminated offer is sold at the close of the termination date | after the offer ends; this is the outcome, not an input |

**Data.**
- SEC EDGAR full-text search: SC TO-I filings containing "odd lot", 2015-01..2026-10, plus each offer's amendments for the
  final price.
- Daily prices from Yahoo chart data, fetched by GitHub Actions.
- Tickers from SEC `company_tickers.json`. Filings with no resolvable ticker or price are **counted and reported** (a
  survivorship check), not silently dropped.

**Payoff per deal.** 99 × (final price − day-1 close) − commissions ($1 per side) − a voluntary corporate-action fee. The fee is
reported at **$0 and at $50** per deal (broker fees for tenders are not verified).
- **Capital:** 99 × day-1 close, held from day 1 until payment.
- **$/yr:** the sum over deals divided by years. Deals overlap in time; peak capital is reported.

**Parsing check.** Prices come out of filing text by pattern. A random 20 parsed deals are listed in full (offer terms and final
price) so they can be checked by hand. Parse rate is reported. If fewer than 60% of filings parse, Stage 1 is inconclusive and
the parser is fixed before Stage 2 (a mechanical fix).

**Stage 1 (pilot, kill only):** filings 2024-01..2026-10. KILL if the median deal profit at the $50 fee is ≤ $0.

**Stage 2 (full, 2015–2026), PASS needs all of:**
1. mean deal profit at the $50 fee > $0 with t ≥ 2;
2. ≥ $1,500/yr at the $50 fee and ≥ $3,000/yr at $0;
3. no bad year (a year with ≥ 5 deals and a negative total at the $50 fee);
4. top deal < 30% of total profit.

Even a PASS goes to a forward paper log of the next 5 deals, plus a broker check (Malaysia account, voluntary tender support,
fee) before money.

**Also in this batch: #803 Stage 1** (refund-protected token sales, `docs/PREREG_BATCH_NF57_20261201.md`). Data source to be
found; the rules are as registered there.

```
uv run python -m scripts.batch_nf58_20261201 | tee docs/jx_runs/batch_nf58_20261201.txt
```

## Addendum #805 (registered 2026-12-01, before its data is fetched): reverse-split round-up
**Mechanism.** When a US company's reverse-split terms round fractional shares **up** to one whole share, a holder of 1
pre-split share receives 1 post-split share, worth about the split ratio times the pre-split price.
- **Who pays:** the issuer, by its own stated terms.
- **Capacity:** 1 share per account. One identity and one account only; no multi-account farming.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Select | an 8-K or proxy states the reverse split ratio, that fractions are rounded up, and the effective date | filing day 0 |
| Enter | buy 1 share at the close of the first trading day after the filing, if it is at least 2 trading days before the effective date | day 1 close |
| Exit (outcome) | sell at the close of the first post-split trading day | after the split |

**Data.**
- EDGAR full-text search for 8-K / DEF 14C / PRE 14C filings 2019–2026 containing "reverse stock split" and "rounded up".
- Yahoo daily prices with split events. Yahoo adjusts history for splits, so the unadjusted pre-split price = adjusted price ÷
  split ratio, using the ratio Yahoo reports.

**Payoff per event:** post-split close − unadjusted pre-split buy price − $2 commissions.

**Key unknown:** whether the retail broker actually passes the round-up through. Many reports say yes, others say cash in lieu
(third-party). Stage 1 reports two lines:
- the payoff if rounded up;
- the payoff if paid cash in lieu, which is about −2% of a tiny stake.

**Stage 1 (pilot, kill only):** events 2024-01..2026-10. KILL if the median round-up payoff ≤ $0.

**Stage 2 (2019–2026), PASS needs all of:**
- mean round-up payoff > $0 with t ≥ 2;
- ≥ $1,500/yr at the observed event frequency;
- no bad year (a year with ≥ 10 events and a negative total);
- top event < 30% of profit.

**Even a PASS needs a broker check before money:** one live 1-share test on a Malaysia-accessible broker, at about $1 of risk.

## Addendum #810 (registered 2026-12-01, before its data is fetched): going-private odd-lot cash-outs (US)
**Mechanism.** To deregister (fewer than 300 holders of record), a small US company does a reverse split, often followed by a
forward split. Holders of fewer than N shares (e.g. 1,000) are cashed out at a stated price, frequently above market. Larger
holders are unaffected.
- **Who pays:** the issuer.
- **Capacity:** at most N − 1 shares per holder, which keeps funds out.
- **Fixed rule:** the cash-out price and threshold are in the filing.
- **One identity, one account.** Shares held in street name: the broker passes the cash-out through, or not. This is checked
  with the filings' own wording about street-name holders.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Select | Schedule 13E-3 (or a proxy / information statement) states a reverse(/forward) split with a cash price per pre-split share for holders below a threshold | filing day 0 |
| Enter | buy (threshold − 1) shares, capped at **$5,000**, at the close of the first trading day after the filing; skip if that close ≥ the cash-out price | day 1 close |
| Exit (outcome) | the cash-out price, paid at the effective date | completion |
| Exit if abandoned | the close 5 trading days after the abandonment filing | when it happens |

**Data.** EDGAR full-text search 2015–2026: forms SC 13E3, SC 13E3/A, DEF 14A, DEF 14C, PRE 14A, PRE 14C, containing "reverse
stock split" with "cash" and "fractional"; snippets around the cash price and threshold; final amendments for completion or
abandonment. Yahoo daily prices.

**Payoff per deal:** shares × (cash-out price − day-1 close) − $2.
- **Capital** is held from day 1 to the effective date. Holding time is reported; it is often 2–4 months.
- **Return is also reported annualised on capital.** Deals with no completion record are reported separately: unknown is not a
  win.

**Stage 1 (pilot, kill only):** filings 2022-01..2026-10. KILL if the median deal ≤ $0, or the completion rate of resolved
deals is < 70%.

**Stage 2 (2015–2026), PASS needs all of:**
- mean > $0 with t ≥ 2;
- ≥ $3,000/yr;
- no bad year (a year with ≥ 3 deals and a negative total);
- top deal < 30% of profit.

Then a forward paper log and a broker street-name check.

## Addendum ROI (registered 2026-12-01, before any NF58 data was seen; both fetch runs still in progress)
Jx: what counts is a high return on the money tied up. $1K/yr on $10K is not an edge for him.
- **Added PASS condition for #804, #805 and #810:** annual profit ÷ **peak capital ≥ 50%**.
  - **Peak capital** is the largest total of position costs open at the same time.
  - **Holding windows:**
    - #804: from day 1 to 5 days after the final-results filing;
    - #805: from day 1 to the first post-split day;
    - #810: from day 1 to the completion or abandonment filing, or **180 days** if no such filing is found (a conservative
      assumption).
- **Also reported:** annual profit ÷ time-weighted average capital.
- The $/yr floors already registered stay as they are, including #805's $1,500/yr. Jx accepts ≥ $1K/yr overall, but the
  per-test floors are not lowered after registration.

## Addendum #811 (registered 2026-12-01, before its data is fetched): fractional round-up in stock mergers and spin-offs
**Mechanism.** Where a stock-for-stock merger or a spin-off rounds fractional entitlements **up** to one whole share, one share
of the target (or parent) bought after the announcement receives one whole new share. When the exchange ratio is below 1, that
new share is worth more than the share bought.
- **Who pays:** the issuer, by its own terms.
- **Capacity:** one round-up per holder.
- One identity, one account.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Select | 8-K, S-4, 424B3 or Form 10 states the exchange or distribution ratio and that fractions are rounded up (reverse splits excluded: that is #805) | filing day 0 |
| Enter | buy 1 share at the close of the first trading day after the filing | day 1 close |
| Exit (outcome) | on completion, the new share is sold at its first close; on a spin-off, the parent share is sold that day too; an abandoned deal is sold 5 days after the abandonment filing | completion |

**Payoff:** value received − buy price − $2. Capital = the buy price. Holding runs to completion; 180 days is assumed if no
completion record is found.

**Pass:** same as #805 (Stage 1 2024–26 KILL if the median ≤ $0), plus the ROI condition (≥ 50%/yr on peak capital).
**Expected to be rare.** If fewer than 10 events are found in 2015–26, the result is recorded as "too rare to be an income
source", whatever their payoff.

## Result #804 (2026-12-01, `docs/jx_runs/batch_nf58_20261201.txt`, re-run identical): FAIL by the registered rules
- **First run:** parse rate 57%, below the 60% bar → inconclusive.
- **Mechanical parser fix** (denominator unchanged; tests added): "US$" and "U.S.$" prefixes, ADS wording, and a final price
  read from results text only when it falls inside the offer range. Parse rate **60%** (493 of 819).
- **Not parseable by construction:** 174 closed-end funds pricing at % of NAV (#811-CEF, queued) and split-off share-exchange
  offers (GE/Synchrony, J&J/Kenvue, Danaher; new idea #812).
- **Stage 1 (2024–26):** 15 deals, median +$29 at the $50 fee → passes the kill check.
- **Stage 2 (2015–26):** 114 deals (9.6/yr); median capital $2,310; median hold 36 days.

| Check | Result | Bar |
|---|---|---|
| Mean at the $50 fee | **+$258/deal** (t 3.70, win 60%) | > $0, t ≥ 2 ✅ |
| $/yr at the $50 fee | **$2,491** | ≥ $1,500 ✅ |
| $/yr at a $0 fee | **$2,973** | ≥ $3,000 ❌ (by $27) |
| Bad years | none (11 of 12 years positive; 2025 had one deal) | none ✅ |
| Top deal | 17% of profit | < 30% ✅ |
| Profit / peak capital | **2%/yr** (peak $136K, from WTM at $860–$1,350 × 99 shares) | ≥ 50% ❌ |
| Profit / average capital | 47%/yr (average $5,263) | reported only |

- **Verdict: FAIL.** The rules are not redefined after seeing the data.
- **Reading:** a real and consistent small edge: about $2.5K/yr, positive almost every year, t 3.7. Only 114 of the 819
  filings could be scored end to end, so the true deal count is higher. That cannot be assumed into a pass.

## #804b (registered 2026-12-01 AFTER seeing #804; forward paper log only, never a historical pass)
- **Change:** #804 with a per-deal cap: skip any deal where 99 shares at the day-1 close cost more than **$5,000**.
- **Origin:** designed from the WTM outlier seen above.
- **Use:** only a forward paper log of the next 10 qualifying deals. It needs mean > $0 at the $50 fee, plus a broker check
  (Malaysia account, voluntary tender support, fee) before any money.

## Desk #812 (2026-12-01): split-off exchange offers: KILL by the ROI arithmetic
- The ROI condition (annual profit ÷ peak capital ≥ 50%) equals: premium per event × events per year ≥ 50%, when events do not
  overlap.
- Split-off exchange offers give about 7–10% (e.g. J&J/Kenvue, GE/Synchrony), but only about 1–3 a year → 7–30%/yr.
- They cannot reach 50% at any size, so no data run.

## Addendum #813 (registered 2026-12-01, before computing it): closed-end fund tender offers priced at % of NAV
- **Data:** the 174 #804 filings whose offer is priced at a percentage of NAV, all with an odd-lot clause (selected by the same
  "odd lot" search).
- **Exchange-traded funds trade at a discount to NAV**, and the tender buys at 95–99.5% of NAV. Odd lots are accepted in full.
- **Decision-time table:**

| Decision | Input | Known when |
|---|---|---|
| Select | SC TO-I offer document says the price is a % of NAV, with an odd-lot clause | filing day 0 |
| Enter | buy 99 shares at the close of the first trading day after the filing | day 1 close |
| Exit (outcome) | the dollar purchase price stated in the results amendment | after expiry |

- **Final price:** FINAL_PATS first, then the looser "at a price of $X per share" read from results text. Unlike #804, no range
  is known in advance, so the sanity check is final ÷ day-1 close between 0.8 and 1.25. Outside that is a parse error and is
  dropped and counted.
- **Payoff, costs and pass:** exactly as #804: 99 × (final − day-1) − $2 − fee ($0 and $50).
  - Stage 1 (2024–26) KILL if the median at the $50 fee ≤ $0.
  - Stage 2 PASS needs all of: mean > $0 with t ≥ 2; ≥ $1,500/yr at the $50 fee and ≥ $3,000 at $0; no bad year; top deal < 30%;
    **profit ÷ peak capital ≥ 50%/yr**.

```
uv run python -m scripts.batch_nf58_20261201 --nav | tee docs/jx_runs/batch_nf58_nav_20261201.txt
```

## Result #813 (2026-12-01, `docs/jx_runs/batch_nf58_nav_20261201.txt`, re-run identical): inconclusive (data)
- **Filings:** 326 unparsed #804 filings → 28 NAV-priced offers with a market price → **1** with a dollar final price in the
  results text.
- **Why so few:** most NAV-priced filers are non-traded vehicles (interval funds, non-traded BDCs and REITs such as CION, MSIF,
  KBSR). They cannot be bought on an exchange, and Yahoo has no price for them.
- **Not pursued further** without a NAV-history source for exchange-traded closed-end funds.

## Addendum #814 (registered 2026-12-01, before its data is fetched): small going-private cash mergers (Schedule 13E-3)
**Mechanism.** A controlling holder or an affiliate buys out the minority for cash. A 13E-3 is required because an affiliate is
on both sides. In illiquid small caps, the stock can trade well below the agreed cash price until completion. Funds cannot
trade size there, so the spread stays for small buyers.
- **Who pays:** the acquirer's fixed price.
- **Capacity:** liquidity. Position capped at **$5,000** and at 10% of the day-1 dollar volume.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Select | SC 13E3 states a merger with a cash price per share | filing day 0 |
| Enter | buy at the close of the first trading day after the filing; skip if close ≥ cash price | day 1 close |
| Exit (outcome) | the cash price at completion | completion filing |
| Exit if terminated | close 5 trading days after the termination filing | when it happens |

**Data.** EDGAR full-text search 2015–2026: SC 13E3 and SC 13E3/A containing "merger" and "per share in cash"; snippets for
price, completion and termination. Yahoo daily prices with volume.

**Payoff:** shares × (exit − day-1 close) − $2.
- **Holding:** day 1 → completion or termination filing; 180 days if neither is found.
- **Also reported:** the completion rate, and deals with no resolution as a separate count.

**Stage 1 (2022–26, kill only):** KILL if the median ≤ $0, or completion of resolved deals < 70%.

**Stage 2 (2015–26), PASS needs all of:**
- mean > $0 with t ≥ 2;
- ≥ $1,500/yr;
- no bad year (≥ 5 deals and a negative total);
- top deal < 30%;
- **profit ÷ peak capital ≥ 50%/yr**.

## Mechanical data fixes (2026-12-01; #805 Stage 1 printed, #810 had no prices; rules unchanged)
- **#805:** Yahoo's split-adjusted history reflects every later split. Serial reverse-splitters therefore made the
  "unadjusted" price wrong (dollar figures of billions).
  - **Fix:** fetch each ticker's full split history to today. Unadjusted price = adjusted ÷ the product of all reverse-split
    ratios after that day.
  - Already visible and unaffected by the fix: median +$4.06 (2024–26), win 85%, about 120 events/yr.
- **#810:** the four-phrase query found only about 13 going-private 13E-3 filings, none with prices.
  - **Fix:** the same forms (SC 13E3, SC 13E3/A) with only "reverse stock split". The rules, parser and pass criteria are as
    registered.
  - No #810 outcome had been seen.

## Results #805, #810, #811, #814 (2026-12-01; re-runs identical)
- **#805 reverse-split round-up: FAIL** (`docs/jx_runs/batch_nf58b_20261201.txt`; full split history used after the data fix).
  - 574 events 2019–26 (73/yr; 2024–26: 121/yr). Median 1-for-20; median buy $0.36.
  - **Mean +$2.95/event** (t 10.51), win 75%, no bad year. ROI 729%/yr on peak capital ($30).
  - **But only $216/yr** (2024–26: $324/yr), far below the $1,500 floor. The return on money is extreme; the dollars are tiny.
  - If the broker pays cash in lieu instead: −$2.25/event (commission only).
- **#810 going-private cash-outs: inconclusive (data).**
  - The simpler query found 85 companies; 24 have terms parsed. Parser fixes: par value is excluded, and exhibits from the first
    60 days are read.
  - Most companies have no ticker or price: they deregistered, so they left the current SEC ticker list and Yahoo.
- **#814 13E-3 going-private cash mergers: inconclusive (data)** (`docs/jx_runs/batch_nf58_814_20261201.txt`).
  - 160 companies; the parser was fixed for "US $ 120 . 00" and per-ADS prices.
  - **111 have no ticker or price**, because completed take-privates are delisted. Only 2 pending deals can be priced, with a
    median spread of +36.7%.
- **#811 merger/spin-off round-up: inconclusive (data).**
  - 4,192 filings carry the phrase, but completed mergers delist the target, so its price is gone from free sources. Not scored.
- **Common cause:** free data (Yahoo, and SEC's current ticker list) drops delisted companies. Every completed corporate event is
  missing, and only pending ones remain: a survivorship bias in reverse. Testing #810, #811 and #814 properly needs
  delisted-inclusive daily prices (a paid source). **That is Jx's decision (spending).**

## #804b forward log automated (2026-12-01)
`scripts/forward_804b.py`, daily via `.github/workflows/forward_804b.yml`; log at `data/forward/nf58_804b_log.csv`.
- **Same parsers** as #804.
- **Entry:** the first close after the filing. **Skip** if 99 shares cost more than $5,000, or the close is at or above the
  maximum offer price.
- **Exit:** the final price from the results amendment.
- **Bar, as registered:** mean > $0 at the $50 fee after 10 closed deals. Then a broker check before money.

## Data addendum (2026-12-01, before any new outcome is seen): delisted prices from Tiingo for #810 and #814
- **Source:** Tiingo daily prices (free key from Jx, used only in sandbox commands, never written to the repo).
  - Probe: TWTR 2022 present; DVLY and UITA (OTC, going-private) present.
- **Tickers:** extracted from each company's own filings ("under the symbol 'XXXX'") by job `unf58tickers` on Actions, plus the
  current SEC ticker list.
- **Ticker reuse check:** PULS is now an ETF. A price series is accepted only if the deal's cash price ÷ the day-1 close is
  within 0.5–2.0, the same sanity bar as before. Anything else is counted as "ticker mismatch".
- **The rules, parsers and pass criteria of #810 and #814 are unchanged.**
- **Pacing:** the free tier allows about 50 requests an hour.

## Resolution addendum #814 (2026-12-01, registered before any #814 outcome is seen)
**What was seen first.** A smoke run on 135 of 143 Tiingo jobs printed only counts: 13 scored, all "unresolved", median entry
spread +4.8%. No P&L, completion rate or exit was looked at.

**Bug (mechanical).** The EDGAR full-text data labels every amendment with the root form "SC 13E3". The scorer looked for
"SC 13E3/A", so no deal could ever resolve. Also, the saved snippets centre on the price wording, not the outcome: only 9 later
filings carry the registered completion phrase.

**Fix (measurement only; selection, entry, sizing and pass criteria unchanged):**
1. **Amendments** = any later filing of the same company (filing date after the first SC 13E3), whatever its form label.
2. **Completion and termination from the price series** (Tiingo, delisted included). Each rule uses only what has happened by
   its date.
   - **Completed:** the series stops trading at least 30 days before the data end, and its last close is ≥ 95% of the cash
     price. Exit at the cash price on the last trading day (a cash merger pays the cash price at closing).
   - **Ended below the price:** the series stops with the last close < 95% of the cash price. Exit at that last close; it is
     counted as "terminated or delisted unpaid" (conservative).
   - **Still trading** 400 days after the filing: exit at the close on day 400; counted as terminated.
   - **Still trading at the data end,** under 400 days: mark at the last close; counted as unresolved and left out of the
     resolved-deal statistics, as registered.
   - A completion or termination phrase in a later filing that comes earlier overrides the price rule's date.
3. **Holding period** = day 1 → that exit day (capital is tied up until then).

## Results on Tiingo prices (2026-12-01; re-runs identical)
- **#814: KILL at Stage 1** (`docs/jx_runs/batch_nf58_814_tiingo_20261201.txt`; resolution addendum applied).
  - 15 of 160 companies priced: 87 still have no ticker or price, 42 have no parsed price.
  - Status: 7 completed, 6 terminated or delisted unpaid, 2 unresolved.
  - Stage 1 (2022–26), 6 resolved deals: completion 33% (bar 70%), median +$76.
  - One 2023 deal shows +$65K on $5K of capital, which is almost certainly a price or ticker error. The KILL does not rest on
    it: completion alone fails.
- **#810: FAIL** (`docs/jx_runs/batch_nf58_810_tiingo_20261201.txt`).
  - 7 deals scored (61 of 85 have unparsed terms). All 7 won, at a median premium of +28.5%.
  - But $271/yr: the cash-out thresholds cap the position at a few hundred dollars. ROI 5%/yr on peak capital.
- **Conclusion:** with delisted prices available, US going-private deals give no edge of useful size. Every NF58 idea is now
  closed except the #804b forward log.
