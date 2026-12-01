# PREREG #846 (2026-12-01): keep the NY streams, but never stay opposite the friend's strategy

**Why.** #845: dropping the NY streams costs 36–51%. The middle option: Jx's PC also runs the friend's model in shadow
(dry-run, sends nothing). Two rules follow:
- **Exit:** when the shadow model's entry fills opposite an open own NY position (NQ NY or ES NY), the own position is closed
  at the close of that minute.
- **Skip:** an own NY entry is skipped if the shadow model already holds the opposite side.

**Knowable at decision:** the shadow model runs on the same closed 1-minute bars as the friend's bot, so its fill minute is
known at that bar's close. The friend's real fills can differ from the model by slippage or timing; that is not modelled.

**Rule.**
- #829's P5 book (touch and through).
- NQ NY and ES NY trades are rewritten:
  - an exit at the 1-minute close of the first opposite friend fill inside the trade;
  - P&L = direction × (exit − entry) × $/point × contracts − the trade's original commission;
  - trades skipped where a friend opposite position is open at entry.
- Then the #843 move-live model (#842 ladder), 5 accounts.

**PASS (worth adopting)** — both, touch fills:
1. JUDGED ≥ 0.9 × P5 under #843 ($13,259/yr);
2. HOLDOUT ≥ 0.9 × $13,096/yr.

Through fills are reported as a check.

```
uv run python -m scripts.ny_flatten_846_20261201 | tee docs/jx_runs/ny_flatten_846_20261201.txt
```
