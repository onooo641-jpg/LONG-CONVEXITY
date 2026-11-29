# UniswapX quoter application — draft (not sent; Jx decides)

**Where it goes:** the intake form at **https://developers.uniswap.org/quoter** (questions: quoters@uniswap.org), per Uniswap's
"become a quoter" page (Uniswap/docs on GitHub, read 2026-11-29). Fill in the bracketed parts. Keep it short; they mostly want to know you can quote reliably.

---

**Subject:** UniswapX quoter application — Arbitrum (and Base)

Hi UniswapX team,

We'd like to join the UniswapX RFQ quoter set on Arbitrum (and later Base).

- **Who we are:** [team / company name], a small quantitative team based in Malaysia. Contact: [name, email, Telegram].
- **What we've built:** a quoting engine that prices UniswapX orders against on-chain liquidity via DEX-aggregator routes and fills
  atomically through an executor contract (no inventory needed to start). We ran it in shadow mode for 36 hours on live Arbitrum orders
  (2026-11-24/26): on 153 filled orders our quote matched or beat the winning quote on 51% of them, with a median gap of 0.4 bps.
- **Reliability:** we will only quote what we can fill atomically, so fades should be rare; we're happy to start with a low size limit
  and the usual beta period.
- **Infrastructure:** quote server [region / provider], filler wallet [address], executor contract [address, once deployed].
- **Pairs and size:** majors and stables first (ETH, WBTC, ARB, USDC, USDT), typical order sizes $1K–$100K.

Happy to share our shadow-mode logs or run a test period on your side.

Thanks,
[name]

---

**Before sending (checklist):**
1. Decide whether to apply as an individual or a company (the form may ask; CoW needed a company, UniswapX may not).
2. A filler wallet with a little ETH on Arbitrum for gas.
3. **Built 2026-11-29 (not deployed):**
   - quote server `tools/uniswapx_quoter/server.py`: spec request/response, 204 rules, circuit breaker, 350 ms budget, paper mode
     default; tests in `tests/test_uniswapx_quoter.py`;
   - executor contract `contracts/src/UniswapXExecutor.sol`: 6 mock Foundry tests pass in CI
     (`docs/jx_runs/uniswapx_executor_test.txt`), including the callback-selector match.
   - **Still to do after approval:** an Arbitrum fork test against the real V3 Dutch reactor
     (0xB274d5F4b833b61B340b654d600A864fB604a87c), deployment from Jx's wallet, and the beta (≥ 5 exclusive fills).
4. Expect questions on latency: our 36-hour test measured price, not speed.

## Intake form answers (form seen 2026-11-29; personal fields left for Jx, never committed)
- **Company name:** no company exists. Give a trading name **and say "individual / sole trader"**; do not claim an incorporated company.
- **Where based:** Malaysia.
- **Wallet address:** a new dedicated Arbitrum filler wallet, used only for this. Never share its seed.
- **GitHub handle:** the repo is public, so they can see the executor and server code.
- **90%+ fill-rate commitment:** **Yes.** We quote only routes we can fill atomically, quotes carry a safety margin, and a circuit
  breaker stops quoting after misses.
- **On-chain experience:** see the template below.
- **Capital:** an amount Jx really has. Fills are atomic through on-chain routes, so capital covers gas plus a small buffer.
- **Max swap size:** 25,000 USDC to start (beta), to raise after a clean fill record.
- **Pairs:** about 10–15 (Arbitrum majors and stables).
- **Asset mix:** about 60% ETH/WETH–stable, 25% stable–stable (USDC/USDT/DAI), 15% WBTC and ARB.
- **Other RFQ systems:** none yet (truthful). A CoW Protocol solver application is pending.
