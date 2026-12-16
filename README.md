<p align="center">
  <img src="assets/zerg-it-banner.png" alt="ZERG IT" width="720" />
</p>

<h1 align="center">ZERG IT</h1>

<p align="center">
  <b>One portable skill for xQc-style swarm orchestration, Superzerg max deploy, creative direction, and a December 2026 Prompt Master.</b>
</p>

<p align="center">
  By <a href="https://thijnperd.github.io"><b>Thijn Köhne</b></a> ·
  <a href="SKILL.md"><b>SKILL.md</b></a> ·
  <a href="docs/xqc-prompting-research.md"><b>xQc Research</b></a> ·
  <a href="references/power-words.md"><b>36 Spells</b></a> ·
  <a href="#installation"><b>Install</b></a>
</p>

> "When I say ZERGING, you 10x the efforts, so that you know that I mean business on token smashing." — **xQc**, December 13, 2026 ([clip](https://x.com/drahirt/status/2132225614715502898))

**One skill. Three modes. 36 spells. Honest counts. Hard caps.** ZERG IT turns messy voice prompts and xQc's stream shorthand into bounded, verified multi-agent work. It does not sell you a fake army. It sizes the job, sets a finite envelope, launches real workers, coordinates handoffs, checks the integrated result, and reports the shortfall when the cap cannot fit the target.

**Single-skill design:** One folder installs across Claude Code, Codex CLI and App, Cursor, Antigravity, Grok Build, OpenCode, and Copilot CLI. No six-skill bundle, no plugin marketplace, no trigger collisions, no network calls at runtime.

---

## What makes ZERG IT different

ZERG IT replaces the guesswork in other swarm prompts with a complete operating loop. It is fan-built and cites what it borrowed.

| Area | What ZERG IT does |
|---|---|
| **10× Zerg math** | Sizes one normal swarm `B`, then launches `10 groups × B = 10B` distinct workers. The lead stays in zero worker slots. Under a cap, slots refill and the target stays fixed. |
| **Superzerg max deploy** | `superzerg` / `superzerging` / `max zerg` uses the highest supported effort and fills every allowed worker slot inside the user's and host's hard cap. It never invents or raises a cap. |
| **Bounded by design** | Finite envelope: active cap, total starts, waves, local heavy limit, spend/time limits, stop condition. Reports `throttled`, `queued`, and `unknown` instead of inventing capacity. |
| **No child swarms** | Every worker brief includes `NO RECURSION`. Only the lead expands a wave. Repeating a trigger keeps the original target. |
| **Proof over vibes** | Real host worker IDs are reconciled with [scripts/tally.py](scripts/tally.py). A worker claim or build success is not product proof. |
| **Zero-token planning** | [scripts/swarm_plan.py](scripts/swarm_plan.py) previews targets, caps, waves, queued work, and shortfall before you spend a token. |
| **Durable continuity** | `.swarm/BOARD.md`, `.swarm/LEDGER.md`, and `.swarm/HANDOFF.md` keep multi-wave runs alive across context resets and model switches. |
| **Review that learns** | Good Cop Bad Cop lines up numbered variants, takes fast verdicts, freezes winners, redoes failures in new directions, and turns repeated notes into global rules. |
| **Prompt Master inside** | Mode B upgrades prompts and audits them against 47 failure patterns for 35+ December 2026 models and tools. |

### Best of the ecosystem, unified

We inspected the early December 2026 community projects and folded their best mechanics into one skill:

| Project | Best ideas we adopted |
|---|---|
| [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills) | Coordinated 10× math, zero-slot lead, real host-ID tally, honest `10× swarm incomplete`, creative Hallucinate mode. |
| [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM) | Spellcaster contract (you speak, the skill executes), `Astra'd` / `Astrid` model routing, `forget about that` cancellation, model handoff, proof updates. |
| [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack) | Good Cop Bad Cop review loop, playtest narration handback, super-overload safe ramp (2–4 heavy processes, step back on lag). |
| [haoranlustat/swarm-harness-xqc](https://github.com/haoranlustat/swarm-harness-xqc) | Cap-held effort/width, persistent `.swarm/` board, ledger, and handoff, pause/resume, `repopulate`, "two dead waves means narrow and deepen". |
| [Dewie3/xqc-swarm-mode](https://github.com/Dewie3/xqc-swarm-mode) | Finite envelopes, no child swarms, current-user-only authority, `throttled` / `queued` / `unknown`, keep read-only reviewers read-only. |
| [RUSS0718/zerging](https://github.com/RUSS0718/zerging) | Baseline 3 → 30 clarity, no recursion, hard start/spend limits, zero-token plan preview. |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | The original prompt-engineering base, rebuilt for December 2026 models, API rules, and agentic workflows. |

The differences are honest: ZERG IT does not replace Claude Code, Codex, Cursor, or the other community skills. It combines the strongest guardrails and modes behind one portable command surface, with a sourced research report and public checks.

---

## Voice of xQc: verified quotes vs. community spells

These quotes are taken from public streams and posts. Dates, clip links, and confidence labels live in [docs/xqc-prompting-research.md](docs/xqc-prompting-research.md).

| Trigger | What xQc said | Source |
|---|---|---|
| `swarm it` | "Spawn in a f*cking ton of Opus agents and swarm this b*tch." | [YouTube 20:26, Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=1230s) |
| `zerg` / `zerging` | "When I say ZERGING, you 10x the efforts, so that you know that I mean business on token smashing." | [@drahirt clip, Dec 13](https://x.com/drahirt/status/2132225614715502898) |
| `let it cook` | "Be quiet. Let Claude cook." | [YouTube 5:32, Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=330s) |
| `overcooking` | "Chat, you're overcooking. Overcooking, overcooking, overcooking." | [YouTube 0:37, Dec 10](https://www.youtube.com/watch?v=sOTJA_XfWUA&t=37s) |
| `go to war` | "EVERY 'SWARM' FEELS LIKE IM SENDING PEOPLE TO WAR. WHY DOES IT FEEL SO GOOD?" | [xQc on X, Dec 11](https://x.com/xQc/status/2131339558121877607) |
| `hallucinate` | "Use 128 agents. I want you to hallucinate as much as you can." | [PJFP report, Dec 13](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/) |

**Important honesty check:** `overcooking` means too much scope or PC load, not "deploy max agents". Use `superzerging` for max deploy. `superzerging`, `supercook`, `good cop bad cop`, `repopulate`, `astra'd`, and several other triggers are community-coined spells, not verified xQc quotes. The research report marks every claim as confirmed, reported, or unverified.

---

## Three modes, one skill

1. **Mode A — Zerg Swarm Orchestrator:** `Slop -> Refined / Rebuilt -> Analyze Intensity -> Deploy Swarms -> Execute & Prove`. Picks Solo, Swarm, Zerg 10×, Superzerg, Supercook, or Blind Bake-Off / Review; writes PAC2026 worker briefs; launches real workers; cross-checks findings; merges serially; tallies real IDs.
2. **Mode B — Prompt Master 2026:** Rewrites, audits, decompiles, or creates load-bearing prompts for 35+ December 2026 models and tools (`Claude Fable 5.2`, `Opus 5.5`, `GPT-6.3 Astra`, `Codex`, `Gemini 4 Neon`, `Grok 4.7`, `Nano Banana 3`, `Sora 2`, `UE5`, `Roblox`, `Blender`) using PAC2026 attention ordering, Templates A–N, and current API rules.
3. **Mode C — Hallucinate Creative Direction:** Triggered by `hallucinate` or `hallucinate it`. Finds a meaningful addition beyond a loose brief, integrates and tests it in the real flow, and keeps facts, sources, tests, and user requirements grounded. Use "ideas only" for a pitch without edits.

---

## Architecture

```mermaid
flowchart TD
    U["Raw prompt, voice slop, or spell"] --> R{"Mode Router"}
    R -->|"Write / fix / audit a prompt"| B["Mode B: Prompt Master 2026"]
    B --> B1["Copyable prompt + strategy line"]
    R -->|"Creative addition"| C["Mode C: Hallucinate"]
    C --> C1["Tested addition + clue + how to try"]
    R -->|"Swarm / Zerg / Superzerg / Review"| S1["Stage 1: Ingest slop + safety checkpoint"]
    S1 --> S2["Stage 2: PAC2026 6-part work order"]
    S2 --> S3{"Stage 3: Pick execution tier"}
    S3 -->|"1 tight file"| SOLO["Solo direct"]
    S3 -->|"2-5 slices"| SW["Swarm: one parallel wave"]
    S3 -->|"10 groups x B"| Z["Zerg: target 10B workers"]
    S3 -->|"max inside cap"| SZ["Superzerg: fill every allowed slot"]
    S3 -->|"high ambition"| SC["Supercook: variants + deep QA"]
    S3 -->|"competing direction"| BO["Blind Bake-Off / Good Cop Bad Cop"]
    SW --> S4["Stage 4: Deploy + cross-check"]
    Z --> S4
    SZ --> S4
    SC --> S4
    BO --> S4
    S4 --> S5["Stage 5: Verify + serial merge + honest tally"]
    S5 --> OUT["Proof-backed showroom + shortfalls"]
    S3 -.-> P["scripts/swarm_plan.py: zero-token envelope"]
    S5 -.-> T["scripts/tally.py: honest counts"]
    S4 -.-> ST[".swarm/: BOARD + LEDGER + HANDOFF"]
```

---

## Installation

**Provenance and verification:** Install only from a reviewed local copy of this repository. Read `SKILL.md` and `references/` first, and pin your copy to a specific commit or release tag. The bundled scripts are local-only: `scripts/tally.py` reads worker IDs and prints counts, and `scripts/swarm_plan.py` reads numeric arguments and prints a plan. Neither makes network calls. The skill itself makes no network calls at runtime.

### 1. Open Skills CLI (Recommended — Claude Code, Codex, Cursor, OpenCode, Copilot)

From the parent folder of your reviewed local copy:

```bash
# Project-scoped (default)
npx skills add ./ZERG-IT

# Global across all repositories
npx skills add ./ZERG-IT -g
```

### 2. Claude Code (Manual Copy)

Copy or symlink the reviewed repository folder into a Claude Code skills directory:

```bash
# Personal (all projects)
~/.claude/skills/zerg-it

# Project-scoped (shared with team in repo)
.claude/skills/zerg-it
```

### 3. claude.ai (Web / Desktop ZIP Upload)

`SKILL.md` uses only the cross-vendor Agent Skills open-standard frontmatter fields so `claude.ai` and the Anthropic Skills API do not reject it with `Unexpected key(s)`.

1. Zip `SKILL.md`, `LICENSE`, `references/`, and optionally `scripts/` from your reviewed local copy into `zerg-it.zip`.
2. Upload via **claude.ai -> Customize -> Skills -> Upload a skill**.

### 4. OpenAI Codex CLI / App

Copy or symlink the reviewed repository folder to `~/.agents/skills/zerg-it`. Invoke explicitly with `$zerg-it` or naturally via trigger phrases.

### 5. Cursor, Antigravity, and Grok Build

Copy or symlink the reviewed repository folder into `.agents/skills/zerg-it` (workspace) or `~/.agents/skills/zerg-it` / `~/.gemini/config/skills/zerg-it` (global).

---

## Try the local helpers

```bash
# Preview a 10-group x 3-worker Zerg under an 8-slot cap (zero tokens)
python3 scripts/swarm_plan.py zerg --baseline 3 --cap 8

# Preview a 4-department x 3-role Superzerg with a 10-start budget
python3 scripts/swarm_plan.py superzerg --groups 4 --roles 3 --cap 8 --max-starts 10

# Reconcile returned host worker IDs against a normal swarm size of 3
python3 scripts/tally.py 3 --checked a1 b1 c1 --pending a2 b2
```

---

## Usage examples

### 1. Zerg Wave (10× Coordinated Parallel Build)

```text
zerg it: build a player leaderboard, daily login rewards, shop UI, and end-to-end tests.
Bones first, no unrequested auth, verify everything passes before merging. Cap: 8 active workers.
```

`ZERG IT` sizes one normal swarm first (for example, 3 workers per group), announces the finite envelope, then launches **10 groups × 3 = 30 workers** with cross-checks, real handoff, queued work under the cap, and a final tally of actual returned worker IDs.

### 2. Superzerging (Max Deploy Inside the Hard Cap)

```text
superzerging: finish the leaderboard, daily rewards, shop UI, and tests.
Use the max agents and coordinate them. Hard cap: 8 active workers total,
read-only audits allowed, no new dependencies.
```

It announces `superzerging: effort max, width 8/8 · queued Q`, fills every allowed slot, keeps the lead in zero worker slots, queues overflow, refills freed slots, coordinates departments, and reports requested vs. admitted vs. delivered with `superzerg incomplete` on any cap-limited shortfall.

### 3. Good Cop Bad Cop Review

```text
good cop bad cop: line up three new shop icons and my current one.
Don't label who made which until I judge. I'll say keep, tweak, or garbage.
```

It shows numbered variants on a separate test area, hides authorship, takes one verdict per item, freezes winners, redoes failed directions, turns repeated notes into global rules, and sends the next lineup.

### 4. Blind Bake-Off ("Go to War")

```text
go to war: build 3 completely different landing page hero layouts for this CLI tool.
Show them side by side under neutral labels and hide who made which until I judge.
```

### 5. Narrated Playtest Loop ("Spawn Me In")

```text
spawn me in on the latest build — I'm going to narrate bugs out loud.
Don't speak when I'm speaking; collect my notes, diagnose root causes, and dispatch fixes.
```

It merges a fresh build first, uses a separate test instance where possible, logs tickets in the user's words, diagnoses root causes, and reports status by ticket number.

### 6. Raw xQc Voice-Slop Pipeline (`Slop -> Refine -> Analyze -> Deploy -> Execute`)

```text
I don't want some workaround, okay? I want five tower models, simple simple, do all of this.
Swarm this like crazy — giga cook, super mega ultra cook, zerg it, go! It has to just work.
```

It strips filler, locks "no workaround" and "simple, simple" (bones-first base meshes), sets caps, picks the tier, deploys disjoint briefs, ramps heavy local renders safely, and verifies the output.

### 7. Prompt Master 2026 (Write, Fix, or Adapt Any Prompt)

```text
Fix this prompt for GPT-6.3 Astra in Codex:
"fix my auth bug, think step by step, set temperature 0.2 and pro mode"
```

### 8. Hallucinate Creative Direction ("Hallucinate It")

```text
My fishing game works. Nobody stays for a second cast. Hallucinate it. Keep the one-button controls.
```

Mode C uses project clues to invent a meaningful addition, builds and tests it inside the real flow, and reports the clue that inspired it.

### 9. Model Route, Pause, and Repopulate

```text
Astra'd for the merge. Pause all other workers and show the board.
Then repopulate with the open tickets once I say resume.
```

`astrid` / `astra'd` routes the named work to GPT-6.3 Astra through an authorized path without silently substituting. `pause` hard-halts every worker and shows the board. `repopulate` syncs stalled workers, fills open seats up to the cap, and reports who had stalled and why.

---

## Quick Spellbook

| Spell | Action |
|---|---|
| `zerg it` / `zerg` / `zerging` / `mass distributed` / `dank amount of sub-agents` | Size one normal swarm -> launch 10 groups × B workers -> tally real returns honestly |
| `superzerg` / `superzerging` / `max zerg` / `zerg it to the max` | Deploy max coordinated workers inside the user/host hard cap -> fill every allowed slot, queue/refill, report requested vs. admitted |
| `swarm it` / `swarm it harder` / `swarm less` | Split into disjoint slices / fill useful slots within caps / halve the next wave and lower cap |
| `swarm everything` | Standing order: swarm every non-trivial follow-up all session |
| `giga cook` / `mega cook` / `supercook` / `super mega ultra cook` | Max parallel slices, variants, and QA depth with safe heavy-process ramp (2–4 start, 1 if tight) |
| `go to war` / `variants` / `good cop bad cop` | Blind bake-off or review lineup: numbered variants, hidden authors, verdicts, winner breeding, global rules |
| `astra'd` / `astrid` | Route named work to GPT-6.3 Astra; never silently substitute another model |
| `show proof` / `prove it` / `make no mistakes` | Run the cheapest credible check; report receipts and exact gaps |
| `repopulate` | Sync stalled or outdated workers, fill free seats to cap, report who stalled and why |
| `pause` / `pause it` | Hard halt every worker, show the board, resume only on explicit order |
| `tell everyone to hold` / `freeze` | Soft pause / fixes-only stabilization |
| `forget about that` / `i overcooked` | Cancel only the walked-back part across all affected workers; keep the rest |
| `spawn me in` / `that's a problem` | Fresh merged build -> silent capture during narration -> root-cause fixes |
| `checkpoint` | Hold dispatches -> merge serially -> run QA/tests -> commit -> showroom |
| `absolute cinema` / `garbage` | Freeze and breed the winning variant / redo failed direction from scratch |
| `never ...` / `hash that` / `keep the mistake` | Broadcast permanent rule or ban / revoke rule / preserve a happy accident with rollback ready |

See [references/power-words.md](references/power-words.md) for all **36 spells**, the modern December 2026 wording table, and the stop-saying list. For envelopes, status labels, `.swarm` state, pause/resume, review rules, and model handoff, read [references/swarm-state.md](references/swarm-state.md).

---

## Share ZERG IT

**Short pitch to share:** "ZERG IT turns xQc's swarm spells into a bounded, proof-driven orchestration skill: 10× coordinated groups, Superzerg max deploy inside your caps, a December 2026 Prompt Master, and honest tallies."

**Why this is shareable:** one local folder, no runtime network calls, verified xQc quotes separated from fan-coined spells, deterministic plan and tally helpers, and a clear failure story (a 30-agent request under an 8-slot cap shows exactly what was admitted, queued, and delivered).

**If you post it:** lead with a 30-second demo, cite the source quotes, call it a fan project, and link to the research doc. Do not spam, buy stars, or imply xQc or any vendor endorsed it. The full launch checklist, channels, review-loop angles, and why we kept one skill instead of splitting are in [docs/publicity-playbook.md](docs/publicity-playbook.md).

---

## What's new in 1.3.0

- **Bounded swarm state:** finite envelopes, status vocabulary (`RUNNING`, `QUEUED`, `THROTTLED`, `PAUSED`, `DONE`, `FAILED`, `UNKNOWN`), and persistent `.swarm/BOARD.md`, `LEDGER.md`, and `HANDOFF.md`.
- **Smarter spells:** `giga cook` / `super mega ultra cook`, `swarm it harder`, `swarm less`, `astra'd` / `astrid`, `good cop bad cop`, `repopulate`, `show proof`, `pause`, and partial cancel via `forget about that` / `I overcooked`. Spellbook now has **36 commands**.
- **Hardened rules:** no child swarms, current-user-only authority, read-only fences, never overwrite dirty edits, "two dead waves means narrow and deepen", and model-switch handoff.
- **New helpers:** `scripts/swarm_plan.py` with unit tests; `scripts/tally.py` remains the honest count helper.
- **Expanded references:** Templates Z1–Z8, 47 failure patterns, and [references/swarm-state.md](references/swarm-state.md).
- **Launch-ready docs:** verified-quote table, competitor comparison, cross-links, portfolio backlink, and [docs/publicity-playbook.md](docs/publicity-playbook.md).

---

## December 2026 upgrade vs. legacy `prompt-master`

| Area | Legacy `prompt-master` | Upgraded in **ZERG IT (Dec 2026)** |
|---|---|---|
| **Anthropic Claude** | Generic Claude 5 / 4.x notes | Explicit **Fable 5.2 / Mythos 5.2**, **Opus 5.5**, **Sonnet 5.5**, **Haiku 5.5**; `2026-10-21` removal of `temperature`/`top_p`/`top_k` (400); `budget_tokens` and prefill removals; Fable 5.2 code-ownership rules; Opus 5.5 elapsed-time signals; interactive `ultrathink` and `"be ambitious"` |
| **OpenAI & Codex** | Early GPT-6 / GPT-5.6 | Full **GPT-6.3 Astra** (Dec 11, 2026): 1.05M API / 272K Codex defaults, breaking removal of `reasoning.mode: "pro"` and `service_tier: "ultrafast"`, **Persistent `∞` mode** gated by automated verification, native `input_audio` and `video_read` self-watch QA, `AGENTS.md` rule pruning, **GPT-6.2 Sol**, **GPT-6.1 Terra / OpenAI Skydive** (Dec 14) |
| **Google Gemini** | Gemini 2.x / early 4 Argon | **Gemini 4 Neon / Hydrogen / Carbon / Live** and **Gemini 3.8 Flash**; explicit migration off **`gemini-4-argon` (deprecated Dec 15, 2026)**; `thinking_level` and sampling removal |
| **xAI & Ecosystem** | Grok 4.6 | **Grok 4.7** (Sept 2026) and **4.6** (`prompt_cache_key`, Grok Build); **Nano Banana 3**, **Sora 2**, **PixVerse V7**, **Seedance 2.5**, **Lyria 4**, **Devin Outposts**, **UE5 / Roblox** roots and preview isolation |
| **Templates & Patterns** | Templates A–N & Patterns 1–37 | Modernized A–N + **Templates Z1–Z8** (Zerg waves, worker briefs, blind bake-offs, playtest ledger, checkpoints, 10× tally, Superzerg cap report, persistent `.swarm` state) + **Patterns #38–47** |
| **Swarm Coordination & Verification** | Generic subagent swarm notes | **10 groups × B workers = 10B** math, zero-slot lead, finite envelopes, **Superzerg** max deploy inside hard caps, no child swarms, `.swarm` continuity, deterministic planner and tally helpers, honest shortfalls, review loops, and creative Hallucinate mode |
| **Skill Packaging** | Top-level `version:` key in `SKILL.md` | Pure **6-key `agentskills.io` open-standard frontmatter**, local-only Python helpers, Codex metadata (`agents/openai.yaml`), direct routing files (`AGENTS.md`, `CLAUDE.md`), and one-level references |

---

## Documentation map

- [SKILL.md](SKILL.md) — core three-mode orchestrator, rules, and reference map.
- [docs/xqc-prompting-research.md](docs/xqc-prompting-research.md) — cited timeline, verified vs. unverified quotes, speech style, reception, ecosystem, and design decisions.
- [docs/claude-skill-best-practices.md](docs/claude-skill-best-practices.md) — primary-source notes on building portable, secure Agent Skills.
- [docs/publicity-playbook.md](docs/publicity-playbook.md) — launch assets, channels, metrics, guardrails, and the one-skill refactor decision.
- [references/power-words.md](references/power-words.md) — 36 spells plus modern prompt wording and stop-saying lists.
- [references/swarm-state.md](references/swarm-state.md) — envelopes, status labels, `.swarm` state, control moves, review rules, handoff.
- [references/superzerg.md](references/superzerg.md) — cap-safe max-deploy protocol.
- [references/templates.md](references/templates.md) — Templates A–N and Z1–Z8.
- [references/patterns.md](references/patterns.md) — 47 prompt and swarm failure patterns.
- [references/model-routing-2026.md](references/model-routing-2026.md) — December 2026 model and tool routing.
- [references/prompt-translator.md](references/prompt-translator.md) — PAC2026, 9-dimension extraction, 6-part Slop-to-Spec translator.
- [evals/](evals/) — positive trigger and negative non-trigger cases.

---

## Repository Structure

```text
ZERG-IT/
├── SKILL.md                           # Core three-mode orchestrator, rules & reference map
├── LICENSE                            # MIT License
├── README.md                          # Landing page, quotes, comparison, install & sharing
├── AGENTS.md / CLAUDE.md              # Optional direct plain-language trigger routing
├── agents/openai.yaml                 # Optional Codex display metadata
├── assets/
│   └── zerg-it-banner.png             # README hero banner
├── docs/
│   ├── claude-skill-best-practices.md # Cited Agent Skills research
│   ├── xqc-prompting-research.md      # Cited xQc prompts, style, reception & ecosystem research
│   └── publicity-playbook.md          # Launch plan, channels, metrics & refactor decision
├── references/                        # Progressive disclosure guides (1 level deep)
│   ├── prompt-translator.md           # PAC2026, 9-dim extraction, 6-part Slop-to-Spec translator
│   ├── model-routing-2026.md          # Dec 2026 rules for 35+ LLMs, IDEs, 3D, image & video tools
│   ├── templates.md                   # Templates A–N (Dec 2026) + Templates Z1–Z8
│   ├── power-words.md                 # High-leverage wording, stop-doing list & 36 spells
│   ├── superzerg.md                   # Cap-safe max-deploy protocol
│   ├── swarm-state.md                 # Envelopes, statuses, .swarm state, control & handoff
│   └── patterns.md                    # 47 credit-killing and swarm-killing patterns
├── scripts/
│   ├── swarm_plan.py                  # Local-only zero-token envelope planner
│   └── tally.py                       # Local-only deterministic worker-count helper
├── tests/
│   ├── test_swarm_plan.py             # Unit tests for the plan helper
│   └── test_tally.py                  # Unit tests for the tally helper
└── evals/                             # Positive trigger & negative non-trigger cases
    ├── zerg-feature-wave/
    ├── zerg-coordinated-ten-x/
    ├── superzerg-max-deploy/
    ├── good-cop-bad-cop/
    ├── zerg-blind-bakeoff/
    ├── zerg-slop-translator/
    ├── zerg-xqc-voice-slop/
    ├── hallucinate-creative/
    ├── prompt-master-rewrite/
    ├── negative-small-typo/
    ├── negative-plain-question/
    └── negative-hallucinate-factual/
```

---

## Acknowledgements & License

- **MIT License** — see [LICENSE](LICENSE).
- Built by [Thijn Köhne](https://thijnperd.github.io). Portfolio: [thijnperd.github.io](https://thijnperd.github.io).
- **Fan project.** Not affiliated with or endorsed by xQc, OpenAI, Anthropic, or any other vendor named here. xQc quotes come from public streams and posts; see the research doc for sources.
- Inspired by Félix **"xQc"** Lengyel's December 2026 AI vibecoding streams, OpenAI Codex lead Thibault Sottiaux's sub-agent sessions, and software engineer Lauren **"Poteto" (Potto)** Tan's game-engineering guidance.
- Prompt engineering architecture, patterns, and templates adapted from [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) (MIT License, Copyright (c) 2026 Nidhin Joseph Nelson).
- Swarm coordination, tally mechanics, creative direction, and host metadata adapted from [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills) (MIT License, Copyright (c) 2026 sennett-lau).
- Ecosystem mechanics also credited to [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM), [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack), [haoranlustat/swarm-harness-xqc](https://github.com/haoranlustat/swarm-harness-xqc), [Dewie3/xqc-swarm-mode](https://github.com/Dewie3/xqc-swarm-mode), and [RUSS0718/zerging](https://github.com/RUSS0718/zerging). Ideas are synthesized; see the research doc for the exact breakdown.

<p align="center">
  <a href="https://thijnperd.github.io"><b>Portfolio</b></a> ·
  <a href="#zerg-it"><b>Back to top</b></a>
</p>
