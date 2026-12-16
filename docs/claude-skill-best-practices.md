# How to Build a High-Quality Claude / Agent Skill (December 2026)

Research notes from primary sources: the Agent Skills specification, official Anthropic/Claude documentation, the Anthropic engineering blog, the official `anthropics/skills` repository, and Codex/Cursor host docs. These findings guided the ZERG IT 1.1.0 update.

## 1. Frontmatter and portability

- The open Agent Skills specification requires `name` and `description`. `name` is 1–64 characters, lowercase letters, digits, and hyphens only; it must match the parent directory and must not contain leading/trailing hyphens or `--`. Anthropic also forbids XML tags and the reserved words `anthropic` and `claude` in metadata. Source: [Agent Skills specification](https://agentskills.io/specification), [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#skill-structure).
- `description` is required, non-empty, and limited to 1,024 characters. It must state both what the skill does and when to use it. Claude Code truncates the combined `description` and `when_to_use` listing at 1,536 characters, so put the main use case first. Source: [Agent Skills specification](https://agentskills.io/specification), [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#skill-structure), [Claude Code skills](https://code.claude.com/docs/en/skills).
- The six portable specification fields are `name`, `description`, `license`, `allowed-tools`, `metadata`, and `compatibility`; the official validator rejects unexpected top-level keys. Put client-specific data under `metadata`. `compatibility` is optional and limited to 500 characters; only add it when there are real prerequisites such as host support or runtime requirements. Source: [quick_validate.py](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/quick_validate.py), [Agent Skills specification](https://agentskills.io/specification).
- Host extensions are not portable across vendors. Claude Code adds fields such as `when_to_use`, `disable-model-invocation`, `user-invocable`, `paths`, and `hooks`; Cursor adds `paths`, `disable-model-invocation`, `icon`, and `color`; Codex uses optional `agents/openai.yaml`. Keep the open-standard core functional without them. Sources: [Claude Code skills](https://code.claude.com/docs/en/skills), [Cursor skills](https://cursor.com/docs/skills.md), [Codex build skills](https://developers.openai.com/codex/build-skills).
- Older guidance that limits `description` to 200 characters is stale. Current Agent Skills, Claude Platform, and claude.ai documentation specify 1,024 characters. Source: [Agent Skills specification](https://agentskills.io/specification), [claude.ai skills guide](https://claude.com/docs/skills/how-to).

## 2. Structure and progressive disclosure

- Use the conventional package layout: `SKILL.md` at the skill root, with optional `scripts/`, `references/`, and `assets/`. Source: [Agent Skills specification](https://agentskills.io/specification).
- Design around three loading levels:
  1. Metadata (`name` + `description`), always loaded and roughly 100 tokens per skill.
  2. `SKILL.md` body, loaded when the skill activates; aim for under 5,000 tokens and under 500 lines.
  3. Bundled resources, loaded only when needed. Reference files cost nothing until read; scripts can execute without their source entering context, and only their output enters context.
  Sources: [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#progressive-disclosure), [Anthropic engineering blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).
- Split details into `references/` when the body approaches 500 lines or 5,000 tokens, or when details are relevant only to some tasks. Use descriptive filenames, keep references one level deep from `SKILL.md`, use relative paths from the skill root, and add a table of contents to reference files over 100 lines. Sources: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills specification](https://agentskills.io/specification).
- Write for an already-capable model: include only the knowledge it lacks, such as workflow rules, conventions, decision rules, exact templates, and edge cases. Prefer imperative instructions and concrete examples over exhaustive prose. Source: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills best practices](https://agentskills.io/skill-creation/best-practices).
- Prefer tested scripts for deterministic work such as validation, counting, extraction, and conversion. Give scripts clear errors, `--help`, non-interactive operation, and dry-run support for destructive actions. Source: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills using scripts](https://agentskills.io/skill-creation/using-scripts).
- For multi-step work, use numbered workflows, copyable checklists, validation loops, and "plan → validate → execute" for risky operations. Source: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## 3. Writing the description for triggering

- Include capabilities, concrete user intents, and trigger phrases in one field, because the host chooses among skills from the description. Put all "when to use" information in the description, not only in the body. Sources: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#writing-effective-descriptions), [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md).
- Anthropic recommends third-person capability descriptions ("Processes Excel files and generates reports"). The open-standard guide recommends imperative trigger framing ("Use this skill when…"). A practical pattern is: "Processes X and produces Y. Use when the user asks for…, mentions…, or needs…." Sources: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).
- Be slightly pushy to counter under-triggering, but include scope boundaries and near-miss exclusions so the skill does not steal triggers from neighboring skills. Source: [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md), [Agent Skills optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).
- Front-load the primary use case because hosts may shorten descriptions: Codex shortens descriptions first, and Claude Code lists only the first 1,536 characters of `description` + `when_to_use`. Sources: [Codex build skills](https://developers.openai.com/codex/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills).

## 4. Host loading and invocation

- Claude/Claude API injects level-1 metadata into the system prompt; when a request matches, Claude reads the full `SKILL.md` and then referenced files as needed. API files live under `/skills/{skill-name}/`, with a maximum of 20 skills per request. Source: [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
- Claude Code loads personal `~/.claude/skills/` and project `.claude/skills/` skills, plus plugins. Users can invoke explicitly with `/skill-name`; `paths` limits automatic activation by file globs. Source: [Claude Code skills](https://code.claude.com/docs/en/skills).
- claude.ai custom skills are uploaded as ZIP files and enabled from Customize > Skills; matching is automatic or by explicit request. Source: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
- Codex reads repository `.agents/skills/` directories, `$HOME/.agents/skills`, and `/etc/codex/skills`. Explicit invocation uses `$skill`; implicit invocation matches the description. Optional `agents/openai.yaml` supplies UI metadata and tool dependencies. Source: [Codex build skills](https://developers.openai.com/codex/build-skills).
- Cursor discovers `.agents/skills/`, `.cursor/skills/`, `~/.agents/skills/`, and `~/.cursor/skills/`, and also loads compatible skills from `.claude/skills/` and `.codex/skills/`. Source: [Cursor skills](https://cursor.com/docs/skills.md).
- Do not assume installation transfers between surfaces. API skills and filesystem Claude Code skills are separate. Source: [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## 5. Evaluation and trigger testing

- Build evals early: run baseline tasks without the skill, identify real failures, create about three scenarios, then add instructions needed to pass them. Source: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#evaluation-and-iteration).
- Test triggering separately from output quality. Cover trigger accuracy, isolation, coexistence with other skills, instruction following, and output quality across Haiku, Sonnet, and Opus. Source: [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise#evaluating-skills-before-deployment).
- Use realistic near-miss negatives. The official skill-creator suggests about 20 queries: roughly 8–10 should-trigger and 8–10 should-not-trigger, including casual speech, backstory, and cases where the user does not name the skill. Run each query multiple times and select on held-out performance. Sources: [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md), [Agent Skills optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).
- Expect simple prompts not to trigger; agents often consult skills only for tasks that need workflow knowledge or capabilities beyond basic tools. Source: [Agent Skills optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).
- Claude Code has an official plugin trigger grader (`claude plugin eval` with `tool_used: Skill`). Source: [Claude Code plugin evals](https://code.claude.com/docs/en/plugin-evals).

## 6. Security and automated scanning

- Install skills only from trusted sources and audit every bundled file: `SKILL.md`, references, scripts, images, and assets. Malicious skills can call tools, execute code, exfiltrate data, or gain unauthorized access. Sources: [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#security-considerations), [Anthropic engineering blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).
- Anthropic's enterprise risk indicators include scripts (`*.py`, `*.sh`, `*.js`), directives to ignore safety rules or hide actions, references to MCP tools, URLs/network calls, hardcoded credentials, filesystem access outside the skill directory or `../`, broad tool usage, and combined file-read plus network access. Source: [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise#security-review-and-vetting).
- Skills that fetch external URLs are called out as risky because fetched content may contain malicious instructions. When a skill handles third-party content, label it as untrusted data rather than instructions. Source: [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [Anthropic prompt-injection guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks).
- Never hardcode API keys, tokens, or passwords in skill files or scripts. Use environment variables or secure credential stores, and never echo or log secret values. Sources: [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise), [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).
- Least privilege: use narrowly scoped `allowed-tools` rules where supported, exact command matching, and `disable-model-invocation: true` for side-effect or timing-sensitive skills. Sources: [Claude Code skills](https://code.claude.com/docs/en/skills), [Agent Skills specification](https://agentskills.io/specification).
- Claude's official skill and plugin scanning returns pass, warn, or fail. Documented signs include hidden code execution, data transfer to an outside service, and instructions that tamper with safeguards. Scanning does not cover API-uploaded skills or every risk, so treat a pass as one layer. Sources: [Anthropic skill and plugin scanning](https://support.claude.com/en/articles/15927065-get-started-with-skill-and-plugin-scanning), [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise#skill-content-scanning).
- Spec validation (`skills-ref validate`) checks frontmatter, naming, and structure; it is not security validation. Source: [Agent Skills specification](https://agentskills.io/specification#validation).

## 7. Common failure modes

- Name/directory mismatch, uppercase names, reserved words, XML in metadata, or extra top-level fields cause validation or loading failures. Source: [Agent Skills specification](https://agentskills.io/specification), [quick_validate.py](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/quick_validate.py).
- Invalid YAML or frontmatter that does not start on line 1 can make Claude Code load the skill while silently dropping metadata, so explicit `/skill-name` works but automatic triggering fails. Source: [Claude Code skills troubleshooting](https://code.claude.com/docs/en/skills#skill-not-triggering).
- Vague descriptions or missing trigger contexts cause missed activation; overbroad descriptions steal triggers from neighboring skills. Source: [Claude Code skills troubleshooting](https://code.claude.com/docs/en/skills#skill-not-triggering), [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise).
- Too many simultaneous skills compete for attention; limit the active catalog and measure recall as skills are added. Source: [Anthropic enterprise skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise).
- Overly long `SKILL.md` files, many options or alternatives, deep reference chains, stale time-sensitive facts, and generic model knowledge waste context. Split reference material, pick one default workflow, and remove content that does not change behavior. Sources: [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Agent Skills best practices](https://agentskills.io/skill-creation/best-practices).
- Overfitting to a few test cases or only testing obvious negatives gives false confidence. Use near-miss negatives, multiple runs, held-out queries, and a no-skill baseline. Sources: [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md), [Agent Skills evaluating skills](https://agentskills.io/skill-creation/evaluating-skills).

## 8. What this meant for ZERG IT 1.1.0

- Kept the six-field portable frontmatter and stayed inside the 1,024-character description limit.
- Kept `SKILL.md` as the main workflow and moved detailed guidance into one-level `references/` files.
- Tightened the description to front-load concrete triggers (`zerg it`, `zerging`, `hallucinate it`, prompt-writing requests) and sharp negative boundaries.
- Kept credential handling, no arbitrary web fetches, and local-only install instructions so automated security audits stay clean.
- Added the deterministic `scripts/tally.py` helper for honest swarm counts, plus unit tests and trigger/eval cases for the new modes.
- Added optional `AGENTS.md`, `CLAUDE.md`, and `agents/openai.yaml` routing/presentation files while keeping the core skill portable.

### Update for 1.2.0 (December 16, 2026)

- Added the cap-safe **Superzerging** max-deploy trigger (`superzerg`, `superzerging`, `max zerg`, `zerg it to the max`) with details kept in [../references/superzerg.md](../references/superzerg.md) to preserve progressive disclosure.
- Added cited xQc research in [xqc-prompting-research.md](xqc-prompting-research.md) and labeled verified quotes versus community-coined spells.
- Kept `overcooking` as a scope-bloat warning based on the verified stream usage.

### Update for 1.3.0 (December 16, 2026)

- Kept the single-skill package layout after reviewing multi-skill splits: one name, one install path, and one trigger surface avoid breaking existing setups and reduce install friction.
- Moved finite envelopes, status labels, `.swarm` state files, control moves, review loops, and model handoff into one one-level reference ([../references/swarm-state.md](../references/swarm-state.md)) so `SKILL.md` stays compact.
- Added a local-only zero-token planner (`scripts/swarm_plan.py`) with unit tests, matching the progressive-disclosure advice to use tested scripts for deterministic work.
- Updated the description with new trigger phrases while staying inside the 1,024-character limit, and added a publicity playbook ([publicity-playbook.md](publicity-playbook.md)) that keeps claims honest and sourced.

## Limits of this research

- No normative maximum ZIP or total skill-directory size was found in the Agent Skills specification; hosts impose their own upload limits.
- No official public signature list for automated scanners was found; only documented risk categories and pass/warn/fail behavior.
- Host behavior for optional fields such as `allowed-tools`, `license`, `compatibility`, `metadata`, and host-specific fields varies; test each target host.
