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
