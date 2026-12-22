# PREREG CFDFIRMS6 (22 Dec 2026): CFD firm search, round 5 (Jx: "Find more firms cfd")

Same method as CFDFIRMS5 (docs/PREREG_CFDFIRMS5_20261222.md), unchanged:
- **Stage 0a discovery:** directory pages not used before (render `r5dir`: propfirmstop one-step list, consistry rules
  table, propfirmpickr, propradar, propfirmstats rules, bestprops algo/indices lists, propfirmbook EA list, myfxbook forex
  list, NYC Servers list, propfirmscompared, yourfunding, evtradelabs, thepropfirmguide, tradernotion, vettedbrokers,
  signalbots, kestutisbalciunas, quantvps; and pay-after-pass lists: forexive x2, fortraders, tradersunion, hyrotrader,
  forrealfunding) plus web search. Strict name diff against every doc, run log and script in the repo.
  **Priority:** pay-after-pass / small-entry-fee challenges (a failed try costs only the entry fee, the structure that
  made FXIFY Pay Later pass).
- Plus the 18 non-MT5 firms parked in round 4 (bot port needed: priced, flagged "needs port").
- **Stage 0b** (official pages only): MT5 (or API platform for the parked list); own EA allowed without approval;
  Malaysia not restricted; US100/NAS100 offered; rules and price shown. Any fail = out, reason recorded.
- **Pricing:** CFDFIRMS4 Stage A (650-setting grid, worst-3-years choice, gates C1-C4) at 1% risk, then the CFDRESCUE
  risk grid (ER 0.5-2% x RF 0.5-1.5%, firm caps, same choice rule), then Stage B ticks 2024-26 at the bot setting where the
  chosen setting has no tick data. Index leverage: official figure x 0.4 (x 0.8 only where the firm's rules have no lot-size,
  margin-share or all-in limit). Funded profitable-day rules use the engine's funded `min_pd`.
- **Rules gate** (22 categories, 0 unknown) before any pass is reported as buyable; repeat run identical for passes.

## Addendum A (discovery result, before any screening verdict)
Name diff of render `r5dir` (links and table text) plus searches: new to the repo: EZE Funded, Blaze Funded, Clarity
Traders, Eightcap Challenges, Now Trade Funded, Stay Funded, Acid (acidfirm), TenTrade, Ultimate Traders, Shark Funded,
Veilon Trading, Alpha Trader Firm, The Funded Room, FundedHive, Direct Funded Trader, The Prop Trade, PropFunding,
Funding Frontier, Gerchik & Co. Crypto-only names dropped (Klein Funding Crypto, Get Leveraged, Kraken Prop).
Pay-after-pass products at firms already screened: For Traders (bots banned), FTUK Flex (no bots), AquaFunded Pay Later
(Malaysia: instant only), Atlas $1 Access (funded agreement's unpublished loss limits, as round 2): all out on earlier
official reads. Official sites + summaries rendered as `r5off`, with propfirmmap pages of the 18 parked non-MT5 firms.

## Addendum B: Stage 0b first screen (render r5off, official homepages + summaries)
Out: Blaze Funded (20% consistency, 2-3% max floating loss), Clarity Traders (10% funded consistency), Alpha Trader Firm
(EAs banned, propfirmstats), Direct Funded Trader (30% consistency), Acid (site 522), Veilon (certificate error),
PropFunding (refused), Funding Frontier (redirect loop), Stay Funded (domain for sale), Gerchik & Co (discretionary
prohibition + Bank of Russia warning list, propradar; daily profit caps), Ultimate Traders (trailing, discretionary payout
refusal; markets unread). Needs a bot port (not MT5): The Funded Room (TradeLocker), FundedHive (cTrader; pay after pass,
no consistency, Malaysia allowed: noted), the 18 parked firms (DXtrade/Match-Trader/cTrader/TradeLocker).
MT5 candidates, rules pages rendered as `r5rules`: EZE Funded, Eightcap Challenges, Now Trade Funded, TenTrade, Shark
Funded, The Prop Trade.

## Addendum C (before running): screen results and pricing of batch 24
Out (official): EZE Funded (terms: EAs, bots and automated execution prohibited). Now Trade Funded trades only on
LaserTrader (no MT5; "EAs: Yes" in its schedule): priced as needs-port. TenTrade (TenEdge) and Shark Funded (Lite 2-Step)
priced while their EA policies are read (FAQ answers collapsed; PDFs via fetch job `r5pdf`). Eightcap Challenges: rules
only in PDFs (`r5pdf`). The Prop Trade: indices 1:10, own EAs not banned (only shared third-party EAs); challenge rules
not readable yet. Batch 24 rules are written in `scripts/cfdfirms4_20261221.py` (notes per program); index leverage
unread for all: sizing 4 primary (verdict), 12 context. Then the CFDRESCUE risk grid (Shark capped 0.75%) and ticks.

## Addendum D (before running batch 25): TenTrade Instant
TenTrade's Funded-Trader PDFs (fetch job `r5pdf`) say EAs are allowed on Instant/Live accounts but not on evaluation
accounts, so the TenEdge 1-Step challenge (batch 24) is OUT for the bot whatever its figures. TenEdge Instant 100K ($3,200)
and 50K ($1,900) are priced as batch 25 with the same Stage A → risk grid → ticks chain and the lower-of-sizings verdict.
Malaysia is not on TenTrade's or Shark Funded's prohibited lists read so far.

## Addendum E (before running batch 26): The Prop Trade PayFlex Edge 100K
Knowledge base (render `r5tpt`): $9.99 entry, $419 activation after passing; own original EAs allowed (commercial/third-party
EAs banned); Malaysia not on the restricted list; indices 1:10 (sizing 4). Rules as written in batch 26 (notes per
program). TPT Score <= 30% is modelled as best day <= 30% of profit and, as a stricter stand-in for "one or two days",
best day <= 15%; **verdict = lower of the two.** Same Stage A → risk grid (caps: trade idea < 3%, 3% equity protector)
→ ticks chain. Risks recorded, not modelled: 120 s holding guideline (stop-outs as risk management are allowed), news
±5 min on USD red-folder releases (profit removed), ban on copying from accounts at other firms (the bot runs on each
account itself), "own original work" EA condition.

## Result (22 Dec 2026): no new buyable pass
Verdict figure = Stage B ticks 2024-26 (the bot's own trades) against C4 ($10K/yr and $/yr ÷ cash >= 2), lower of the
leverage sizings where index leverage is unread.
- **TenTrade TenEdge Instant 100K ($3,200): FAIL (C4 ratio).** Ticks $13,211/yr at sizing 4 (cash $7,770, ratio 1.7);
  $14,779 at sizing 12 (cash $7,746, 1.9). Bars passed (SIMILAR, $19.5K, coin flip 99th pct). Repeat run identical.
  Rules gate 5 modelled / 13 ok / 4 risk / 0 unknown (risks: commission, 1-minute scalping clause, one-or-few-trades
  payout clause, device policy). TenEdge 1-Step challenge OUT: EAs banned on evaluation accounts.
- **The Prop Trade PayFlex Edge 100K ($9.99 + $419): FAIL.** Ticks $7,273 (TPT 30% model) / $6,997 (15%); 33-61% never paid.
- **Shark Funded Lite 2-Step 100K: FAIL (lower-of).** Ticks $7,081 at sizing 4; $11,463 (cash $3,204) only if index
  leverage is 1:30+ (unread); EA policy not stated in its terms.
- **Now Trade Funded: FAIL** (LaserTrader only; best $7,547 Standard at sizing 12, $4,059 at sizing 4 on bars).
- **Eightcap Challenges: OUT** (rules only in PDFs that refuse automated download, 403; no workaround). **EZE Funded: OUT**
  (bots prohibited). FundedHive / The Funded Room: not priced (cTrader / TradeLocker, bot port needed).
Outputs: docs/jx_runs/cfdfirms4_b24/b25/b26_20261222.txt, cfdfirms6_b24/b25/b26_grid_20261222.txt,
cfdfirms6_b24/b25/b26_ticks_20261222.txt.
