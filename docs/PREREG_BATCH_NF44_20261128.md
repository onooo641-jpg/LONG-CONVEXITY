# Batch NF44 (#755–#757): does buying public token sales and selling at launch pay across ALL 2025–26 sales (not just the famous six)? — pre-registered 2026-11-28, before the per-sale data is fetched

**Why:**
- NF43 found the hedged-sale gap in all 6 sales that had a Hyperliquid hyperp. Those are the most-hyped sales, so selection could
  drive the result.
- The repeatable question is what a buyer earns across **every** sale on a platform a Malaysian can use, with the unhedged,
  terms-compliant exit: sell the unlocked tokens at launch.

**Data (job `ubatchnf44`; raw pages saved, parsed by addendum if the structure needs it):**
- CryptoRank's past-sales pages and its Sonar, Legion, Buidlpad, MetaDAO and Kaito platform pages (embedded `__NEXT_DATA__` JSON):
  project, platform, sale date, sale price, TGE date, ROI fields;
- the token's listing-day price from DefiLlama `coins.llama.fi` or GeckoTerminal where needed.
- Sales without a published per-token price or listing price are dropped and counted.
- **If the pages are unusable,** the dataset is assembled from public reporting (third-party), labelled as such.

| # | Rule (per $1,000 bought; unlocked share only, locked share valued at zero) |
|---|---|
| 755 | **All sales**, every platform (2025-01..2026-10 TGEs): sell at the launch-day close |
| 756 | **Sonar/Echo only** (open to Malaysia in its main case, Plasma) |
| 757 | **Pre-market filter:** only sales where a public pre-market (HL hyperp, or a listed pre-market price) was ≥ 1.5 × the sale price before commitment |

**Pass ("repeatable"):** all of
- ≥ 15 sales in the group;
- median return at launch ≥ +20%;
- mean ≥ +30%;
- ≥ 60% of sales above the sale price at launch;
- positive without the best 2 sales.

Also reported: by quarter (crowding check: does the launch premium shrink in 2026?).

**Script/output:** `scripts/batch_nf44_20261128.py` → `docs/jx_runs/batch_nf44_20261128.txt`, re-run identical.
