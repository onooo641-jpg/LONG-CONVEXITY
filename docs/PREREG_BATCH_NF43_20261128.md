# Batch NF43 (#750–#752): public token sales hedged on Hyperliquid's pre-launch perps (issuer-subsidised discount) — registered 2026-11-28

**Disclosure first:**
- Before this file was written, I looked at hyperp prices for the five events below while checking whether the idea was worth
  registering (an exploratory desk computation).
- The event list below is therefore defined by an **objective rule**, not picked from results. The analysis is economics and
  eligibility, not a significance test.
- No pass from this file can lead to money without the Stage 2 forward paper log, Jx's KYC and Jx's approval to spend.

**Why this is structural (someone else pays):**
- Issuers deliberately price public sales below market to spread ownership (U3 in `docs/IDEAS_UNCHARTED_20261125.md`).
- Buying **every** sale and holding lost money: −46%, 6 of 41 above the sale price (third-party). The loss comes from the post-launch
  slide.
- Where Hyperliquid lists a **pre-launch perp (hyperp)** of the same token, a buyer can lock the sale-to-market gap before launch by
  shorting the hyperp, then deliver the tokens at launch. The post-launch slide no longer matters. This is ordinary hedging on
  public venues: no rule evasion, one KYC'd person.

**Event rule (objective):**
- Every public token sale 2024-01..2026-11 that has a published per-token sale price for non-US buyers, **and** a Hyperliquid hyperp
  listed before the token's launch (TGE), from the #385 hyperp list in `docs/jx_runs/uncharted_hyperp_20261125.txt`.
- **Matched from public reporting (third-party, sources in the result section):**
  - PUMP (pump.fun ICO, $0.004, 2025-07-12);
  - XPL (Plasma on Sonar, $0.05, non-US fully unlocked at launch);
  - WLFI (public sale at $0.015 and $0.05, 20% unlocked 2025-09-01);
  - MON (Coinbase sale, $0.025, 2025-11-17..22);
  - MEGA (MegaETH on Sonar, $0.0999, 2025-10-27..30).
- Hyperps with no public sale (airdrop-only or private) are excluded: LIT, LINEA, 0G, MET, CC, STABLE, FOGO, INIT, BABY, ANIME,
  2023–24 names.

**Hedge date:** the later of (hyperp's first HL day) and (sale end, when the allocation is known):
- PUMP 2025-07-12;
- XPL 2025-08-22;
- WLFI 2025-08-23;
- MON 2025-11-22;
- MEGA 2025-11-03 (allocations published after the sale; first HL close after 2025-11-01 used).

**Launch (exit) date:** the first spot day from the #385 list; WLFI uses the 2025-09-01 unlock.

| # | Variant (per $1,000 of allocation bought; HL taker 0.045% on hedges; funding from `hl_funding`) |
|---|---|
| 750 | **Full hedge:** short all unlocked tokens at the hedge-date close and deliver at launch. Locked gain = unlocked share × (hyperp/sale − 1); locked shares keep launch value, reported separately. **Collateral needed** = hedge notional × (1 + max run-up before launch) / 1 (no leverage credit). |
| 751 | **No hedge, sell at launch close** (the unlocked share; locked share valued at launch) |
| 752 | **Cost-lock hedge:** short just enough tokens to lock 1.5 × the purchase cost at the hedge price; sell the rest at launch close. Smaller collateral. |

**Stage 1 (historical economics) "worth pursuing" bar:** all of
- variant 750 or 752 has a positive gain in **every** event (no event loses);
- median gain ≥ +50% of allocation;
- the collateral need for 752 ≤ 2 × the allocation in the median event.

**Stage 2 (forward, required before money):**
- Paper-run the next 3 qualifying sales: a hyperp exists and the sale price is published.
- For each, the Stage 0 desk checks:
  - **Malaysia eligibility** on that sale's terms (Sonar lets each project set jurisdictions; Coinbase likely does not serve Malaysia
    (third-party); pump.fun excluded US/UK only);
  - KYC;
  - unlock for non-US buyers;
  - allocation size actually received.

**Known risks:**
- allocation scaling in oversubscribed sales (MegaETH 27.8×; a $2,650 baseline for ≥ 5,000 participants);
- eligibility;
- launch delays (MEGA: 6 months between sale and launch, with funding paid on the short);
- hyperp squeezes (XPL +211% after hedge);
- sale cancellations;
- custody and contract risk.

**Script/output:** `scripts/batch_nf43_20261128.py` → `docs/jx_runs/batch_nf43_20261128.txt`, re-run identical.

## Result, Stage 1 historical economics (2026-11-28; `docs/jx_runs/batch_nf43_20261128.txt`, re-run identical): **WORTH PURSUING**
**Mechanical note:** the first print added WLFI's locked 80% at the launch price. Those tokens could not be sold or hedged at
launch, so the bar is judged with locked tokens valued at **zero**, as the "reported separately" line above intended.

| Event | Sale → hyperp at hedge → launch | Run-up after hedge | #750 full hedge | #751 sell at launch | #752 cost-lock (collateral) |
|---|---|---|---|---|---|
| PUMP | $0.004 → ×1.74 → ×1.44 | +5% | +$749 | +$435 | **+$706** ($1,568) |
| XPL | $0.05 → ×11.6 → ×25.6 | **+211%** | +$10,962 (collateral $36,000) | +$24,632 | **+$22,862** ($4,662) |
| WLFI $0.015 (20% unlocked) | → ×20.1 → ×15.6 | +46% | +$15,427 (of which locked $12,449) | +$14,558 | +$14,883 |
| WLFI $0.05 (20% unlocked) | → ×6.0 → ×4.7 | +46% | +$3,928 (of which locked $3,734) | +$3,667 | +$3,928 |
| MON (Coinbase; Malaysia likely ineligible) | $0.025 → ×1.18 → ×1.23 | +30% | +$180 | +$231 | +$180 |
| MEGA | $0.0999 → ×3.47 → ×1.67 (6-month wait) | +72% | +$2,474 | +$672 | **+$1,451** ($2,583) |

**Per $1,000 allocated, locked tokens at zero (conservative):**
- **#752 cost-lock:** median **+$1,078**, worst +$180, no losing event. Median collateral **$1,976**.
- #750 full hedge: median +$1,611, but median collateral is $3,842 and XPL alone needed $36,000.
- #751 no hedge: median +$554, worst −$67.

**Honest reading:**
- **The structural gap is real and large.** In all 6 sale events with a Hyperliquid hyperp, the hyperp traded **above** the sale
  price when the allocation became known (×1.18 to ×20).
- **Hedging matters when the token slides before launch.** MEGA: hedged +$1,451 vs +$672 unhedged; PUMP +$706 vs +$435.
- **It costs upside when the token runs** (XPL).
- **The cost-lock version** (short only enough tokens to lock 1.5× cost) keeps most of the upside with modest collateral.
- **Dollars are concentrated.** XPL alone is +$22.9K per $1,000. Without XPL, the 2025 total at $1,000 per sale is about $2.3K.
- **The binding constraints are not in the price data:**
  1. **Allocation size:** oversubscribed sales scale buyers down (MegaETH 27.8×, $2,650 baseline guaranteed to ≥ 5,000
     participants).
  2. **Malaysia eligibility** per sale (Sonar lets each project set jurisdictions; Coinbase likely excludes Malaysia; pump.fun
     excluded only US/UK).
  3. **Event count:** about 5 qualifying sales in 2025.
- **Illustration only:** $1,000 per sale in the four non-Coinbase 2025 sales ≈ $25K (#752, locked at zero), but about $2.3K without
  XPL. $2,500 per sale ≈ $63K / $5.9K. The range is wide because the result depends on catching one or two XPL-type sales a year.
- **Evidence grade:**
  - sale prices, unlock terms and allocation rules: third-party news (The Block, Plasma's site, MegaETH reporting);
  - hyperp prices: HL candles (verified data);
  - eligibility for Malaysia: **unverified**.

## Stage 2 (forward), as registered
- **When it starts:** radar N11 already logs new Hyperliquid pre-launch listings. When one appears, the session researches whether a
  public sale exists, with its price, non-US unlock, jurisdictions and allocation rule.
- **Paper record per sale:** the hedge-date hyperp price and the #750/#751/#752 outcomes at launch.
- **What only Jx can do:**
  - complete KYC on Sonar/Echo, Legion and Buidlpad (one person, one account each);
  - read each sale's jurisdiction list;
  - approve any spending.

## Addendum 1 (2026-11-28): compliance gate — hedging is allowed only where the sale's terms allow it
**Facts (third-party, consistent across Decrypt, DL News, CoinMarketCap and Yahoo Finance):**
- MegaETH **revoked a ~$1M allocation** (influencer "IcoBeast", 2025-11-08) after he posted that he needed to hedge it.
- MegaETH's CSO said participants who chose the one-year lock-up "must refrain from any transfer, resale, or hedging transaction",
  and that anyone openly planning to OTC or hedge would get "a refund and zero allocation".

**Rule (standing rule: no help evading platform rules):**
1. **Before any sale, read its terms.** If they prohibit hedging, short sales or transfers before delivery (for the tranche chosen),
   **only #751 is allowed** (no hedge, sell the unlocked tokens at launch). Choose the **no-lock-up** tranche where one exists.
2. **The hedge variants (#750/#752) apply only to sales whose terms are silent on, or permit, hedging the purchased tokens.** If
   unclear, treat it as prohibited.
3. **No undisclosed workarounds:** no OTC forward sales of allocations, no proxies, no second accounts.

**Effect on Stage 1 (conservative, locked tokens at zero, per $1,000):**
- #751 alone: median **+$554**, worst −$67 (WLFI $0.05, unlocked-only basis). Positive in 5 of 6 events.
  - PUMP +$435, XPL +$24,632, MON +$231, MEGA +$672.
- **Selection signal that needs no hedge:** in every event the HL hyperp was **already above the sale price before or while the sale
  was open** (PUMP, MON and MEGA hyperps predate the sale close; XPL's appeared after the sale). Public information therefore says
  whether a sale is underpriced *before committing*.
- **Stage 2 forward rule:** participate only if the hyperp (or another public pre-market) trades ≥ 1.5 × the sale price at
  commitment; sell unlocked tokens on launch day. Hedge only if the terms allow it.
- **Verdict unchanged:** worth pursuing to Stage 2, now with the compliance gate. Malaysia: **Plasma's FAQ listed prohibited
  jurisdictions as UK, China, Cuba, Iran, Russia, Syria, North Korea and Ukraine — Malaysia was eligible** for XPL (third-party;
  each sale sets its own list).

## Note for Stage 2 (2026-11-28): pre-deposit vaults that confer sale rights
- Plasma's sale went to depositors in a stablecoin vault: the cap was raised to $1B for a $50M sale (third-party).
- That makes the deposit a nearly risk-free stablecoin position that earns an allocation. Roughly: allocation ≈ 5% of the deposit,
  which was worth about 25× at launch (and about 11× when the hyperp listed). The effective return on deposited stablecoins was
  very large for about 2–3 months.
- **The Stage 2 log also records any pre-deposit campaign that confers sale rights:**
  - deposit cap and actual deposits;
  - allocation per $ deposited;
  - lock period;
  - jurisdictions;
  - the same pre-market filter (≥ 1.5× the sale price) at commitment.
- **No backtest:** too few precedents (Plasma; MegaETH's pre-deposit was refunded) and no free per-deposit data.

## Addendum 2 (2026-11-29): what the 2025 sales' terms said about hedging, and a crowding warning
(Third-party and official FAQ pages; the full sale-terms documents were not retrievable here.)

| Sale | Hedging / short restriction found? | Other relevant term | Variant that would have been allowed |
|---|---|---|---|
| Plasma (XPL, Sonar) | **none found** in the FAQ or public terms (KYC, jurisdictions, non-US unlocked at launch) | prohibited: UK, CN, CU, IR, RU, SY, KP, UA; Malaysia eligible | #750/#752 (hedge), subject to the full terms |
| Monad (MON, Coinbase) | none found | **anti-flipping:** selling soon after buying can reduce future allocations | #751 carries a future-allocation cost; Malaysia likely ineligible anyway |
| MegaETH (MEGA, Sonar) | **yes:** lock-up tranche barred from hedging; public "hedge" talk led to revocation | lock-up option gave a 10% discount | no-lock tranche: unclear, so treated as prohibited → #751 only |
| pump.fun (PUMP) | none found | US/UK excluded; first-come | #750/#752, subject to the full terms |
| WLFI | not checked (80% locked) | 20% unlocked 2025-09-01 | — |

**Effect:**
- The **hedgeable** set is about PUMP + XPL (+ WLFI's unlocked share): cost-lock #752 gives +$706, +$22,862 and +$3,928 per $1,000.
- MEGA and MON fall back to #751 (+$672, +$231).
- The Stage 1 conclusion is unchanged: worth pursuing, with the per-sale terms check of addendum 1.

**Crowding warning:**
- The hedged-sale trade is now publicly promoted ("the 4× market-neutral trade everyone's missing", Cryptonary, on MegaETH).
- If many buyers hedge, the pre-market premium over the sale price should shrink, and issuers may add no-hedge clauses (as MegaETH
  did).
- The Stage 2 log therefore records the **premium at commitment** for each new sale. If the median premium falls below 1.5× over
  the first 5 logged sales, the edge is declared crowded.

## Regulatory flag (verified 2026-11-29): Securities Commission Malaysia Investor Alert List
- SC's **Investor Alert List (as at 3/11/2026)** added **Hyperliquid**:
  https://www.sc.com.my/resources/media/investor-alert-updates/investor-alert-list-as-at-3112026
  - The SC says the list "only serves as a guide to investors".
  - No enforcement order was found.
- Hong Kong's SFC added "Hyperliquid / Hyperliquid Hong Kong" to its suspicious VATP alert list on 2026-11-18 (third-party report).
- **What it means for Jx:**
  - using Hyperliquid has **no Malaysian investor protection** and may be restricted later (precedent: Bybit was ordered out in
    December 2024);
  - it is not, by itself, a statement that using it is illegal for an individual. This is not legal advice; confirm with a Malaysian
    lawyer or tax adviser before live capital.
- **Effect on plans:**
  - the #529 forward **paper** test (no money, public data only) runs as registered;
  - **before any live capital on Hyperliquid:** re-check the SC list and any SC statement, re-read Hyperliquid's terms for Malaysia,
    size live capital as fully at risk of platform or access loss, and keep a pre-registered exit (withdraw on any SC order);
  - the same applies to NF43 hedges on Hyperliquid pre-launch perps;
  - **Fallback venues** for the wick family: Paradex (#636), Aster, dYdX and others (NF35). Check each against the SC list before use.
    Luno MY (SC-registered) has only about $1.3K/yr of capacity.

## Audit 2026-12-01: selection on the future (the same class of bug as #529)
- **The question:** was a hedge possible when the money had to be committed?
  - The hyperp's first HL day comes from `docs/jx_runs/uncharted_hyperp_20261125.txt`.
  - Sale ends come from public reporting (third-party).
- **Yes, hedge known in advance:**
  - PUMP: hyperp 2025-07-10, sale 07-12.
  - MON: hyperp 10-08, sale end 11-22; Malaysia likely ineligible.
  - MEGA: hyperp 10-22, sale end 10-30.
- **No, hyperp listed after the sale:**
  - XPL: hyperp 2025-08-22, Plasma's public sale in July 2025.
  - WLFI: hyperp 2025-08-23, public sale Oct 2024–Mar 2025.
  - Hyperliquid lists pre-launch markets for in-demand tokens, so "a hyperp exists" selects winners. Buying every sale unhedged
    lost about 46% (third-party).
- **Executable historical set (3 events), cost-lock #752:** PUMP +$706, MON +$180, MEGA +$1,451 per $1,000.
  - Median **+71%** (was +108%); every event still positive.
  - Excluding MON (likely ineligible) leaves 2 events.
- **The forward log is already correct:** `docs/NF44_SALE_LOG.md` records "pre-market at commitment". Only qualifying rows count.
- **Size, honestly:** 2–3 eligible sales a year. Allocations are cut in oversubscribed sales (MEGA 27.8×). So this is likely
  **low thousands of dollars a year**, lumpy. It is an add-on, not income.
