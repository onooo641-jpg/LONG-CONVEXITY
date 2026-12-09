# TTPREOPEN (2026-12-09): The Trading Pit Futures Prime 50K, re-opened at Jx's decision

## Why
- TTP is one of the few firms judged on closing balance. Its own page says the drawdown "trails end-of-day balance
  on closed P&L" (#837).
- TTP was dropped because:
  - Malaysian ISPs block its site, after the SC Malaysia Investor Alert listing on 2025-12-06;
  - the project rule bans geoblock circumvention.
- **Jx, 2026-12-09:** "Why not ttp im taking the risk". He says the site is reachable by changing DNS, and he accepts
  the regulatory and payout risk.
- The firm's own rules still apply in full:
  - no VPN;
  - "One Account Per IP / Network";
  - TTP's own country list.

## Stage 0 (official pages, rendered by GitHub Actions on US servers; `firm:ttp2`)
1. **Does TTP's own restricted-country list include Malaysia?** If yes, KILL: that would be the firm's own rule.
2. **Automation:** is it still allowed?
3. **Breach basis:** is it still the closing balance?
4. **IP rule:**
   - Does "one account per IP / network" still apply?
   - If yes, the plan is **1 account** from Jx's IP.
   - No separate IPs, VPS or other workaround: that would evade the firm's rule.
5. **Current price, payout rules and caps.**

## Stage 1 (after Stage 0 and the register update, before any run)
- Method: FIRMFIT cells (Z / W / Session × $900 / $1,300), worse of on-time and 1-min-late, choice on 2021–23.
- Accounts: **1 account** as the verdict; 5 accounts as information only.
- Pass bar, scaled to the one account Jx is allowed: 2021–23 ≥ $0, 2024–26 ≥ $3,000/yr, cash ≤ $15K. Coin flip on
  1 account.
- Script `scripts/ttp_reopen_20261209.py`, output `docs/jx_runs/ttp_reopen_20261209.txt`, run twice.
