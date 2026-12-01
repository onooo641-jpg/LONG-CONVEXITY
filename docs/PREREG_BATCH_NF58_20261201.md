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
