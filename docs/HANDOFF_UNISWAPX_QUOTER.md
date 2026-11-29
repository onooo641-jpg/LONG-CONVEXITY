# UniswapX quoter kit (#371) — prepared 2026-11-29; nothing deployed, nothing live

**Economics (from `docs/PREREG_UNISWAPX_20261124.md`):**
- Arbitrum RFQ flow about $761M/yr. Newly approved quoters took 5–10% of fills.
- Volume-weighted gross spread 8.62 bps. Newcomer examples grossed $52–85K/yr (gross, not net).
- Paper run: a public route matched or beat the winning quote on 51% of 153 orders (median gap 0.4 bps).
- Unapproved filling is dead (0.4% of fills).

**Rules (Uniswap/docs `become-a-quoter.mdx`, via GitHub):**
- Answer every request within 500 ms (204 = no quote).
- Fades (winning and not filling) cost cooldowns of 15 min × 1.5^(fades−1). A fade rate above ~10% means removal.
- Onboarding: developers.uniswap.org/quoter → beta (≥ 5 exclusive fills) → production.

**Built:**

| Piece | File | Tested |
|---|---|---|
| Quote server (paper mode default: logs quotes, answers 204, so it cannot fade) | `tools/uniswapx_quoter/server.py` | 6 unit + HTTP tests |
| Executor (atomic fill through one fixed aggregator router; surplus kept; route shortfall reverts the fill) | `contracts/src/UniswapXExecutor.sol` | 6 Foundry tests in CI |
| Application text | `docs/UNISWAPX_QUOTER_APPLICATION_DRAFT.md` | — |

**Only Jx can do:**
1. Submit the intake form (individual vs company; KYC if asked).
2. Fund a filler wallet on Arbitrum (a little ETH for gas).
3. Approve deployment of the executor.

**After approval (session can do):**
- Arbitrum fork test against the real reactor;
- the KyberSwap-calldata builder for the callback;
- run the quote server in paper mode on a small VPS, then the beta fills.
