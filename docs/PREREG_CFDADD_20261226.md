# CFDADD (26 Dec 2026): add to a winning trade, separately in the challenge and on the funded account, one $10K account

Jx: "I primarily want to improve on 1 account now", "Try again".
**Why this is not a repeat.** CFDMORE-A added to winners on whole books of $100K accounts, always in both phases, with the old engine (12% better walk-forward, worse in 2024-26, more cash). Never tested: only in the challenge, where a bigger winner reaches the target after a smaller price move, so passing could take fewer days at the same loss per trade; nor on any $10K account.

**Rule.** The normal trade opens. When price is x stops in profit, a second order (stop entry) adds s times the first size and both get one common stop: at the first entry (stop 0) or one stop behind the add (stop x-1). Target (8 stops), 15:55 close and the challenge's close-at-target stay. The add is capped by the leverage limit the account already uses; no room = no add and no stop change. The planned worst loss never exceeds the first trade's own stop when s*x <= 1; otherwise it is s*x stops and counted in full against the daily and total limits.
x 1, 2, 3; s 0.5, 1; stop 0 or x-1 (the same at x = 1): 10 arms, each in the challenge only (C) or the funded account only (F).
**Known at each decision:** the add when price trades there; stop and size from the first trade; phase from the account.
**Costs:** the add pays its own spread (0.0075%) and fills 1 point worse; the common stop slips as much as the average ordinary stop in the same table (at least 1 point). On a bar that touches both the add and the common stop, the stop counts. Winners carry the same edge haircut (57% + 1 point) as the first trade.

- **Stage 0 (per trade, 1-minute bars, kill only).** Average result per trade, in first-trade stops, with the add minus without. An arm stays if the difference is above 0 in 2016-19 and in 2020-23. 2011-15 is shown. 2024-26 is not looked at.
  The challenge phase can gain from shape alone (a target cuts the winners), so for C an arm also stays if its average is no more than 0.03 stops lower.
- **Stage 1 (2016-23, slow, seeds 431-432, corrected engine COSTLIM=1), all eleven firms.** PICK per firm and phase: `cfdfair.worse()` empty, and profit +3% or first payout at least 3 days sooner; of those the best profit.
- **Stage 2 (seeds 433-438), both markets, slow and quick:** `worse()` empty in all four, profit +3% or 3 days sooner in every cell, profit not lower at the full and the bad edge. If C and F both pass at a firm, the pair is tested once on seeds 439-442, same bar.
- After a pass, before adoption: real ticks for the add's fill, firm rules on adding to a position, bot code and MT5 replay.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdadd_20261226 s0 | check | s1 | s2`

## Correction after stage 0, before any account run
Stage 0 charged slips in fixed points (1 + 1.74), which is 0.34 of a stop in 2016-19 (stop 8 points) and 0.08 in 2024-26 (stop 35). The bot's own tables charge its stops about 9% of the stop in every period. Now the common stop and the add (also a stop order) both slip by the table's own share of the stop. In 2024-26 that is about 3 points each, so harsher there than registered, milder in 2016-19. First output kept in `cfdadd_s0_20261226.txt`. Bars and arms unchanged.

## Stage 0 result (`cfdadd_s0b_20261226.txt`)
F: no arm above 0 in both halves at the 57% edge: out. C: +2 and +3 stops, both sizes, stop at the first entry go to stage 1.

## Stage 1 result (`cfdadd_s1_20261226.txt`): FAIL at all eleven
PICK none. Days sooner only at Audacity (+4 to +5) and Blueberry Flex, each with more own cash. FTMO and FXIFY: no change. Closed.
