# PREREG OWNFIT (2026-12-08): Jx's own strategies built per firm, loosened bar

**Jx (2026-12-08):** "It doesn't just have to be limited to these strategies; you can make your own if it passes."

**Why the earlier own-strategy searches deserve a re-run:**
- **#888** (Topstep, 60-stream pool) and **#886** (new families) chose streams on **2016–20**, under the old strict bar.
- **2016–20 does not predict later years.** In #888's pool the rank correlation is 0.05 from 2016–20 to 2021–23, and 0.32
  from 2021–23 to 2024–26. The top 10 by 2021–23 averaged $833/yr per account in 2024–26, against $98 for the pool.
- **Disclosure:** that last check used 2024–26 and was seen before this pre-registration. It is why the choice moves to
  2021–23. The Stage 0 rule below is therefore applied fresh only to DayTraders. Topstep's Stage 0 is already known to
  pass.

## Pool (no new parameters invented)

- **#888's 60 streams:**
  - ICT setups ×6, OR5, GAP ×12 and ONB ×6 on NQ/ES;
  - NY ORB 15/30/60 on NQ/ES/YM/RTY.
- **Plus the five session streams (#829).**
- Corrected engine (certain-only, AUDITW). Books are built **on time and 1 min late**. Every figure is the worse of the two.

## Firms (rules gate: complete register entries)

**Topstep 50K Consistency:**
- Only streams whose opposite overlap with Z (#888 `overlap`, 2016–26) is **< 30%** are allowed.
- 10–30% is flagged "grey" for the one batched question.
- Same-direction overlap must be < 10%.
- Pricing: TS_RULES, real-time floor, −API $174/yr.

**DayTraders EOD 50K $105:**
- No overlap limit.
- Pricing: `DT.eod(105, True)`, DLL $1,250, commission $1.02/contract, −CrossTrade $588/yr.

Lucid is not in the test: its 5 accounts go to Z.

## Stage 0 (kill-only, per firm)

Each stream is priced on 1 account at $900, worse-of.

**KILL the firm** if either holds:
- Spearman ρ(2021–23 → 2024–26) < 0.10;
- the top-10 by 2021–23 average ≤ the pool average in 2024–26.

## Choice (2021–23 only)

1. Each stream's risk ($900 or $1,300) is the one with the better 2021–23 worse-of on 1 account.
2. Streams are ranked by that 2021–23 $/yr.
3. Take the top 5, at most one per family+market (session streams count as their market+session).
4. Apply the anti-hedge within the set (`no_cross_hedge`).
5. One stream per account, 5 accounts.

## PASS (loosened bar, as FIRMFIT)

The 5-account set must have, worse of on-time and late:
- 2024–26 ≥ $3,000/yr;
- 2021–23 ≥ $0;
- max cash ≤ $15,000.

**At Topstep it is ADOPTED over the session-only set only if** its 2021–23 beats the session set's $4,302 (FIRMFIT). The
choice is on 2021–23, so 2024–26 is read once after.

Coin flip (1 account per stream, 2021–23, 200 runs, seed 1) is printed as information.

## When each input is known

- Stream risk and ranking use 2021–23 only.
- Books use signals known at each bar.
- The overlap screen uses Z's trades over 2016–26. This is a compliance screen, not a profit choice.

Command: `uv run python -m scripts.ownfit_20261208 | tee docs/jx_runs/ownfit_20261208.txt`. Re-run once, identical.

## Result (2026-12-08; `docs/jx_runs/ownfit_20261208.txt`, re-run identical)

| Firm | Stage 0 | Chosen on 2021–23 | 2021–23 | 2024–26 | Max cash | Verdict |
|---|---|---|---|---|---|---|
| Topstep | ρ 0.43; top-10 $531 vs pool −$111: continue | ORB RTY 60 $1,300, ORB ES 60 $900, ORB YM 15 $1,300, ICT ES breaker_retest $900, GAP ES 0.25/0.5/0.5 $1,300 | $12,137 | $1,460 | $13,551 | **FAIL** (2024–26 < $3,000). Not adopted over the session set |
| DayTraders $105 | ρ 0.46; top-10 $246 vs pool −$1,134: continue | NQ:NY:15, ORB ES 60, ORB NQ 15, ORB RTY 60 (all $1,300), ONB ES 1.25 edge $900 | $2,349 | $871 | $29,910 | **FAIL** |

Selection on 2021–23 ranks streams better than chance, but the top five drop to ~$1K/yr in 2024–26 once the per-stream
risk is chosen, the overlap screen applied, and the five run as a set. The Topstep set stays the five session streams
(FIRMFIT: $9,702/yr). Information: the Asia/London session streams lose at Topstep (2024–26, $900: NQ London −$1,157,
ES London −$1,185, NQ Asia −$565), so a zero-overlap Topstep set has no profitable streams.
