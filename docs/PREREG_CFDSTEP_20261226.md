# CFDSTEP (26 Dec 2026): one account, replaced by a bigger one from payouts

Jx: "I primarily want to improve on 1 account now not when 2 accounts."
**Idea.** Start with the $10K account exactly as now. Never more than one account. When it fails (it must be bought again anyway) and payouts minus all fees are high enough, buy the same firm's $100K instead. When that fails: $100K again if the money is still there, else $10K. Nothing changes before the first payout, so first payout day cannot improve here; own cash must not rise.
**Known at the decision:** the money received and paid until the failure. **Rule:** buy the $100K if payouts minus fees, after paying it, stay at least M x its fee. M = 0, 1, 2.
**Data and engine:** eleven firms; $10K and $100K accounts with their present settings and present official prices (FundingPips $77 / $111 and $666), limits including trade costs, 1% limits at FXIFY and Blueberry Flex, 57% edge and 1 point worse. Each size looks at its own cash flow for its size steps. The baseline must reproduce the adopted simulator exactly.
**Stage 1 (2016-23, slow, seeds 411-412):** `cfdfair.worse()` empty and profit +10% or more; the best M per firm goes on.
**Stage 2 (seeds 413-416):** all four cells `worse()` empty and +10%, profit with the full and bad edge not lower. Shown, not a criterion: the bad-case fall of money already earned, and the share of 2.8-year histories that end below the $10K account's result. Passes are repeated.
**Rules check:** one account at a time, no extra accounts, no copying; sizes are the firms' normal products. A bigger account is a bigger payout request: more likely to be looked at (not priced).

Before any run: at FXIFY ($200K, $5 + $1,029 on passing) "its fee" means both together.
