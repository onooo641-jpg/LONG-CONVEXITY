# SC Malaysia Investor Alert List check — venues and firms used by this repo (2026-11-29)

**Source:**
- the OpenSanctions export of the "Malaysia Securities Commission Investor Alert List" (dataset `my_investor_alert_list`,
  `targets.simple.csv`, last change 2026-11-28);
- the SC's own alert-update pages, fetched via GitHub Actions job `uscalert`.
- Raw: `data/public/scalert_hits.json`; SC page `data/public/scalert_sc_2026_11_03.html`.

**Caveats:**
- The SC says the list is not exhaustive and "only serves as a guide to investors".
- Not being listed does **not** mean registered or approved.
- Being listed means the entity is not licensed by the SC, and Malaysian investors using it have **no investor protection**. It is
  not, by itself, a ruling that an individual's use is illegal.
- Not legal advice. Confirm with a Malaysian lawyer before live capital.

| Venue / firm | Used by | Listed? | Entry (first seen in the export) |
|---|---|---|---|
| **Hyperliquid** | #529 / #389 wick bids, #683, NF43 hedges, HLP | **YES** | "Hyperliquid", 2026-11-04 (SC list as at 2026-11-03) |
| **The Trading Pit** | prop: TTP Prime (AUD3 product list) | **YES** | "The Trading Pit", 2025-12-06 |
| Binance (several entries), KuCoin, Bitget, MEXC, HTX | already excluded (not allowed in Malaysia) | yes | 2024–2026 |
| Bybit | already excluded (SC order, December 2024) | mentioned on the SC updates page | — |
| Paradex, dYdX, Extended, Lighter, Backpack, Pacifica, GRVT, Orderly, Bluefin, Hibachi, Ethereal, Nado, Drift, Jupiter, GMX, Uniswap, KyberSwap, 1inch, CoW Swap | wick add-ons, NF40, UniswapX kit | not found | — |
| Aster | NF35/N13 | not found (the 12 "aster" hits are "Master …" entities) | — |
| ApeX Omni | NF14 | not found ("Apex Equity / Investment / Securities" are unrelated entities) | — |
| Echo / Sonar, Legion, Buidlpad, pump.fun, Coinbase | NF43 token sales | not found ("Echo FX Trade" is unrelated; "Global Kraken" is a clone) | — |
| Luno | D5 / N19 (Luno MY is SC-registered) | **clone-like entries only:** "Luno Gold Trader / Luno Trader", "Luno Malaysia01 (Telegram Group)", "Luno / Valr Trading" | confirm that these are impersonations, not Luno Malaysia |
| Topstep, Lucid, DayTraders, TradeDay, CrossTrade, NinjaTrader, Tradovate, Rithmic | prop recycling | not found | — |
| Akash, Nexus Mutual | NF41, research | not found | — |

**Consequences:**
1. **#529 family on Hyperliquid.** The paper test continues (no money). Live capital needs the safeguards in
   `docs/HANDOFF_529_GO_LIVE.md` (legal check, capital at full risk, pre-set exit).
   - Non-listed venues with tested wick edges: Paradex (#636, about $5.3K/yr), and Aster/dYdX/others (NF35, correlated).
   - Moving #529 to a non-listed venue would need its own forward test there; N18 already logs Aster/Extended/Backpack/Pacifica.
2. **The Trading Pit is listed.** Drop TTP Prime from Jx's prop options, or treat it as unprotected. The remaining prop firms
   (Topstep, Lucid, DayTraders, TradeDay) are not listed.
3. **Re-check before acting.** The list grows; Hyperliquid was added this month. The radar could re-fetch it weekly.

## Venue terms check (2026-11-29; job `uterms` → `data/public/terms_check.json`)

| Venue | Official source read | Restricted | Malaysia |
|---|---|---|---|
| **Paradex** | Terms of Service (paradex.trade), full text | "US persons" and persons in jurisdictions under comprehensive US/EU/UK/Singapore sanctions (list at paradex.trade/restricted-persons); **VPN use to circumvent is prohibited** | **not restricted** in the terms (the restricted-persons page itself was not fetched) |
| **dYdX** (DOS frontends) | Geo Restrictions help page, 2026-04-23 | United States, Canada, United Kingdom, sanctioned countries (e.g. Iran, North Korea), "including but not limited to" | **not named** |
| **Hyperliquid** | app terms page is script-rendered (empty text); gitbook and foundation pages 404 | third-party guides: US persons, Ontario, sanctioned regions | not named by the third-party guides; **official text still unread** (read in a browser before going live) |
| **Luno Malaysia** | USDC help page fetched (text unclear) | — | SC-registered; third-party sources list USDT and USDC as Luno assets. **The withdrawal network (Ethereum vs Arbitrum) is unconfirmed**: check the in-app withdrawal screen. Hyperliquid deposits are USDC on Arbitrum; an Ethereum-only withdrawal needs one bridge step |

**Lawyer brief:** `docs/LAWYER_BRIEF_529_MALAYSIA.md`.

## Jx's answers (2026-11-29)
- **Hyperliquid terms:** Jx read the official terms in a browser. **Malaysia is not restricted.**
- **Luno USDC withdrawal network: ERC-20 (Ethereum mainnet).**
  - Route to **Hyperliquid:** Luno → own wallet (Ethereum) → bridge USDC to **Arbitrum** (official Arbitrum bridge or Circle CCTP) →
    Hyperliquid deposit (Arbitrum USDC). The reverse to cash out. Ethereum gas each way.
  - Route to **dYdX:** its frontend accepts USDC from Ethereum and routes it through Noble/CCTP.
  - Route to **Paradex:** deposits from Ethereum via its Starknet bridge.
- **Prop account ownership:** both Jx and the friend will hold accounts.
  - Rule to check first: copying across **your own** accounts is allowed, but Topstep prohibits "trading in concert with other
    traders" to tamper with its programme, and third-party guides list **third-party signal copying as prohibited** at Topstep.
  - Lucid permits bots and trade copiers but is silent on running someone else's strategy.
  - **Action:** ask both firms' support **in writing**: "May I run, on my own account, from my own computer and login, an automated
    strategy written by another person (not copying their live trades)?" Keep the replies.
