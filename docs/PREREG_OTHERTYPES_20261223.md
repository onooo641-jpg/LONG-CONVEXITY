# OTHERTYPES: firm types other than CFD and futures (Jx: "I meant other types of firms", 23 Dec 2026)

## A. Perpetuals firms with bots allowed, never tested with a strategy search
Velotrade was only priced with W at 1.5 points of cost (16 Dec); its own page says 0.02% per side on indices and 0.03% on crypto, no spread markup. DojiFunded and TradoVault were never read.
| Program (100K unless stated) | Fee | Targets | Max / daily | Split, payout | Cost per round trip index / crypto | Source |
|---|---|---|---|---|---|---|
| Velotrade 2-Step | $769 | 10% + 5% | 10% static / 5% | 80%, 14 days, 5 days traded | 4 bp / 6 bp | own llms.txt (9 Dec) |
| Velotrade 1-Step | $1,075 | 10% | 7% / 4% | same | same | own |
| Velotrade PRO 200K | $1,114 | 10% | 3% / 3% | same | same | own |
| DojiFunded 2-Step Classic | $805 | 10% + 5% | 8% / 5% | 80%, on demand | 5.3 bp (Ostium) / 12 bp (GMX) | own price page via search; rules via reviews |
| DojiFunded 1-Step | $899 | 10% | 6% / 3% | same | same | same |
| TradoVault 2-Step | $700 assumed | 8% + 5% | 8% / 5% | 70%, 7 days, 5 days traded | 2.5 / 10 bp assumed | own pages via search |
| TradoVault 1-Step | $700 assumed | 10% | 6% / 3% | same | same | same |
Leverage 20 index / 10 crypto (optimistic where unread). Not modelled, all of which would only lower the result: Velotrade's 20x-fee cap on the first two payouts, 0.5% qualifying days. So this is kill-only.
Search, markets (NQ, ES, BTC, ETH, BTC+ETH), choice on 2016/18-2023 and pass bar C1-C4 exactly as CFDOTHER2. A pass goes to Stage 2 (separate 1-minute replay).

## B. Seed-allocation programmes
- Axi Select: OUT. AxiTrader is on the Securities Commission Malaysia alert list (2 Aug 2024); needs own live deposit up to $20,000.
- Darwinex Zero: monthly fee (about EUR 38), no loss limit to buy cheaply, 15% of profit on notional EUR 30,000 allocations (up to 375,000) lasting 3 months; risk normalised to 3.25-6.5% monthly VaR. Estimate: bot's monthly returns 2016-26 scaled to 6.5% VaR, 15% of high-water profit on (i) 3 stacked minimum allocations every month, (ii) EUR 375,000 x 3 as an upper bound. Pass bar $10K/yr on (i); (ii) is context.

Known when: every entry uses the close of the signal bar; allocation size is fixed in advance.
