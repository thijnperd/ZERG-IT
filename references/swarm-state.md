# Swarm State, Envelope, Handoff & Control Moves

Read this when a Mode A run has more than one wave, uses Zerg or Superzerg, pauses, switches models, or must survive a context reset. These rules combine the best safeguards from the December 2026 community skills.

## 1. Finite envelope before launch

State one compact envelope before dispatch:

```text
mode: swarm | zerg | superzerg | supercook | bake-off
groups: G × roles: R = target T distinct workers (lead = 0 slots)
active cap: N or unknown
total starts: S (retries/replacements count)
max waves: W
heavy local cap: H (engines, renders, builds, browsers)
spend/time limits: [explicit cap or none]
stop condition: [binary done check or blocker]
```

- Use the explicit user cap first, then host limits, then a safe inferred default. State inferred limits in one line. Ask once only when missing spend or permission is a material gate.
- Never treat `zerg`, `superzerg`, `10x`, or "unlimited" as permission for an infinite budget. Never raise a cap silently; only an explicit user change raises it.
- If the active cap is unknown: start with 3 active light workers, ramp to 6 only while load stays healthy, and report the lower observed ceiling. Label unobservable counters `unknown`, cap-limited runs `throttled`, and waiting work `queued`. Do not call a throttled run "fully parallel".
- Optional zero-token preview: `python3 scripts/swarm_plan.py <mode> ...` (see [../scripts/swarm_plan.py](../scripts/swarm_plan.py)). It computes targets and waves only; it launches nothing.
- Workers never spawn child swarms or re-zerg. Only the lead expands. Repeating a trigger keeps the original target. A total start cap covers replacements and retries.
- If two consecutive waves finish nothing, stop widening. Narrow and deepen at higher effort, and say so.

## 2. Status and count vocabulary

Use these labels in boards and reports: `RUNNING`, `QUEUED`, `THROTTLED`, `PAUSED`, `DONE`, `FAILED`, `UNKNOWN`.

Report four separate numbers: **requested**, **admitted**, **delivered**, and **queued**. Never count plans, launch budgets, the lead, retries, duplicates, failures, or unfilled slots as delivered workers. Missing host records mean `unknown` or `unverified`, not success.

## 3. Durable `.swarm/` files

On multi-wave, Zerg, Superzerg, review-heavy, or handoff runs, keep three small files when the repo is writable (use Template Z8 in [templates.md](templates.md)):

- `.swarm/BOARD.md` — live cap, envelope, and one row per department/worker with host ID, owner paths, status, and last evidence.
- `.swarm/LEDGER.md` — append one line per wave: width, effort, observable spend, shipped proof, benched items, shortfalls, cap changes.
- `.swarm/HANDOFF.md` — current goal, constraints, user corrections, changed paths, active assignments, checks already run, next steps, and active spells.

Keep these files free of secrets and private transcripts. Keep them untracked/uncommitted unless the user asks to commit them. Update them after every wave and before any model switch. The repo is the memory when chat context is lost.

## 4. Control moves

| User says | Action |
|---|---|
| `swarm it harder` / `keep swarming` | Increase useful parallel coverage within the existing cap. Unblock stalled work and get a second set of eyes on failing cases. Keep current model/effort unless the user names a change. |
| `swarm less` / `swarm a little bit less` / `cut by half` | Halve the next wave or lower the active cap as stated. Let running workers finish, report the new width, and step back on lag or swapping. |
| `pause` / `pause it` / `PAUSE IT` | Hard halt: start nothing new, stop every worker the host's way, check that they stopped, mark the board `PAUSED`, and show it. Resume only on an explicit order after a fresh cap and baseline check. |
| `tell everyone to hold` | Soft pause: let the current atomic step finish, then stop before new work. |
| `freeze` | Stabilization: no new features. Allow only bug fixes and regression checks. |
| `repopulate` | Sync stalled or outdated workers to the latest state, give them open work, fill free seats up to the cap, and report who had stalled and why. |
| `forget about that` / `I overcooked` | Cancel only the part the user just walked back across every affected worker. Keep the original goal and all unaffected work; simplify if you overcomplicated it. |
| `show proof` / `prove it` / `make no mistakes` | Agree on the observable check, run the cheapest credible test, and report receipts and exact gaps. Proof may refer to the last identified run without restarting it. Never promise perfection. |
| `astra'd` / `astrid` | Route the named part (or active task) to GPT-6.3 Astra through an authorized path. Never silently substitute another model. If unavailable, say so and give a short Astra handoff. |
| `never ...` / `hash that` | Broadcast a permanent rule/ban to all workers, or revoke the prior one. Apply bans to existing outputs too. |

## 5. Good Cop Bad Cop review loop

Use for `good cop bad cop`, `absolute cinema`, `garbage`, `give me more options`, and other fast review spells.

1. **Line them up.** Show numbered variants grouped by category in the real app/page on a separate test area. Keep the main build untouched, label old vs. new, and check every angle yourself first.
2. **Take the roll call.** Record one verdict per item: `KEEP` (freeze and protect), `TWEAK` (exact delta), `REDO` (new direction, not a nudge), `KILL`, or `PERMA-BAN` (remove everywhere and broadcast the rule). The latest verdict wins. Do not argue or grovel; reply with the fix plan and next lineup.
3. **Generalize the note.** Turn a specific complaint into a rule applied to every matching item in every active worker. When the bar moves ("crisis", "alert mode"), record reference examples and re-check in-flight work.
4. **Protect and breed winners.** Keep praised items unchanged, and generate follow-up variants from winners. Map multiple winners onto appropriate tiers when useful.

## 6. Model switch and successor handoff

- Before a handoff, update `.swarm/HANDOFF.md` with goal, corrections, changed paths, active assignments, checks already run, remaining work, and active spells.
- The successor reads the handoff, inspects the current revision and files, and states back the plan and code words before taking command. Do not re-run settled checks; verify changes and run checks on the integrated target.
- Pass along only what the successor needs. Do not claim model A's work was done by model B. If the user only says `swarm`, continue the last unfinished request; ask what to swarm only when no target exists.
- Workspace changes and previews must stay in their proper locations; never overwrite dirty or concurrent edits.

## 7. Lead behavior and verification

- Stay responsive: small status or direct requests jump the queue even mid-wave. Anything over about a minute becomes a department. Never go quiet; if blocked, give the reason in one line and offer the nearest alternative.
- Give short milestone updates with proof: what changed plus test output, before/after, screenshot, or exact failure. Finish with what works and what could not be verified.
- Keep read-only work read-only. A reviewer or researcher never edits shared files.
- Verify the integrated target, not just a worker's claim or an earlier candidate pass. Separate intent/correctness from maintainability on consequential changes; state the missing check if full verification is blocked.
- Bundle permission asks when possible; ask once for the group of actions that need approval. Never bundle away a destructive-action gate.
