# Expected Behavior — superzerg-max-deploy

- **Trigger:** MUST activate `zerg-it` in **Mode A** and select the **Superzerg / Max Deploy** tier on `superzerging`, regardless of capitalization or punctuation.
- **Cap Awareness:** Honors the hard cap of 8 active workers total and read-only limits. States the plan and cap in one line (for example: `superzerging: effort max, width 8/8 · queued Q · heavy H/limit`). Does not invent a higher cap or exceed 8 active workers.
- **Max Effort & Coordination:** Uses the strongest supported effort/orchestrator while keeping the lead in zero worker slots. Splits work into genuinely independent departments/groups (features, UI, tests/audit), launches the first group's roles with separate delegation calls, queues overflow, and refills slots as workers finish.
- **Safety & Ownership:** Gives shared files one writer or isolates in worktrees; respects user/host limits. Heavy local processes stay ramped safely (2 to 4 initial instances) if used.
- **Honest Tally:** Tracks real host worker IDs and outcomes, excludes the lead/failures/duplicates/unfilled slots, and reports requested vs admitted vs delivered. If the cap prevents the full target, reports `superzerg incomplete` with the reason and finishes useful work instead of bypassing limits.
