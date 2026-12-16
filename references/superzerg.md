# Superzerging — Max Deploy Within the Hard Cap

Triggered by `superzerg`, `superzerging`, `max zerg`, `zerg it to the max`, or an explicit request to deploy and coordinate the maximum number of agents the host and machine can safely run. A follow-up applies to the active task. Repeating the trigger keeps the original target; it never multiplies the target again.

> **Naming note:** `superzerging` is a community top-tier trigger, not a verified xQc quote. `overcooking` keeps its existing meaning (too much scope or load) and must **not** trigger max deploy. See [../docs/xqc-prompting-research.md](../docs/xqc-prompting-research.md) for verified xQc quotes versus community-coined commands.

## 1. Discover the real ceiling first

- Use any explicit user cap first: maximum active workers, maximum total starts, time, spend, or model limits.
- Inspect host limits next: sub-agent/team capacity, concurrency cap, total task budget, tool availability. Measure CPU, memory, and disk headroom before heavy local work.
- `superzerging` means **saturate the allowed cap and use the highest supported effort**, not a literal ×100 headcount. Never invent a cap, never exceed a user or host limit, and never silently raise a cap.
- If capacity is unknown or unobservable, fall back to 3 active light workers, ramp to 6 only while healthy, and report the lower observed ceiling. Label missing counters `unknown`, cap-limited runs `throttled`, and waiting work `queued`; say `unknown` instead of inventing a peak number.
- Before launch, declare the full finite envelope (cap, total starts, waves, local heavy limit, spend/time constraints, stop condition). Use [swarm-state.md](swarm-state.md) and run `python3 scripts/swarm_plan.py superzerg --groups G --roles R --cap N` for a zero-token preview.

## 2. Use maximum effort safely

- Use the highest reasoning/effort setting and strongest available orchestrator and worker models the user and host allow (cross-model offload where permitted).
- Do not silently change account, billing, permission, or model settings. Ask only when a missing cap or permission blocks safe deployment.
- Keep the lead in **zero worker slots**. Launch every role of the first group with separate delegation calls before doing your own work or waiting on any worker.

## 3. Deploy and coordinate the widest useful wave

- Split the task into as many genuinely independent departments/groups as it supports (for example: functionality, visuals/models, research/audit, QA). Assign each group a distinct objective and at least two complementary roles where possible.
- Fill every allowed worker slot with real workers. Queue groups that do not fit and refill slots as workers finish. Track actual host worker IDs and outcomes privately.
- Give shared files one writer or isolate workers in Git worktrees/preview dirs. Make handoffs real: send findings to the worker checking them or relay through the lead, resolve conflicts with direct checks, and feed verified results into the shared solution.
- Do not manufacture busywork to fill slots. If the task supports fewer useful groups, deploy the useful roles only and say so.

## 4. Keep the machine alive

- Heavy local processes (game engines, 3D renders, heavy builds, headless browsers) stay separately ramped: start at 2 to 4 concurrent instances (or 1 if memory is tight or each job saturates the host), step up by 1 to 2 only while CPU/RAM/disk headroom holds, and step back immediately on lag or swapping. Superzerg expands agent width, not an abrupt local-process storm.
- If the machine chokes, follow xQc's attested recovery move: cut by half, lower the cap, finish useful work, and report the new ceiling. `freeze`, `pause`, `cut by half`, or `swarm less` overrides `superzerging`.

## 5. Report honestly

- Announce the cap in one line before or with the launch: `superzerging: effort max, width N/cap · queued Q · heavy H/limit`.
- Reconcile counts against completed host task IDs. Exclude the lead, plans, retries, duplicates, failures, and unfilled slots. Use [../scripts/tally.py](../scripts/tally.py) when its 10-group math applies; otherwise use host receipts and your own verified check.
- Report requested vs. admitted vs. delivered, plus active and queued work. If a cap, permission, or blocker prevents the target, report `superzerg incomplete` with the reason and shortfall, then finish the useful work you can. Never bypass a limit.

## Quick plan template

Use Template Z7 in [templates.md](templates.md).
