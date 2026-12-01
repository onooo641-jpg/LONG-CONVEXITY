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
| G7 | **Executable replay possible** | every decision input has a known time; no outcome-based merges or selections | the decision-time table |

**Ranking among ideas that pass:** expected $/yr × probability that it survives the full test. Only the top 1–3 are built at
a time, and each is built fully (probe → pre-registration → scorer with tests → run → re-run → record) before the next starts.
