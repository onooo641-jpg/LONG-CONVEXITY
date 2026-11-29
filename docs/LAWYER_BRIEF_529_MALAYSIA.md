# Brief for a Malaysian lawyer (crypto / securities): personal trading on an SC-alert-listed decentralised exchange (prepared 2026-11-29)

**Purpose:** a 30–60 minute consultation. The questions are below, with the facts the lawyer needs. Nothing here is legal advice.

## Facts
- **Who:** a Malaysian resident individual trading his own money (no clients, no pooled funds, no advice to others).
- **Activity:** an automated strategy places small resting limit buy orders (about $1,500 each, $15–60K in total) on crypto perpetual
  futures, and sells them the same or the next day. Expected activity: several thousand fills a year.
- **Venue:** **Hyperliquid**, a decentralised exchange (self-custody; funds stay in the user's own wallet).
  - The SC added "Hyperliquid" to its **Investor Alert List** on 3 Nov 2026.
  - Hong Kong's SFC added it to its suspicious-platform alert list on 18 Nov 2026.
  - Hyperliquid's own terms reportedly restrict US persons, Ontario and sanctioned regions; Malaysia is not named (to be confirmed
    from the official terms).
- **Money path:** MYR → **Luno Malaysia** (SC-registered DAX) → buy USDC → withdraw to own wallet → deposit to Hyperliquid. The
  reverse to cash out.
- **Alternatives considered:**
  - Paradex, Aster, dYdX: decentralised exchanges, **not** on the SC list as of 2026-11-29;
  - trading only on SC-registered exchanges (much smaller opportunity).

## Questions
1. Is it an offence for an **individual** in Malaysia to trade on a platform on the SC Investor Alert List, or on any unregistered
   digital-asset platform or DEX? Which provisions (CMSA 2007, Guidelines on Recognized Markets) apply to the user rather than the
   operator?
2. Does withdrawing from an SC-registered exchange (Luno) to a self-custody wallet, for use on such a platform, breach Luno's terms or
   any SC or BNM rule? Is there a risk of account closure?
3. Are perpetual futures on a foreign DEX "derivatives" under Malaysian law? Would a Malaysian individual trading them need any
   licence or approval?
4. Exchange control (BNM Foreign Exchange Policy): any limits or reporting for a resident moving MYR into USD-stablecoins held
   offshore or on-chain, at this size?
5. **Tax:** is this trading income under ITA 1967 s.4(a) (business) or s.4(f)? Which records are needed (on-chain trade history),
   and how are USD amounts converted to MYR? Does the foreign-sourced-income exemption apply, given the trading is done from
   Malaysia?
6. If the SC later issues a directive (as with Bybit in December 2024), what must a user do, and by when?
7. Is using a non-listed DEX (Paradex, dYdX) materially safer legally, or are all unregistered platforms treated the same?

## Documents to bring
- SC Investor Alert List entry for Hyperliquid (sc.com.my, list as at 3/11/2026).
- Hyperliquid terms of use (official page).
- The repo's regulatory check `docs/REGULATORY_CHECK_SC_20261129.md` (venue table).
