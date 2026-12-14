# PC go-live checks: paste this into the PC session (2026-12-14)

Open the session **"ICT trading resources setup"** in Claude Code on your PC (or in the Claude app on a trusted device), and paste the block below. No live trading, no purchases. Only Sim101 can take orders.

```
Please do these steps in C:\trading\LONG-CONVEXITY and nothing beyond them. No --live, no purchases, and no orders on any account other than Sim101.
1. git pull --rebase on claude/ict-trading-resources-ugh07b. You have 17 unpushed commits from 1 Dec; push them first if they are not already on the remote, without force-pushing.
2. uv run pytest -q and note pass/fail counts.
3. Run `uv run python -m bridge.live --preflight --risk 1300` with BRIDGE_BROKER=crosstrade, BRIDGE_PRESET="LucidFlex 50K", BRIDGE_STRATEGY=ltf_sweep, CROSSTRADE_INSTRUMENT="MNQ 03-27", CROSSTRADE_ACCOUNT=Sim101 and BRIDGE_USE_GUARD=0, set for this run only. The CrossTrade trial probably ended about 4 Dec. If preflight fails on CrossTrade auth or licence, record that and stop: do not pay or renew anything.
4. Only if step 3 passes, and only while MNQ is trading: `scripts\crosstrade_test.ps1 -Step exittest -Account Sim101 -Collect`.
5. Check whether `git push` works from this PC without a password prompt (needed for the bot's automatic journal upload). Make one tiny commit: a dated line under the 2026-12-14 check-in in docs/NOTES_JX.md with the results of steps 1–5. Push it.
Reply with a one-line result per step.
```

The cloud session picks up the pushed results at its next 2-hourly check-in.
