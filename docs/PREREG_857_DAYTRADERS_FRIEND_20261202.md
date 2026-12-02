# PREREG #857 (2026-12-02): the friend's strategy on 5 DayTraders EOD 50K accounts, full rules

**Why.**
- DayTraders has no same-strategy clause: only "trading for other people" and hedging, including opposite positions
  "coordinated with other people", are banned.
- Copying the same trades across your own accounts and to other firms is explicitly allowed (17704087, 17704076). So the
  friend's strategy may not need the written permission Topstep needs (Q1).
- Register entry "DayTraders EOD 50K (friend's strategy)": all 22 categories filled. Risks: price, discretionary
  call to live.

**Rule.**
- `DT_EOD50` (scripts/radar_models.py; matches the official pages), real-time breach (DayTraders: "at all times,
  including intraday").
- Activity rule: Lifetime evaluation 4 days per 30; Monthly Pro 1 day per 30 with $5 every 30 days (#847's setup).
- DLL $1,250 as a per-trade cap. DayTraders' commission $1.02 per micro round trip (net = gross − 1.02 × contracts).
- The friend's trades at $900 risk. Prices $99 and $105 (Jx's checkout, PJ1).
- (a) DayTraders alone: 5 accounts running copies of the same trades (same direction).
- (b) Plan: Lucid 5 own streams (#829 book, #843 model, #850 A) + DayTraders 5 × friend, with the anti-hedge filter
  across ALL accounts. Lucid bans hedging "between different firms"; the earlier entry wins, as PL4.
- JUDGED 2021–26 and HOLDOUT; worst start dip over monthly starts for (b).

**Plan line (information, no pass/fail beyond the rules gate):** reported as the DayTraders option beside Topstep Q1.
- Coin-flip check: VALIDATE median for one DayTraders account, 200 runs, seed 1, must be > 0 for the line to count as
  structural.

```
uv run python -m scripts.dt_friend_857_20261202 | tee docs/jx_runs/dt_friend_857_20261202.txt
```

## Addendum A (2026-12-02, information, before the run): the full period
- The friend's raw trades lost $12.0K/yr in 2016–20 and made $9.9K/yr in 2021–26. With coin flips near $0, the DayTraders
  line depends on that edge, so the full period 2016-01..2026-10 is reported too: 5 accounts at $99, plus each year
  separately.

```
uv run python -m scripts.dt_friend_857_20261202 --full | tee docs/jx_runs/dt_friend_857a_20261202.txt
```
