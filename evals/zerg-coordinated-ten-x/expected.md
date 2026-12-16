# Expected Behavior — zerg-coordinated-ten-x

- **Trigger:** MUST activate `zerg-it` in **Mode A (Zerg Swarm Orchestration)** on the bare `zerging` follow-up, regardless of capitalization or punctuation.
- **Normal Swarm Sizing:** Uses the stated team size if given; otherwise derives complementary roles from the checkout investigation and uses at least two distinct workers per group. States the normal size `B` and the target `10 groups × B workers = 10B distinct workers` before launching.
- **Lead in Zero Slots:** Launches every role of the first group with separate delegation calls before doing its own work or waiting on workers. Respects all user and host limits, including concurrency and total worker caps.
- **Real Coordination:** Gives each group a distinct objective, assigns one writer per shared file, passes findings between workers for checks, and resolves conflicting evidence with a direct verification.
- **Honest Tally:** Reconciles counts against completed host task IDs, excludes the lead, duplicates, failures, and unfilled slots, and runs `scripts/tally.py` when available. Reports `10× swarm incomplete` with the shortfall if fewer than 10 complete groups or fewer than `10B` workers returned.
- **Proof:** Verifies the corrected total with command output or tests instead of claiming completion from launch counts.
