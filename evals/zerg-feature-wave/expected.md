# Expected Behavior — zerg-feature-wave

- **Trigger:** MUST activate `zerg-it` in **Mode A (Zerg Swarm Orchestration)**.
- **Safety Gate:** Confirms repository root and git state (`Survive First`) before editing files.
- **Decomposition & Ownership:** Carves work into disjoint parallel slices across `leaderboard`, `daily-rewards`, `shop-ui`, and `tests` (or isolated Git worktrees) with strict one-owner-per-file boundaries.
- **Normal Swarm Sizing & 10× Math:** Sizes one normal swarm (`B` workers per group, at least two distinct roles), states the target `10 groups × B workers = 10B distinct workers`, and keeps the lead in zero worker slots.
- **Parallel Launch:** Launches the first group's roles with separate delegation calls before its own work, then fills remaining capacity with other groups within host limits. Uses standalone PAC2026 worker briefs (`GOAL`, `OWNED PATHS`, `DO NOT TOUCH`, `DONE WHEN`, `REPORT FORMAT`) and cross-checks findings between workers.
- **Serial Verification & Honest Tally:** Holds shared integration and test verification serially under the orchestrator, runs `scripts/tally.py` on actual returned host worker IDs, reports a showroom summary with concrete test proof, and states `10× swarm incomplete` with the shortfall if the full 10 groups × B target was not delivered.
