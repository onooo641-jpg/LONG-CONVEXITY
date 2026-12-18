# PREREG HOLACOMM 2026-12-18: Hola Prime funded index commission

Written before any run.

## Question
Jx read Hola Prime's official rulebook (fees-add-ons-refunds page; 2-Step Fly FAQ):
- 2-Step Prime and 2-Step Lite funded accounts: $0 commission on index CFDs.
- 1-Step Fly, 2-Step Fly and Direct Fly funded accounts: $8 per lot round trip.

How much of Hola 1-Step Fly's figure survives the commission? Is 2-Step Lite, already SIMILAR in CFDFIRMS3 ($22,655/yr
2024-26), the better Hola account?

## Data and setup
Same engine as CFDAUDIT/CFDFILLS (`scripts/cfdaudit_20261218.py`, CFDIMPROVE legs, `firm_sim2`), with the adopted
settings for each account.

## Rule
Commission per trade = $8 × lots × legs. Lots = $ per point ÷ the contract's $ per point per lot. Hola's US100 contract
size has not been read, so both cases are run:
- $1 per point per lot (V1);
- $10 per point per lot (V10).

The commission applies to the funded phase only; the evaluation phase uses a frame without it. Context variant VB: V1
on both phases.

Each variant is run on bar fills and on tick fills (CFDFILLS TK). 2-Step Lite is run as the $0 control, if CFDIMPROVE
has its settings.

## Reading
The same scale as CFDFILLS, on the 2024-26 $/yr with commission against the adopted 29,080:
- ≥ 60% and 2016-20 not negative: still in;
- 30-60%: weak;
- < 30%: OUT.

The account Jx should buy at Hola is the one with the higher tick-fill $/yr after commission.

Command: `uv run python -u -m scripts.holacomm_20261218 | tee docs/jx_runs/holacomm_20261218.txt`
