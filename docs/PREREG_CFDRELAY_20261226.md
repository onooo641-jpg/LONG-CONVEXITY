# CFDRELAY: a spare challenge that trades only when the main $10K account sits out (26 Dec 2026)

Jx: "Find ways to improve profit and shorten payout time and reducing capital without doing the opposite".
**Idea.** A funded account sits out: the working days while a payout is processed, after its profit pause, the wait after passing, and messy mornings.
A second $10K account at the same firm (the spare) trades only then. **Never more than one trade a day over both accounts.** The spare is paid from payouts only.
Mechanism: idle days are free chances, and when the main account fails the spare is already on its way, so the gap until the next payout is shorter.
Not a copy of #839/#840 (futures: reserves wait untraded, or both trade) nor of the $10K ladder (every account trades every day).

**Rules gate.** Several accounts allowed: FundingPips ($400K in total, help 34447233911953), CMC (terms 3.12), Finotive (terms, $600K), others per their account limits. AIFO: one account only, excluded.
FTMO warns against account rolling: priced, but needs that caveat. No opposite positions are possible (one trade a day).

**Decisions and what is known.** Each morning: a funded account goes first (the older purchase first), then the challenge. Whether an account sits out follows from its dates and balance (known the day before) or from
the opening move at 09:36, the same moment the trade is placed. Payout requests are made on the due date also on days without a trade. Buying a spare: at the morning's start, only after a first payout has arrived and if payouts received minus
all fees, after this purchase, stays at least R plain fees. A failed account is replaced at once if the other account is not alive (as today), otherwise by the same R rule.
**Arms:** R = 0, 1, 2, 4. All other settings as adopted. Engine: the two adopted simulators, turned into step-by-step accounts that share the money; with the spare off they must reproduce the adopted results exactly.

**Stage 1 (kill or pick):** seeds 931-934, slow times, 57% edge, both periods. Pick the arm with the best smaller gain among arms that are "not worse" (`cfdfair.worse`) in both periods; kill the firm if none gains 3% in both.
**Stage 2 (fresh):** seeds 941-946 (FundingPips 941-952), slow and quick times. PASS = "not worse" and gain at least +3% in all four cells, and profit not lower with the full and the bad edge. Repeat run of a pass.
Known limit: the first payout cannot come sooner, because the spare exists only after it. Even if it passes it means holding two accounts, so Jx decides whether to use it.

## Result (26 Dec 2026)
Stage 1 picks: FundingPips R=4, Finotive R=1, WSFunded R=4. Stage 2: **FundingPips PASS** in all cells (+28.7 / +22.7% slow, +23.1 / +19.0% quick), repeated identically; Finotive FAIL (quick: red years, own cash), WSFunded FAIL (slow 24-26: red years +0.5 points). Fees rise by 57% to 73%.
