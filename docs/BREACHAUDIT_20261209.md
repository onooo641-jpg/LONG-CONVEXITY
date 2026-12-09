# BREACHAUDIT (2026-12-09): breach basis of every priced firm vs its own wording

**Why.** Jx asked whether a Lucid-like firm could still be hiding. On 2026-12-09 three modelling errors changed results:
- five EOD firms were priced as breaching on open P&L;
- FFN's Promotion Review closure was missing;
- Bulenox Option 2 was priced as breaching live.

This audit checks the rest. It is a desk check only, with no new pricing.

## 1. Firms priced with a live (open-P&L) breach: does their own wording say so?
| Firm (script) | Official wording | Model | Status |
|---|---|---|---|
| Topstep | "real-time on open P&L" (help 8284204) | live | consistent |
| DayTraders EOD (dt_*) | open losses count (LUCIDLIKE C) | live | consistent |
| Earn2Trade Access (e2t_access_882) | "open losses count" (18682478) | live | consistent |
| NextPropTrader (nextprop) | "trailing on real-time equity incl. open profit ... touching it is a breach" | live | consistent |
| Boxcar Prime (ps9_boxcar) | "EOD-trailing MLL enforced in real time on open P&L" | live | consistent |
| TradeDay (ps9_tradeday) | "enforced in real time on open P&L" (103000008855) | live | consistent |
| Livox (ps9_livox) | max loss "dinámico", may include open gains | live | consistent (equity-based), conservative |
| BluSky, Elevate X, FTMO, Finotive, Traders Launch | EOD wording | re-priced close-only (EODREPRICE) | fixed: all FAIL |
| Bulenox Opt 2 | "based only on your closing account balance" | re-priced close-only (LUCIDLIKE2 C) | fixed: FAIL |
| Top One, Imperial | EOD floor, breach on intraday equity | not priced (Stage 0 KILL) | consistent |

**No further mismatches** among the priced firms.

## 2. Firms priced close-only (Lucid-like)
| Firm | Status |
|---|---|
| Lucid | PASS |
| IQ Capital | FAIL on price |
| TTP | Geoblocked |
| Goat | PASS (risk), but Malaysia restricted |
| FFN Standard MAX and STEADY | FAIL once the Promotion Review closure is included |

## 3. Firms killed before pricing (breach basis not needed)
The kill reason does not depend on how the loss limit is checked:
- **Malaysia restricted:** Tradeify, MFFU, FundedNext, Alpha, YLOS, Goat.
- **Bots banned:** Apex, E8, Aqua, Hydra, Top One, Take Profit Trader, Elite Trader Funding, Blue Guardian, FXIFY,
  Purdia, Phidias, TX3, AquaFutures, TradeFundrr, 4PropTrader.
- **Other:**
  - Uprofit: TradingView only.
  - Breakout, Trade The Pool: not CME futures.
  - FundingTicks: closed.
  - Imperial: a 180-day ban after a fail.
  - PROPSEARCH8 Stage 0 kills: Futureify, Phoenix, Hyperticks, Taurus and Halcyon (Malaysia, bot ban, platform or
    mirroring ban).

## 4. Residual uncertainty (stated plainly)
- **Rules not readable from public pages:**
  - PropShop (3 render passes);
  - some PROPSEARCH6/7 firms whose sites block automated browsers or omit the bot rule (Leeloo, Savius, Swiss Firmup,
    The5ers Futures, Hola Prime, OneUp, TradersYard).
  - For these, the breach basis is unknown.
- **Stale rulings:** bot bans and Malaysia lists from before 2026-11-25 are 2+ weeks old. Firms change rules; Top One
  was re-checked today and is unchanged.
- **Unknown firms:** firms not in any directory checked so far. Coverage cannot be proven complete.
