# Prop search 5 (2026-12-02), Stage 0 only: firms never examined on their own pages

**Rule (rules gate, CLAUDE.md 2026-12-02):** a firm moves past Stage 0 only if, from its own pages:
- Malaysia is allowed;
- an own automated strategy is allowed;
- no compliance clause (stacking, repeat-bust restriction, one account per IP) blocks recycling;
- it trades CME index futures (the own streams).

| Firm | Stage 0 result | Evidence (stored pages) |
|---|---|---|
| Breakout | KILL: not CME futures (crypto/CFD "trade ideas") | `data/public/propverify/breakoutprop.com.json` |
| Trade The Pool | KILL: stocks only | `tradethepool.com.json` |
| BrightFunded | KILL: CFD | `brightfunded.com.json` |
| E8 Futures | KILL: pages sit behind a bot security check (Cloudflare); not circumvented | `e8markets.com.json` |
| Legends Trading | KILL: stored page nearly empty (1.4 KB), no rules readable | `legendstrading.com.json` |
| Bulenox | KILL (already): its rules lose on coin flips (prop search 2: Momentum −$22.7K) | prop_search2 |
| **BluSky (Orbit 50K)** | **KILL.** Malaysia allowed; 3 funded accounts; copiers allowed. But: (1) "If you breach the drawdown on 3 or more Sim Funded or Live Brokerage accounts, we may restrict you to a single active ... account"; recycling zero-edge accounts breaches routinely. (2) A $10,000 profit ceiling per account triggers a review, and a call-up merges every sim account into one live account. (3) No explicit own-bot permission; "automated software ... to unfairly influence outcomes" banned. (4) Orbit evaluation price not published. | help.blusky.pro 17297032, 17286518, 17290897, 12433943, 12069208, 12434004, 16300866 (`data/public/propverify/*blusky*`) |
| NexGen ProTrader | not checked: no stored pages | — |

**Result:** no new firm passes Stage 0. Own-stream capacity stays:
- Lucid (passes the gate);
- TTP and Topstep Challenges (blocked pending written answers, Q19/Q20).

**Side check from the same lesson (repeat-bust clauses at the firms in the plan):**
- Lucid: only for live accounts ("repeatedly blow live accounts ... longer cooldowns"; legacy LucidMaxx pricing tiers rise).
- TTP: denial of access only after repeated rule breaches following notice.
- Topstep: the account-stacking clause (already in the register).
