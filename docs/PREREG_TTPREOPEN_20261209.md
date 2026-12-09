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

## Stage 0, part 1 (render `prop7_render_ttp2.json.gz`, 2026-12-09)
- **Breach basis: close-only, kept.** Article 836071: the drawdown "trails your end-of-day balance — based on closed
  P&L, not intraday peaks" and "If your balance falls to the drawdown level, the account is breached".
- **IP rule, still in force.** Article 835070 (updated 2026-10-02): "One Account Per IP / Network — accessing multiple
  accounts from the same IP address or network is not allowed".
  - The same article says "VPN usage is permitted, provided it isn't used to enable shared access or to mask
    coordinated activity".
  - Article 836071 allows copying "across up to 5 of your own Challenges or 5 of your own Earning accounts". That
    clashes with the IP rule. The verdict uses the literal IP rule: **1 account**.
- **Price, payouts, contracts.**
  - 50K is $99, reset $79. The earlier "$129 activation" is now shown as $0.
  - Payout: 5 days ≥ $150, every 7 days, cap $2,000, net rule.
  - Contracts: 2 standard / 20 micros at the start, scaling by profit.
  - Copying: "up to 5 of your own" accounts.
- **Country list:** sits in the FAQ and has not been read yet. Render part 2 is `firm:ttp3`.

## Stage 1 details (fixed before any run; `scripts/ttp_reopen_20261209.py`)

**Model.**
- Base: `TTP_PRIME50`, close-only.
- Fees and price: $99, reset $79, activation $0.
- Rewards: cap $2,000, every 7 days, net rule, 5 days ≥ $150, 50% of the buffer.
- Contracts: 20 / 30 / 40 micros below $2,500 / $5,000 / above.
- Inactivity: 21 days.
- Costs: CrossTrade $588/yr; Level 1 data is free.

**Daily Pause ($1,000).** It closes all positions on the day's loss, open P&L included, and applies in the Challenge
only.
- Verdict: a trade whose open loss reaches $1,000 is closed at −$1,000. This is applied in BOTH phases, which is
  conservative.
- Information: no Daily Pause at all.

**Session with 1 account.** The account runs the single stream with the best 2021–23 result. That choice uses only
data knowable at the start of the holdout.

**Tables.**
- Verdict: 1 account.
- Information: 5 accounts, and 1 account with the Daily Pause off.
- Coin flip: on the verdict choice.

**Run condition.** The script runs only if Stage 0 part 2 finds Malaysia is NOT on TTP's own restricted-country list.

## Stage 0, part 2 (country list)
- **Source.** The FAQ article 835065 ("Eligibility & Requirements") is linked from the getting-started collection in
  the `ttp3` render. Its text comes from the stored capture `data/public/propverify/deep_support.thetradingpit.com.json`.
- **All-services list:** Burundi, Cuba, Iran, North Korea, South Sudan, Sudan.
- **Futures not supported:** Afghanistan … Iraq, Russia (28 entries).
- **Malaysia is on neither list. Stage 0 PASSES.**
- **Caveat.** "Your Client Area will display only the products available in your country of residence", so Jx
  confirms that Futures Prime is purchasable at checkout.
- **Other Stage 0 results.**
  - Automation is allowed; Futures Prime lists NinjaTrader as a supported platform.
  - The breach is close-only.
  - IP rule: 1 account.

## Stage 1 result (2026-12-09; `docs/jx_runs/ttp_reopen_20261209.txt`)

**Verdict, 1 account (Daily Pause on open loss, both phases): FAIL.**

| Item | Value |
|---|---|
| Choice | Session $1,300 |
| 2021–23 | $3,218/yr |
| 2024–26 | **$2,786/yr** (bar: $3,000) |
| Max cash | $3,423 |

- Short of the bar by about $200/yr. Next best cells: Z $1,300 at $3,291/yr and Session $900 at $2,989/yr in 2024–26.
  Neither is the pre-registered choice.
- Coin flip: real $4,764/yr against a flip median of $4,612 (92% > 0).
  - This uses the on-time book only, so it differs from the table's worse-of figure.
  - What TTP pays here is structural: random-sign trades earn about the same as the strategy does.

**Information only.**
- **5 accounts:** Z $1,300, $18,808/yr on $20,296 cash. This is above the $15K cash bar, and TTP's IP rule rules it out.
- **Daily Pause off in Earning:** the choice is W $1,300, $499/yr.
  - Session $1,300 would make $8,066/yr there, but it was not the 2021–23 choice.
  - The verdict's Daily Pause in both phases is conservative. TTP's page says it applies in the Challenge only, so the
    real figure for the chosen Session $1,300 sits between $2,786 and $8,066/yr.
  - Both bounds are model figures, not a pass.

**Conclusion.** TTP on 1 account does not clear the bar under the pre-registered model, and there is no re-test
with the bar or choice changed. TTP is worth at most a small top-up of about $3K–8K/yr, and it carries the SC alert
and ISP-block risk. Lucid remains the only Lucid-like firm that passes.

## Addendum A (2026-12-09): 5 accounts re-read from TTP's own pages
- **Prompt.** Jx sent a third-party AI summary: one Client Account per person; up to 5 active Futures Earning
  accounts; duplicate profiles prohibited.
- **Check against TTP's own article 836071 (official capture, 2026-12-09):**
  - "There is no limit on how many Futures accounts you can purchase."
  - "In the Earning Phase you can hold a maximum of 5 active Earning accounts."
  - "You may copy trades ... across up to 5 of your own Challenges or 5 of your own Earning accounts."
  - "An IP that changes several times within the same day can raise suspicion of account sharing."
- **835070** states its purpose as "prevent shared or coordinated activity". In that context, "One Account Per IP /
  Network" reads as one client per IP, not one trading account.
- **New reading:** 5 own accounts from Jx's IP are allowed. The register keeps `device_ip_vps` as **risk**, because
  the literal sentence still exists.
- **No new run.** The 5-account table was pre-registered and already run as information. It is now read as the
  verdict, with the same choice rule and the same bar:
  - choice: Z $1,300;
  - 2021–23: $11,727/yr;
  - 2024–26: **$18,808/yr**;
  - max cash: **$20,296**, against the $15K bar;
  - result: **FAIL on cash only**.
- The bar is not changed and no other cell is chosen after seeing the data. W $1,300 (2024–26 $3,994, cash $7,553)
  is reported as information only.
- **When the cash is needed** (`docs/jx_runs/ttp_cash_20261209.txt`):
  - **2021–23:** the $20.3K worst case is a hole from the start. Losses ran from Jan 2021 to Apr 2023 before the
    account came back to +$35.7K by the end of 2023.
  - **2024–26:** the lowest point was −$9.5K, in Dec 2024. The worst dip was $10.9K, from Jul 2025 to May 2026.
  - **2016–20:** −$16.3K by Apr 2019.
