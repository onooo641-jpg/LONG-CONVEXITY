# PREREG #851 (2026-12-02, information): what Lucid's 50% consistency add-on is worth for the own streams

**Question.** LucidFlex evaluations need the best day ≤ 40% of profit, or 50% with a paid add-on (price not published).
How much more do #829's streams make with it, so Jx can compare it with the add-on's price at checkout?

**Rule.**
- #829's book, 5 accounts, #843 move-live model (variant A, #842 ladder), Lucid's real micro commission (#850 A).
- `combine_consistency` 0.40 vs 0.50. Touch and through fills, JUDGED and HOLDOUT.
- The add-on's break-even price per evaluation = extra $/yr ÷ evaluations bought per year.
- Information only.

```
uv run python -m scripts.lucid_addon_851_20261202 | tee docs/jx_runs/lucid_addon_851_20261202.txt
```
