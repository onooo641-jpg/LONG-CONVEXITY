# PREREG #837 (2026-12-01): #829's five streams on The Trading Pit Futures Prime 50K

**Why.**
- TTP allows bots and copying between a trader's own accounts. It bans only shared or mirrored trading between different
  people (official pages, prop search 4 addendum), so Jx's own streams are allowed.
- Up to 5 accounts are tolerated ("more than 5 … can lead to upgrades being denied").
- The model (`TTP_PRIME50`, radar addendum 10): $99, 40% evaluation consistency, 30-day evaluation limit, payout 50% up to
  $2,500, 80% split.
- **Caveat:** The Trading Pit is on the Securities Commission Malaysia Investor Alert List (since 2025-12-06). That is a
  regulatory warning, not a ban; it is Jx's call.

**Streams.** #829's five at 1.25R, anti-hedged.

**Readings.** Whether TTP's drawdown counts open P&L is inferred, not stated. The judged reading is real-time; EOD-only is
reported.

**PASS (#837), real-time**, 2021-01..2026-10 — all of:
1. net ≥ $8,000/yr;
2. HOLDOUT > 0;
3. cash ≤ $10,000;
4. VALIDATE coin-flip portfolio median > 0.

```
uv run python -m scripts.ttp_837_20261201 | tee docs/jx_runs/ttp_837_20261201.txt
```

## Result (2026-12-01; `docs/jx_runs/ttp_837_20261201.txt`): FAIL as judged; passes if TTP's drawdown is end-of-day only
| Reading | 2021–26 $/yr | Cash on hand | Holdout $/yr | VALIDATE coin flip $/yr | Checks |
|---|---|---|---|---|---|
| **real-time (judged)** | $4,176 | $9,993 | $2,840 | $3,247 | fail (< $8K) |
| EOD-only | $12,104 | $4,708 | $14,146 | $8,601 | pass |

- **Jx action:** ask TTP support whether the Futures Prime drawdown is checked on open P&L intraday (support question 11).
  - If end-of-day only, re-register at the confirmed rule.
  - It would add up to 5 accounts, subject to Jx's view of the SC Investor Alert List entry.

## Addendum A (2026-12-01): the drawdown rule is verified on TTP's own page; re-judged (registered before the new runs)
- **TTP's rule** (support.thetradingpit.com 836071, captured 2026-12-01 in `data/public/prop4_pages.json.gz`): "Max Drawdown
  (Trailing On End-Of-Day Balance) … your Max Drawdown trails your end-of-day balance — **based on closed P&L, not intraday
  peaks** … If your balance falls to the drawdown level, the account is breached."
  - So the **EOD-only reading is the correct one.** #837 passed under it: $12,104/yr, cash $4,708, holdout $14,146,
    VALIDATE coin flip $8,601.
- **Other rules on the same page:**
  - Copy trading only across up to 5 of one's **own** accounts.
  - The Daily Pause applies in the Challenge only.
  - **No overnight or weekend positions:** anything open at 14:55 CT is force-closed.
  - The ASIA stream opens after the 17:00 CT reopen and is flat by 00:30 CT, so it never holds through a close. Whether TTP
    counts it as "overnight" is not certain.
- **Re-judgement:**
  - #837 = **PASS on the verified rule**, conditional on Jx accepting the SC Investor Alert List caveat.
  - A no-ASIA version (4 streams) is reported as the safe reading of the overnight rule.
- **Also reported (information):** the friend's strategy on TTP Prime under the verified close-only rule (single account,
  coin flip). The pre-live audit had it at $50,495 close-only but judged real-time. Whether TTP allows a strategy written by
  someone else ("copying from other traders or sources is prohibited") is a support question.

### Addendum A result (`docs/jx_runs/ttp_837b_20261201.txt`): #837 PASS on the verified rule
| Close-only drawdown (verified), $99, reset $79 | 2021–26 $/yr | Holdout $/yr | Cash on hand |
|---|---|---|---|
| **5 streams** | **$13,223** | **$15,271** | $3,230 |
| 4 streams (no ASIA, safe reading of "no overnight") | $10,689 | $13,965 | $2,688 |

- **#837: PASS**, conditional on Jx accepting the SC Investor Alert List caveat. Use the 4-stream version unless TTP confirms
  that evening-session trades closed before 14:55 CT are allowed.
- **The friend's strategy at TTP Prime, close-only, 1 account, 2016–26:**
  - real $50,495 ($4,662/yr); coin flip $18,512 (98% positive); dip −$4,920.
  - That **meets the prop qualifying bar** (real ≥ $19,017, coin flip ≥ $5,000, dip ≥ −$5,794).
  - TTP's "copying from other traders or sources is prohibited" makes running someone else's strategy a support question.
  - If the friend also traded it there, it would count as mirrored trading between users.

## Addendum B (2026-12-02, before the run): TTP's new payout cap
- TTP's Futures Prime rewards page (836079, crawled 2026-12-01 23:55 UTC, `data/public/help_crawl.json.gz`): the maximum
  per request on a 50K is **$2,000 for accounts bought on or after 2 December 2026** (was $2,500). Jx would buy after
  this date.
- Re-run #837b's rules with `payout_cap=2000` (everything else unchanged): 5 streams and 4 streams, JUDGED and HOLDOUT;
  the friend's strategy on 1 account.
- The figures replace TTP837b if they differ by more than 5%; #837's verdict is re-judged on its registered bars.

```
uv run python -m scripts.ttp_837b_20261201 --cap2000 | tee docs/jx_runs/ttp_837b_cap2000_20261202.txt
```

## Addendum C (2026-12-02, before the run): one reward every 7 days
- TTP's Futures Prime rewards page (836079): "you can request a reward every 7 days". Not modelled so far.
- Re-run addendum B's rules ($2,000 cap) plus `payout_every_days=7` (new rule field, tested). Re-judged on #837's bars;
  supersedes TTP837c if more than 5% lower.

```
uv run python -m scripts.ttp_837b_20261201 --cap2000 --every7 | tee docs/jx_runs/ttp_837b_every7_20261202.txt
```

## Addendum D (2026-12-02, information, before the run): commission sensitivity
- TTP's pages do not state the per-contract commission; the model uses $1.24 per micro round trip.
- Addendum C's rules, own streams with net = gross − c × micros, for c ∈ {$1.00, $1.50, $2.00}. JUDGED and HOLDOUT, 5
  streams. The break-even c for #837's $8,000/yr bar is read off the table.

```
uv run python -m scripts.ttp_837b_20261201 --cap2000 --every7 --comm | tee docs/jx_runs/ttp_837b_comm_20261202.txt
```
