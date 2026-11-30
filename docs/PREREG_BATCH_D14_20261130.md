# PREREG Batch D14 #798 (2026-11-30): NF51's favourite–longshot rule on Kalshi (out-of-venue durability)

**Why:** a Polymarket result could be a quirk of one venue. Kalshi is a separate, regulated market with a different user base. The
favourite–longshot pattern there is documented by Bürgi, Deng & Whelan (CEPR DP 20631).

**Stage 0 (job `ud14kalshi`):**
- List settled Kalshi markets (cursor pagination) with volume ≥ 10,000 contracts.
- Fetch daily candlesticks: the live route for markets after `/historical/cutoff`, the historical route before it.
- Not testable if fewer than 300 markets have usable candles.

**Rule:** exactly NF51 #784 / #785 / #786:
- the side ≥ $0.90 at the last price − 7 days or − 1 day; the side ≥ $0.97 at − 7 days;
- hold to settlement.

**Costs:** Kalshi's taker fee 0.07 × p × (1 − p), plus a half-spread of 1 cent (harsh: 2 cents).

**Verdict per idea: DURABLE** if all hold:
- n ≥ 100;
- harsh mean ≥ +0.5%;
- t ≥ 2.5;
- positive in each Kalshi category with ≥ 30 trades.

Judged regardless of NF51's outcome; both are reported together.
