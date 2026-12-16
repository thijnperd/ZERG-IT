<p align="center">
  <img src="assets/zerg-it-banner.png" alt="ZERG IT" width="720" />
</p>

# ZERG IT

**A single-skill December 2026 engine uniting xQc's 10x parallel AI sub-agent swarming with an upgraded December 2026 Prompt Master translator.**

> *"Swarm is cool, it's like some cool buzzword people use these days, these people are living in the past... When I say 'Zerg it', it means you are doing swarming times 10, so that you know that I mean business on token smashing."*
> — **xQc**, December 13, 2026

Instead of shipping six fragmented skills or multiplying ambiguous prompts across dozens of colliding workers, **ZERG IT** puts three tightly coupled modes inside one portable `SKILL.md`:

1. **Mode A — Zerg Swarm Orchestrator:** Translates raw voice or text intent into bounded worker contracts, sizes one normal swarm, scales it to **10 coordinated groups × normal swarm size**, supports a **Superzerg max-deploy tier** inside the user's and host's hard caps, fans out across parallel sub-agents or Git worktrees, runs blind head-to-head bake-offs (`"go to war"`), captures narrated playtests silently (`"spawn me in"`), tallies actual returned worker IDs, and merges serially behind real verification proof.
2. **Mode B — Prompt Master 2026:** Rewrites, audits, decompiles, or creates load-bearing prompts for 35+ December 2026 models and tools (`Claude Fable 5.2`, `Opus 5.5`, `GPT-6.3 Astra`, `Codex`, `Gemini 4 Neon`, `Grok 4.7`, `Nano Banana 3`, `Sora 2`, `UE5`, `Roblox`, `Blender`) using PAC2026 attention architecture and modern non-deprecated API rules.
3. **Mode C — Hallucinate Creative Direction:** Triggered by `hallucinate` or `hallucinate it`. Invents a meaningful addition beyond a loose brief, integrates and tests it in the real flow, and keeps facts, sources, tests, and user requirements grounded in evidence.

---

## Origin Story: StarCraft to "Rage Coding" (December 8–16, 2026)

- **StarCraft Roots:** In *StarCraft*, the Zerg overwhelm opponents with relentless waves of cheap, fast, specialized units rather than waiting on a single heavy unit.
- **December 8, 2026 ("Rage Coding"):** With zero prior coding or Git experience, streamer Félix **"xQc"** Lengyel began building games in Roblox (*Rot Run*) and Unreal Engine 5 live on stream by talking into a microphone at Claude Code and OpenAI Codex.
- **Engineering Discipline Meets Stream Chaos:** OpenAI Codex lead **Thibault Sottiaux (Tibo)** walked xQc through a **128-subagent + Persistent-mode setup** (`"don't try this at home"`), while software engineer **Lauren "Poteto" (Potto) Tan** introduced core game-dev guardrails: lock core gameplay before visual polish (paraphrased by the community as *"bones first"*), and use exact technical vocabulary (`"global illumination"`) instead of loose vibes.
- **December 13, 2026 ("Zerg it"):** Deciding `"swarm"` was already yesterday's buzzword, xQc coined **`"Zerg it"`** — swarming times 10, maximum parallelism, blind bake-offs between competing runs, and *"token smashing"* speed.
- **Why Zerging Needs a Translator:** Throwing 128 agents at `"I want a New York rat"` just produces 128 chubby pet mice editing the same file at once. **ZERG IT** solves both failure modes: it runs **Slop-to-Spec Translation** before Wave 1, enforces **1 owner per file / Git worktrees**, ramps heavy local processes safely (2–4 start), and merges serially behind verified proof.

---

## Architecture

```mermaid
flowchart LR
    U["1. Raw Prompt or Voice Slop"] --> G["Mode Router (SKILL.md)"]
    G -->|"Prompt Writing or Audit"| PM["Mode B: Prompt Master 2026"]
    PM --> OUT1["1 Copyable Block + Strategy Note"]
    G -->|"Creative Direction"| HC["Mode C: Hallucinate Creative Direction"]
    HC --> OUT2["One Tested Addition + Clue + How to Try"]
    G -->|"Zerg Swarm or Bake-Off"| S1["Stage 1: Ingest Slop + Survive First"]
    S1 --> S2["Stage 2: Refine & Rebuild (6-Part Spec)"]
    S2 --> S3["Stage 3: Analyze Intensity (Solo / Swarm / Zerg / Superzerg / Supercook / Bake-Off)"]
    S3 -->|"Parallel Wave (PAC2026 Briefs)"| S4["Stage 4: Deploy Disjoint Swarms"]
    S4 --> S5["Stage 5: Execute, Serial Merge & Proof"]
```

---

## Installation

**Provenance and verification:** Install only from a reviewed local copy of this repository. Read `SKILL.md` and `references/` first, and pin your copy to a specific commit or release tag. The only bundled script is the local-only tally helper `scripts/tally.py`, which reads command-line worker IDs and prints counts; it makes no network calls. The skill itself makes no network calls at runtime.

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

`SKILL.md` strictly uses the **6 cross-vendor Agent Skills open-standard frontmatter fields** so `claude.ai` and the Anthropic Skills API never reject it with `Unexpected key(s)`.

1. Zip `SKILL.md`, `LICENSE`, `references/`, and optionally `scripts/` from your reviewed local copy into `zerg-it.zip`.
2. Upload via **claude.ai -> Customize -> Skills -> Upload a skill**.

### 4. OpenAI Codex CLI / App

Copy or symlink the reviewed repository folder to `~/.agents/skills/zerg-it`.
Invoke explicitly with `$zerg-it` or naturally via trigger phrases.

### 5. Cursor, Antigravity, and Grok Build

Copy or symlink the reviewed repository folder into `.agents/skills/zerg-it` (workspace) or `~/.agents/skills/zerg-it` / `~/.gemini/config/skills/zerg-it` (global).

---

## Usage Examples

### 1. Zerg Wave (10x Coordinated Parallel Feature Build)

```text
zerg it: build a player leaderboard, daily login rewards, shop UI, and end-to-end tests.
Bones first, no unrequested auth, verify everything passes before merging.
```

`ZERG IT` sizes one normal swarm first (for example, 3 workers per group), then launches **10 groups × 3 = 30 workers** with cross-checks, real handoffs, and a final tally of actual returned worker IDs.

### 2. Blind Bake-Off ("Go to War")

```text
go to war: build 3 completely different landing page hero layouts for this CLI tool.
Show them side by side under neutral labels and hide who made which until I judge.
```

### 3. Narrated Playtest Loop ("Spawn Me In")

```text
spawn me in on the latest build — I'm going to narrate bugs out loud.
Don't speak when I'm speaking; collect my notes, diagnose root causes, and dispatch fixes.
```

### 4. Raw xQc Voice-Slop Pipeline (`Slop -> Refine -> Analyze -> Deploy -> Execute`)

```text
I don't want some workaround, okay? I want five tower models, simple simple, do all of this.
Swarm this like crazy—200 agents, a dank amount of sub-agents, offload to Claude, to Opus,
mass distributed it, zerg it, go! It has to just work.
```

`ZERG IT` strips filler, locks `"no workaround"` + `"simple, simple"` (bones-first base meshes), analyzes intensity (routes to **Zerg** with 5 isolated asset slices + safe 2–4 local render ramp + cross-model offload), deploys disjoint worker briefs, and executes to verified scale renders.

### 5. Prompt Master 2026 Mode (Write, Fix, or Adapt Any Prompt)

```text
Fix this prompt for GPT-6.3 Astra in Codex:
"fix my auth bug, think step by step, set temperature 0.2 and pro mode"
```

### 6. Hallucinate Creative Direction ("Hallucinate It")

```text
My fishing game works. Nobody stays for a second cast. Hallucinate it. Keep the one-button controls.
```

`ZERG IT` Mode C uses project clues to invent a meaningful addition, builds and tests it inside the real flow, and reports the clue that inspired it. Facts, sources, and your requirements stay grounded. Use "ideas only" for a pitch without edits.

### 7. Superzerging (Max Deploy Within the Hard Cap)

```text
superzerging: finish the leaderboard, daily rewards, shop UI, and tests.
Use the max agents and coordinate them. Hard cap: 8 active workers total,
read-only audits allowed, no new dependencies.
```

`ZERG IT` reads the explicit cap and host limits first, announces `superzerging: effort max, width 8/8 · queued Q`, fills every allowed worker slot at the highest supported effort, keeps the lead in zero worker slots, queues overflow, refills freed slots, and coordinates departments with cross-checks. It never raises or invents a cap, keeps heavy local processes separately ramped, and reports requested vs. admitted vs. delivered (using `superzerg incomplete` if cap-limited). `overcooking` stays a scope-bloat warning and does not trigger max deploy.

### Quick Spellbook

| Spell | Action |
|---|---|
| `zerg it` / `zerg` / `zerging` / `mass distributed` / `dank amount of sub-agents` | Size one normal swarm -> launch 10 groups × B workers -> tally actual returns honestly |
| `superzerg` / `superzerging` / `max zerg` / `zerg it to the max` | Deploy the max coordinated workers inside the user/host hard cap -> fill every allowed slot, queue/refill, report requested vs. admitted |
| `swarm it` | Split into disjoint slices (1 owner per file) -> launch parallel wave |
| `hallucinate` / `hallucinate it` | Invent a meaningful addition, keep evidence grounded, integrate and test it |
| `swarm everything` | Standing order: swarm every non-trivial follow-up all session |
| `go to war` / `variants` | Run blind bake-off (`Variant A..N`), hide authors until roll-call verdict |
| `supercook` / `mega cook` / `token smashing` | Max parallel slices, variants, & QA depth with safe heavy-process ramp (2–4 start) |
| `no workarounds` / `it has to just work` | Lock zero-stub root implementation; forbid silent hacks or mocks |
| `spawn me in` / `that's a problem` | Verify latest build -> silent capture during narration -> immediate root-cause fix |
| `checkpoint` | Hold dispatches -> merge serially -> run QA/tests -> commit -> showroom |
| `tell everyone to hold` / `freeze` | Soft pause active workers / lock new features (fixes only) |
| `absolute cinema` / `garbage` | Freeze & breed winning variant / discard failed direction completely |
| `never ...` / `hash that` | Broadcast permanent rule to all teams / revoke prior rule |

See [references/power-words.md](references/power-words.md) for all 30 stream spells and modern December 2026 prompt phrasing.

---

## What's Updated for December 2026 (vs. `nidhinjs/prompt-master`)

| Area | Legacy `prompt-master` | Upgraded in **ZERG IT (Dec 2026)** |
|---|---|---|
| **Anthropic Claude** | Generic Claude 5 / 4.x notes | Explicit **Fable 5.2 / Mythos 5.2**, **Opus 5.5**, **Sonnet 5.5**, **Haiku 5.5**; `2026-10-21` removal of `temperature`/`top_p`/`top_k` (400); `budget_tokens` & prefill removals; Fable 5.2 code-ownership & prefix-integrity rules; Opus 5.5 elapsed-time signals; interactive `ultrathink` & `"be ambitious"` |
| **OpenAI & Codex** | Early GPT-6 / GPT-5.6 | Full **GPT-6.3 Astra** (Dec 11, 2026): 1.05M API / 272K Codex defaults, breaking removal of `reasoning.mode: "pro"` and `service_tier: "ultrafast"`, **Persistent `∞` mode** gated by automated verification, native `input_audio` & `video_read` self-watch QA, `AGENTS.md` rule pruning, **GPT-6.2 Sol**, **GPT-6.1 Terra / OpenAI Skydive** (Dec 14) |
| **Google Gemini** | Gemini 2.x / early 4 Argon | **Gemini 4 Neon / Hydrogen / Carbon / Live** & **Gemini 3.8 Flash**; explicit migration off **`gemini-4-argon` (deprecated Dec 15, 2026)**; `thinking_level` & sampling removal |
| **xAI & Ecosystem** | Grok 4.6 | **Grok 4.7** (Sept 2026) & **4.6** (`prompt_cache_key`, Grok Build); **Nano Banana 3**, **Sora 2**, **PixVerse V7**, **Seedance 2.5**, **Lyria 4**, **Devin Outposts**, **UE5 / Roblox** roots & preview isolation |
| **Templates & Patterns** | Templates A–N & Patterns 1–37 | Modernized A–N + **Template Z1–Z7** (Zerg Waves, Worker Briefs, Blind Bake-Offs, Playtest Ledger, Checkpoints, 10× Tally, Superzerg Cap Report) + **Patterns #38–42** (file collisions, 128-agent meltdown, slop multiplication, phantom progress, panic deletes) |
| **Swarm Coordination & Verification** | Generic subagent swarm notes | Explicit **10 groups × B workers = 10B distinct workers** math, lead in zero slots, cross-checked handoffs, deterministic `scripts/tally.py` counts, honest `10× swarm incomplete` reporting, **Superzerging** max deploy inside hard caps with admitted-vs-requested reporting, and **Hallucinate** creative direction |
| **Skill Packaging** | Top-level `version:` key in `SKILL.md` | Pure **6-key `agentskills.io` open-standard frontmatter** (`name`, `description`, `license`, `compatibility`, `metadata`), optional local-only Python tally helper, Codex metadata (`agents/openai.yaml`), and direct routing files (`AGENTS.md`, `CLAUDE.md`) |

---

## Repository Structure

```text
ZERG-IT/
├── SKILL.md                          # Core three-mode orchestrator, creative direction & Prompt Master
├── LICENSE                           # MIT License (with nidhinjs/prompt-master and xqc-skills attribution)
├── README.md                         # Documentation & local-only installation guide
├── AGENTS.md / CLAUDE.md             # Optional direct plain-language trigger routing
├── agents/openai.yaml                # Optional Codex display metadata
├── assets/
│   └── zerg-it-banner.png            # README hero banner
├── docs/
│   ├── claude-skill-best-practices.md # Cited research used for this update
│   └── xqc-prompting-research.md      # Cited xQc prompts, speech style, reception & ecosystem research
├── references/                       # Progressive disclosure guides (1 level deep)
│   ├── prompt-translator.md          # PAC2026, 9-dim extraction, 6-part Slop-to-Spec translator
│   ├── model-routing-2026.md         # Dec 2026 rules for 35+ LLMs, IDEs, 3D, image & video tools
│   ├── templates.md                  # Templates A–N (Dec 2026) + Template Z1–Z7
│   ├── power-words.md                # High-leverage Dec 2026 wording, stop-doing list & 30 spells
│   ├── superzerg.md                  # Cap-safe max-deploy protocol for superzerg/superzerging
│   └── patterns.md                   # 42 credit-killing and swarm-killing patterns
├── scripts/
│   └── tally.py                      # Local-only deterministic worker-count helper
├── tests/
│   └── test_tally.py                 # Unit tests for the tally helper
└── evals/                            # Positive trigger & negative non-trigger test cases
    ├── zerg-feature-wave/
    ├── zerg-coordinated-ten-x/
    ├── superzerg-max-deploy/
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
- Inspired by Félix **"xQc"** Lengyel's December 2026 AI vibecoding streams, OpenAI Codex lead Thibault Sottiaux's sub-agent swarming sessions, and software engineer Lauren **"Poteto" (Potto)** Tan's game-engineering guidance.
- Cited research on xQc's prompt corpus, speaking style, reception, community skills, and the Superzerging design is in [docs/xqc-prompting-research.md](docs/xqc-prompting-research.md).
- Incorporates and upgrades prompt engineering architecture, diagnostic patterns, and templates adapted from [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) (MIT License, Copyright (c) 2026 Nidhin Joseph Nelson).
- Incorporates swarm coordination and tally mechanics, creative-direction workflow, and optional host metadata adapted from [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills) (MIT License, Copyright (c) 2026 sennett-lau).