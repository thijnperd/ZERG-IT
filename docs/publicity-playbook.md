# ZERG IT Publicity Playbook (December 2026)

This is a practical launch plan for getting ZERG IT in front of the right people without spam or fake claims. It also records why the project stays a single portable skill instead of splitting into many skills.

## 1. Positioning

**One-line pitch:** "ZERG IT turns xQc's swarm spells into a bounded, proof-driven orchestration skill: 10× coordinated groups, Superzerg max deploy inside your caps, a December 2026 Prompt Master, and honest tallies."

What makes it different from the other xQc-inspired skills:

- **One portable skill, not a bundle.** Three modes and 35 spells, built to the open Agent Skills standard. One folder works across Claude Code, Codex, Cursor, Antigravity, Grok Build, OpenCode, and Copilot CLI.
- **Bounded chaos.** Finite envelopes, user/host caps, no child swarms, read-only fences, safe heavy-process ramps, and explicit `throttled` / `queued` / `unknown` labels.
- **Honest counts.** `scripts/tally.py` counts real returned worker IDs; `scripts/swarm_plan.py` previews the envelope for zero tokens.
- **Continuity.** `.swarm/BOARD.md`, `.swarm/LEDGER.md`, and `.swarm/HANDOFF.md` keep multi-wave runs alive across context resets and model switches.
- **More than prompts.** Prompt Master 2026, 47 failure patterns, Templates A–N plus Z1–Z8, creative direction, narrated playtests, and Good Cop Bad Cop review loops.
- **Receipts, not vibes.** Verified xQc quotes are separated from community-coined spells in [xqc-prompting-research.md](xqc-prompting-research.md).

**Audience:** people already using Claude Code, Codex, Cursor, or other coding agents; xQc viewers who code; prompt engineers; multi-agent builders; and developers who want structure without enterprise overhead.

## 2. Why not refactor into multiple skills?

Keep ZERG IT as one skill for now.

- The install path (`zerg-it`), frontmatter name, trigger description, evals, and existing user setup all point to one skill. Splitting would break or duplicate those references.
- Multiple skills compete for trigger attention in a host's skill catalog and make installation harder. "One folder, one link" is easier to share and easier to trust.
- The single-skill design already uses progressive disclosure: `SKILL.md` stays near 5k tokens and details live in one-level references and local scripts.
- Refactoring would add no new capability. The v1.3.0 upgrade adds the best mechanics from the ecosystem in place, with no breaking changes.

If the project later adds unrelated skills, put them in separate packages or a plugin marketplace. Do not split the current modes until real usage shows that a single skill is the bottleneck.

## 3. Launch assets

Create these before a big push:

1. **30–60 second demo clip:** terminal or agent UI showing `superzerging` with a hard cap. Show the announcement (`superzerging: effort max, width 8/8 · queued Q`), a filled roster, and an honest tally with one shortfall. The proof is the hook.
2. **Zero-token planner clip or screenshot:** run `python3 scripts/swarm_plan.py zerg --baseline 3 --cap 8` and show the target, first wave, queued count, and waves. It is fast, visual, and safe to try.
3. **Quote card:** use verified xQc quotes with dates and sources from [xqc-prompting-research.md](xqc-prompting-research.md), plus the line "Fan project, not affiliated with xQc." Do not use unverified quotes as facts.
4. **Comparison graphic:** single skill vs. multi-skill bundles; caps, honest tallies, Prompt Master, and continuity shown side by side. Keep it factual and link to each project.
5. **Release:** tag `v1.3.0` with a short changelog and clear install steps from the local repo.
6. **Portfolio backlink:** add ZERG IT as a project card on [thijnperd.github.io](https://thijnperd.github.io) and link back to the repository and the xQc research.

No fake stars, no purchased engagement, no copy-paste spam, and no claims that xQc endorsed or used this skill.

## 4. Channels and angles

- **GitHub:** set a sharp repository description, add topics (`ai-agents`, `agent-skills`, `claude-code`, `codex`, `multi-agent`, `orchestration`, `prompt-engineering`, `xqc`), publish releases, pin an issue for feedback, and keep the README first screen useful.
- **X / Twitter:** post a short thread: (1) verified quote, (2) the problem with fake swarms, (3) 30-second demo showing caps and honest tally, (4) comparison table, (5) local install + portfolio link. Reply to relevant conversations with useful details, not bare links. Use relevant hashtags sparingly.
- **Hacker News:** use a technical "Show HN" angle — bounded multi-agent orchestration, deterministic tally/planner, no child swarms, and a sourced research report. HN rewards candour and technical detail over hype.
- **Reddit and forums:** share in communities that allow project posts. Lead with what you learned or built, not "please star". Answer questions about safety and token cost honestly. Check each community's self-promotion rules first.
- **YouTube Shorts / TikTok / Reels:** a 20-second "watch a 30-agent request get safely throttled to 8" clip is more compelling than a feature list. Pin the repository link in the description.
- **Claude Code / Codex / AI coding Discord and Slack groups:** share one concrete example and ask for bug reports or failure cases. Do not drop links without context.
- **Awesome lists and skill directories:** submit a PR or form entry where appropriate. Use one clear description and link the research doc as proof of substance.

## 5. Week-one plan

1. **Day 0:** merge v1.3.0, tag a release, check README rendering and Mermaid diagram, pin issues/feedback, update portfolio project card.
2. **Day 1:** publish the demo clip and quote card on X, with the portfolio link. Post a technical Show HN. Ask a few active agent-tool builders for honest feedback.
3. **Day 2–3:** share in 2–3 communities that permit it. Be present in comments and turn fair questions into FAQ updates.
4. **Day 4–6:** post a follow-up with one real example, a failure found, and what changed. Add any missing triggers or docs based on demand.
5. **Ongoing:** post after meaningful updates only. Keep a simple log of referrers, stars, issues, and install requests; do not optimize for vanity numbers.

## 6. Metrics that matter

- GitHub stars/forks, unique visitors from referrers, and issue quality (not just count).
- Portfolio clicks and project-page engagement.
- People actually running `swarm_plan.py` / `tally.py` or asking for new features.
- Useful failure reports that expose unclear caps, missing host support, or trigger collisions.
- Requests from skill directories or writers.

Review after 7 days. If one angle works, double down on that format. If the single-skill pitch is unclear, fix the README before adding more channels.

## 7. Risks and guardrails

- Label the project as a fan work, not affiliated with xQc, OpenAI, Anthropic, or any other vendor.
- Cite only sources you actually checked. Keep the verified/reported/unverified split in the research doc.
- Respect every platform's self-promotion and disclosure rules.
- Do not promise that every host supports parallel sub-agents or Git worktrees; say what the skill requires and offer the serial fallback.
- Never trade safety for growth: no fake shortfall data, no inflated worker counts, no bypassing caps.
