# Search gate (2026-12-01): checked BEFORE an idea is pre-registered or any data is fetched

Jx: "find high potential, not sloppily." Today's NF58 problems came from registering before checking the data:
- #805 printed impossible dollar figures until the split history was fixed;
- #810's search query was too narrow;
- #810, #811 and #814 lost their completed deals to delisting;
- #814 was mislabelled KILL before being corrected to inconclusive.

Each gate is written into the pre-registration with its evidence. An idea that fails a gate is recorded in CANDIDATES as a desk
result and is not built.

| # | Gate | Pass condition | Evidence required |
|---|---|---|---|
| G1 | **New** | mechanism not already in `docs/CANDIDATES.md` (grep the mechanism, not the name) | the grep |
| G2 | **Access** | Jx can do it legally from Malaysia, one identity: the venue accepts MY residents; it is not on the SC alert list, or the risk is stated | official page, quoted |
| G3 | **Someone pays / structural reason** | a named payer (issuer, sponsor, forced seller, rule) and a reason it is not competed away (a capacity cap, an access barrier, a mandate) | one paragraph |
| G4 | **ROI arithmetic** | premium per event × events per year ≥ 50%, and $/yr at a realistic size ≥ $1,000 | numbers with sources |
| G5 | **Durability** | the payer's reason persists across market regimes; not a forecast of the market | one paragraph; if regime-dependent → reject |
| G6 | **Data survives the event** | free data keeps the instrument after the event (no delisting loss), with ≥ 30 historical events reachable | a **probe run** (structure plus counts) before the pre-registration |
| G8 | **Firm rules complete (prop products)** | every one of the 22 categories in `backtest/rules_register.py` is filled from the firm's own pages, with a source; `uv run python -m scripts.rule_gate` shows no unknown for the product. Every "risk" is a written support question before any money | the register entry + gate output (added 2026-12-02 after the Lucid/DayTraders/FFN/TTP/Topstep reversals) |
| G7 | **Executable replay possible** | every decision input has a known time; no outcome-based merges or selections | the decision-time table |

**Ranking among ideas that pass:** expected $/yr × probability that it survives the full test. Only the top 1–3 are built at
a time, and each is built fully (probe → pre-registration → scorer with tests → run → re-run → record) before the next starts.

## Gate log
| Date | Idea | Failed gate | Evidence | What would unblock it |
|---|---|---|---|---|
| 2026-12-01 | #814 microcap take-privates (also #810, #811) | G6 data | Yahoo and SEC's ticker list drop delisted names (111 of 160 missing); Stooq serves a bot challenge to every request, even AAPL (`data/public/gate814_probe.json`); getting past it would be bot evasion → not attempted | delisted-inclusive US prices: Tiingo free key or EODHD (~$20/mo); Jx's decision |
| 2026-12-01 | #815 hedged IPO allocations | G2 access | Moomoo MY US IPOs only for SC Sophisticated Investors; IBKR eligibility unpublished | Jx: Sophisticated Investor status, or the IPO section in IBKR |
| 2026-12-01 | #803 refund-protected token sales | G6 data | CryptoRank 403 to Actions; GeckoTerminal ~6 months only | Jx: CryptoRank past-sales CSV export |
| 2026-12-01 | #814 via SEC filings only (no market data) | G6 coverage | 25 random 13E-3 companies (`data/public/gate814b_probe.json.gz`): a post-announcement "latest practicable date" close is found in 10 (40%), mostly larger deals with full proxies (Nuvei, Taro, Starz); microcaps rarely disclose one; the pre-announcement price is not a tradable entry | still needs delisted-inclusive prices |
| 2026-12-01 | #815 history | G6 n | HIP-3 pre-IPO perps (`data/public/gate815_markets.json`): 2 US IPOs so far (SpaceX, Cerebras); the rest are China/HK listings | n=2: descriptive only; access (G2) decides whether a forward test is worth it |
| 2026-12-01 | #815 | G2 access (final) | Jx: not a Sophisticated Investor; no IBKR US-IPO access | closed |
| 2026-12-01 | #814, #810, #811 | G6 data (final) | Jx declines a data account (Tiingo or paid) | parked |
| 2026-12-01 | near-miss #537/#540 (new-perp fade/bleed shorts) | G5 durability | pre-2025 listings −7.70% (t −2.07) / −0.29%; only 2025–26 positive (+3.37% / +7.18%): a regime, and a time-split search would have negative search years | none (regime) |
| 2026-12-01 | near-miss #447 (Pendle PT dislocations) | G4 ROI | ~1.2%/event × ~10/yr ≈ 12%/yr < 50% | — |
| 2026-12-01 | near-miss #626/#627 (Bittensor subnet momentum) | G5 durability | a directional momentum bet; 3 subnets = 87% of profit | forward N16 only |
| 2026-12-01 | near-miss #462 (recurring-buy calendar variant) | G5 durability | its confirmation #493 decayed (+2.4% → −0.1%) | — |
| 2026-12-01 | near-miss #455 (mid-month 401(k) futures long) | G4 ROI | Batch F out of sample: about $3.2K/yr on $15K capital at 10× notional (CAP $150K), about 21%/yr; 50% needs 20×+ leverage on index longs (a 5% drop wipes it) | — |
| 2026-12-01 | near-miss #531 (natural-gas winter premium) | G4 ROI | about +13.35%/winter on notional, one trade a year (t 1.25); 50% needs about 4× leverage on natural gas | — |
| 2026-12-01 | #821 prop search 4 (8 firms) | Stage 0 rules (G2 access) | Tradeify, Blueberry, Finotive, Goat, IQ Capital ban or block a strategy shared with another person; Traders Launch has no ProjectX/NinjaTrader path | Bulenox, BluSky: one support question each |
| 2026-12-01 | Right-sign re-test scan (24 h plan item 5): 51 CANDIDATES rows that failed with a positive effect | G4 ROI / G5 durability | Rows with a real payer are yields of 8–28%/yr (Bluefin LP #203, HLP #205, Gains #225, SKY #228, Akash #735): a configuration search cannot lift them to the 50% bar. Directional right-sign rows (#455, #462, #537/#540, #547, #626) are already in forward logs or failed time splits. Rows that are statistical but tiny (#569, #636, #555) are under $5K/yr. None was re-run: no configuration space with a payer is left untried. | SKY re-test 2027-01-07 (registered); forward logs N13–N21 |
| 2026-12-02 | #803 refund-protected token sales (re-probe) | G6 mostly / G4 ROI | Plain fetch of 19 launchpads (`data/public/launchpad_probe.json.gz`): Kommunitas, Seedify, BuidlPad 403; Ordify, SatoPAD unreachable; the rest JavaScript-only. Rendered (`data/public/launchpad_render.json.gz`, `scripts/launchpad_render.py`): only ChainGPT Pad readable. Its terms: refund window "1 Hour" (Dropee) or "NA" (idOS); vesting e.g. 25% at TGE + 8 months; KYC required; allocation by staking the platform token; raises $100–250K split across many buyers. A 1-hour put on a small, partly vested allocation ≈ low thousands $/yr at most, before the staking risk | a launchpad with a long (≥ 72 h) unconditional refund on fully unlocked tokens, Malaysia-eligible, and a readable sale history |
| 2026-12-30 | The bot's trade on oil or currencies, on the messy mornings | G4 arithmetic (and G6 data) | Needed after costs and the 57% haircut: +0.10 stops at half size, +0.20 at full size (`docs/jx_runs/secondvalue_20261230.txt`). Costs: EURUSD moves about 0.35% on a day (09:04-17:00 UTC, event days 2024-26, repo data), so the stop is about 4 to 5 pips; FundingPips' $5 a lot plus 0.2 pip spread = about 0.15 stops. Oil: no commission, spread not measured, 2-3 cents (my estimate) against a stop of about 16 cents = 0.12-0.18 plus stop slip. US100: 0.05. So +0.3 to +0.5 stops before costs would be needed; the US100's clean mornings made +0.31 / +0.50, the nine other markets tested -0.19 to +0.17 after their costs. Published support exists for oil only (Holmberg, Lönnbark, Lundström 2013, futures 1983-2011, costs not stated in the abstract). Free prices: the read-only MT5 login holds one month. Price quote for the needed hours only (nothing bought): oil 2016-26 $3.41 and 2010-15 $1.71, euro futures $5.29 and $2.66 (`docs/jx_runs/databento_quote_secondmarket_20261230.txt`) | much lower costs at a firm, or prices for free |
