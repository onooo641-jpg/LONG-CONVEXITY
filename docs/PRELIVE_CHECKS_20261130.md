# Pre-live checks without money (2026-11-30)

## Prop (Topstep)
1. **Bot rule audit:** done, passes.
   - The bridge's guard and execution tests pass: `tests/test_bridge.py`, `test_live.py` and `test_reconcile.py`, 106 tests.
   - The Express Funded scaling ladder is coded as < $1,500 → 20 micros, < $2,000 → 30, then 50 (`bridge/guards.py`), matching the
     model.
   - The bot's last entry is 15:30 ET and it goes flat at 16:00 ET (15:00 CT), before Topstep's 15:10 CT auto-flatten.
   - Bracket orders (stop and target) go with each entry on TopstepX.
   - Live Funded accounts cannot be traded by the bot (no API); see the call-up analysis.
2. **Payouts to Malaysia** (Topstep payout policy page, fetched 2026-11-29, `data/public/topstep_live_pages.json`):
   - **International payouts are by wire only:** $30 per payout, 5–10 business days. "Wise is currently unavailable as a payout
     option" (Nov 2026). The trader keeps 90%, which the model already uses.
   - **Effect** (`scripts/payout_costs_20261130.py`, ledger PAYC): over 2016–26, 41 payouts cost $1,230 in wire fees. An assumed 1.5%
     for FX and bank receiving costs $892. **The net becomes $37,827, 95% of the model's $39,949.** Small, but real; ask your bank
     for its incoming-wire fee and FX spread.
3. **Malaysian tax** (not tax advice):
   - Resident individuals' **foreign-sourced income received in Malaysia** is exempt to **31 Dec 2036** (PU(A) 451/2024 extended
     the 2022–2026 exemption), subject to conditions ([PwC](https://www.pwc.com/my/en/publications/mtb/income-exempt-from-tax.html);
     [ACCA](https://www.accaglobal.com/my/en/student/exam-support-resources/fundamentals-exams-study-resources/f6/technical-articles/fin-act-24-mys-pt1.html)).
   - **Open question:** whether prop payouts count as *foreign-sourced*. The work is done from Malaysia, so the income may be treated
     as Malaysian-sourced business income. Check with LHDN or a tax agent once payouts start. This only affects net income; it is
     not a reason to delay.
4. **Still needs you:** a practice-account run (Topstep requires one for bots), to compare live fills with the paper log.

## #529 wick bids
1. **Execution code:** the live executor is deliberately not written until the forward test passes (2027-01-26).
   - It can be built and exercised on **dYdX or Paradex testnet** (free test funds, no real money).
   - **Needs:** a throwaway testnet wallet created by Jx, with its key kept on Jx's machine only.
2. **Funding path:** $50 in, then out (Luno ERC-20 USDC → dYdX/HL → back). You do this.
3. **Venue risk** (hack or freeze): cannot be validated. Mitigate by starting with a $5K pot and splitting it across venues.

## Lucid payouts to Malaysia (official help article "Payout Methods", fetched 2026-11-30, `data/public/lucid_payout_pages.json`)
- **Methods:**
  - **WorkMarket by ADP:** U.S. **and international**; bank transfer **or PayPal**; "as early as the next business day".
  - **Crypto** for international traders: **BTC, ETH, LTC, USDT, USDC**.
  - Plaid (U.S. only) and Echlon (UK / DE / ES only) do not apply.
  - Payouts average "about 15 minutes once approved". The page states **no Lucid-side fee**.
- **Route for Jx, corrected 2026-11-30:**
  - Luno's public tickers (`data/public/batchd5_luno_tickers.json`) have **no USDCMYR or USDTMYR order book**. USDC pairs exist only
    for KES, NGN and ZAR; MYR pairs include XBTMYR and ETHMYR.
  - So take Lucid's crypto payout in **ETH or BTC**, deposit it to Luno and sell it straight away on ETH/MYR or BTC/MYR.
  - Alternatively, use WorkMarket bank transfer or PayPal.
  - USDC held in Luno would convert only through Luno's instant buy/sell, whose spread is not public. Check it in the app before
    relying on it.
- **Compared with Topstep** (wire only, $30, 5–10 days), Lucid is cheaper and faster for a Malaysian trader.
- Malaysia eligibility was already verified from Lucid's official restricted list (2026-10-08), and Lucid's help centre states that
  bots are allowed.

## dYdX short-term orders (the 300-order route for #529; research only)
- **How they work** (dYdX help 166985 and the docs' "short term vs stateful"):
  - good-til-block of at most **current + 20 blocks (~30 s)**, so the bot must re-place them continuously;
  - held in validator memory, so they **do not survive a network restart**;
  - rate limit 4,000 short-term orders + cancels per 5 blocks per account (live chain config, R12 addendum).
- **Feasible in practice:** an open-source grid market maker on dYdX already uses them (NautilusTrader tutorial).
- **Unknown:** whether the live config's short-term equity tier (200 orders at $10K) is enforced; the docs say it is not.
  - **Testable on dYdX testnet at no cost,** once Jx creates a throwaway testnet wallet.

## dYdX testnet check (2026-11-30; `tools/wick529/dydx_testnet_check.py`, workflow `dydx_testnet.yml`, report `data/public/dydx_testnet_check.json`)
**Setup:** each run creates a throwaway wallet in memory (never saved), funds it from dYdX's public testnet faucet, and tries post-only
bids 50% below market. No real money is involved.

**Validated (runs 5–9):**
- client v1.1.6: wallet derivation, node connection, signing, and broadcasting **both stateful and short-term post-only orders**;
- the chain validated the orders and refused them only on collateral grounds: code 10001, "exceed equity tier limit of 0 … net
  collateral +0";
- **the equity-tier limit is enforced on SHORT-TERM orders too.** dYdX's docs say short-term tiers are "no longer in effect"; the
  live chain says otherwise. Planning should therefore use the live config: short-term **200** at $10K–$100K, stateful **100**, so
  about 300 per $10K+ subaccount.

**Not validated:**
- the actual counts at the $10K tier. The testnet faucet returned HTTP 202 for USDC but credited only gas tokens (`adv4tnt`);
  the subaccount stayed at $0 after 10 minutes across five runs, and repeated requests hit HTTP 429.
- **Stopped here:** this is a faucet limitation, not our code. To finish, fund a testnet subaccount with test USDC through dYdX's
  testnet web faucet by hand, or measure on mainnet with the first live pilot.
