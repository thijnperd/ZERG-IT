# xQc Prompting Research — Prompts, Speech Style, Reception, and Ecosystem

Compiled December 16, 2026 from five parallel web-research passes. The goal was to separate what xQc actually said from community-created triggers, and to ground the ZERG IT 1.2.0 **superzerging** update in evidence.

## 0. Source quality and caveats

- **Strongest sources:** xQc's own X posts, timestamped YouTube clips/auto-captions, Twitch VOD timestamps, and Git commit timestamps.
- **Useful but reconstructed:** fan sites such as [xqc.academy](https://xqc.academy/) explicitly say lesson text is "written in his style"; its "What xQc actually said" blocks are reconstructions, not official transcripts. The community [xqc-spellbook](https://github.com/alucardiox/xqc-spellbook) used auto-captions and Whisper; auto-captions are fallible (for example, "Let Claude cook" can appear as "Let Cloud cook").
- **Community skills are not quotes:** several trigger phrases in fan repos ([xqcstack](https://github.com/lucifertrj/xqcstack), [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills), etc.) are fan-authored conventions, not xQc's words.
- **Fast-moving story:** these streams ran December 8–16, 2026. Press coverage, view counts, and spend figures are early and sometimes inconsistent. Claims are marked as confirmed, reported, or unverified below.

## 1. Timeline (December 8–16, 2026)

| Date | What happened | Sources |
|---|---|---|
| Dec 8 | Starts a Roblox extraction shooter ("Rot Run") with Claude Code and swarms of Opus agents. | [Dexerto](https://www.dexerto.com/twitch/xqc-is-building-a-roblox-game-with-claude-and-his-ai-workers-already-took-a-break-to-play-it-3436077/), [Stream Centric](https://streamcentric.co/news/how-xqc-went-viral-bossing-around-ai-agents-while-building-a-roblox-game) |
| Dec 9–10 | Swarm agents, city/biome builds, "let Claude cook", "GardenTest", robots he calls "Titans". | [Neon Gamewall](https://neongamewall.com/news/xqc-vibe-coding-clips-memes), [YouTube VOD Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=330s), [YouTube VOD Dec 10](https://www.youtube.com/watch?v=0uW7fX9J38Y&t=479s) |
| Dec 11 | Moves to GPT-6.3 Astra in Codex; posts "EVERY 'SWARM' FEELS LIKE IM SENDING PEOPLE TO WAR"; PC reportedly overloads under a nonstop swarm; Claude usage meter reportedly shows $8,215.37 "extra spend" against a $10,000 limit. | [xQc on X](https://x.com/xQc/status/2131339558121877607), [Stream Centric](https://streamcentric.co/news/how-xqc-went-viral-bossing-around-ai-agents-while-building-a-roblox-game) |
| Dec 12 | Posts "Zero knowledge, Zero lines of code"; first community skill [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM) created; asks for unlabeled comparisons. | [xQc on X](https://x.com/xQc/status/2131734152277905910), [YouTube VOD](https://www.youtube.com/watch?v=6PB11HC_pzA&t=347s) |
| Dec 13 | Unreal Engine 5 stream: New York rat tower defense and other prototypes; four departments and "boardroom meeting table"; coins "zerg it"; Lauren Tan and Thariq Shihipar join for coaching; "zerging" typed in chat as "swarming, but 10x value"; "When I say ZERGING, you 10x the efforts". | [ABMedia](https://abmedia.io/xqc-vibe-coding-game), [Gate News](https://www.gate.com/news/detail/RBLX/xqc-says-he-cant-code-verbally-directs-gpt-63-astra-and-claude-to-build-a-26303450), [@xQcChatMessages](https://x.com/xQcChatMessages/status/2132186460518564348), [@drahirt clip](https://x.com/drahirt/status/2132225614715502898) |
| Dec 14 | OpenAI Codex lead Tibo Sottiaux posts a 128-subagent + Persistent-mode setup with the warning "Don't do this at home kids. This will destroy your usage." | [@thsottiaux](https://x.com/thsottiaux/status/2132327938427425201), [CryptoSlate](https://cryptoslate.com/openais-codex-chief-shows-xqc-how-to-put-up-to-128-ai-agents-to-work-on-his-game) |
| Dec 15 | Mocap-suit ping-pong game (Pong Master); [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills) created; Joma Tech and Lauren Tan discuss game quality. | [TalkEsport](https://www.talkesport.com/streaming/xqc-mocap-suit-vibe-coding-ping-pong-game/), [Neon Gamewall](https://neongamewall.com/news/xqc-vibe-coding-clips-memes) |
| Dec 16 | Ecosystem keeps growing; Decrypt publishes "prompt engineering is officially dead" analysis. | [Decrypt](https://decrypt.co/385215/xqc-rage-coding-ai-prompt-engineering-officially-dead) |

## 2. What xQc actually said: prompt corpus

### Confirmed (direct quote, clip, timestamp, or his own post)

| Phrase / command | Exact or near-exact quote | Source |
|---|---|---|
| `swarm it` / `swarm this` | "Oh, you can ask to spawn in Opus agents. Spawn in a f*cking ton of Opus agents and swarm this b*tch. I ain't trying to wait for sh*t, brother." | [YouTube 20:26, Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=1230s) |
| `swarm it hard` | "swarm it hard with the Opus agents" | [YouTube 8:01, Dec 10](https://www.youtube.com/watch?v=0uW7fX9J38Y&t=479s) |
| `zerging` / `zerg it` | "When I say ZERGING, you 10x the efforts, so that you know that I mean business on token smashing." / typed: "zerging, its swarming, but 10x value" | [@drahirt clip](https://x.com/drahirt/status/2132225614715502898), [@xQcChatMessages](https://x.com/xQcChatMessages/status/2132186460518564348) |
| `mass distribute it` / `mass swarming` | "Swarm it. Zerg it. Mass distribute it." / "Start mass swarming other chats for car designers." | [@alexmichael clip](https://x.com/alexmichael/status/2132210331451785722), [YouTube 3:32, Dec 11](https://www.youtube.com/watch?v=hchAxhGURCY&t=212s) |
| `mega cook` / `mega cooking` | "I want these teams, these AI guys to start mega cooking on some cars." | [YouTube 3:35, Dec 11](https://www.youtube.com/watch?v=hchAxhGURCY&t=215s) |
| `swarm everything` | "I need you to absolutely lock in and get everybody back to work. Everything must be swarmed." | [YouTube 10:16, Dec 12](https://www.youtube.com/watch?v=MAjejS3xpPk&t=616s) |
| `lock in` | "in this next prompt, I want you to really hardcore lock in on the police cars" | [YouTube 53:26, Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=3206s) |
| `let Claude cook` / `let it cook` | "Be quiet. Let Claude cook." / "Wait, let it cook. Let it cook hard." | [YouTube 5:32 and 7:14, Dec 9](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=330s), [@MurdoinkGS clip](https://x.com/MurdoinkGS/status/2131972729780007210) |
| `overcooking` / `don't overcook` | "Chat, you're overcooking. Overcooking, overcooking, overcooking." / "But don't overcook. Make it kind of simple" / "This is overcooked. There's way too many things." / "don't overcook cuz my computer" | [YouTube 0:37](https://www.youtube.com/watch?v=sOTJA_XfWUA&t=37s), [7:57](https://www.youtube.com/watch?v=0uW7fX9J38Y&t=477s), [1:01:35](https://www.youtube.com/watch?v=uaCyO5FRyyo&t=3695s), [2:29](https://www.youtube.com/watch?v=6PB11HC_pzA&t=149s) |
| `hallucinate` (creative) | "Use 128 agents. I want you to hallucinate as much as you can." / "Swarm, hallucinate and have some fun for once." | [PJFP](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/), [Neon Gamewall](https://neongamewall.com/news/xqc-vibe-coding-clips-memes) |
| `garbage` / `fired` | "I'm a garbage enjoyer. It's why I make the garbage these days." / "You're fired!" then "No, you're rehired!" | [xqc.academy](https://xqc.academy/slop-coding/use-ai), [vibecodelikexqc](https://vibecodelikexqc.com/timeline) |
| `absolute cinema` | "Absolute cinema. One-of-one. This changes the world, chat." | [xqc.academy](https://xqc.academy/review/absolute-cinema) |
| `go to war` | "EVERY 'SWARM' FEELS LIKE IM SENDING PEOPLE TO WAR. WHY DOES IT FEEL SO GOOD?" | [xQc on X, Dec 11](https://x.com/xQc/status/2131339558121877607) |
| max-scale recovery | "cut by half", "we cap it at 20", "I need to get a server", "if there's a knob, go crank it", "I'm more than 100, yeah" | [xqc.academy transcript](https://xqc.academy/prompt-godhood/zerg-it/too-many-agents), [YouTube 7:26, Dec 11](https://www.youtube.com/watch?v=hchAxhGURCY&t=446s) |

### Reported or secondary

- **Blind bake-off without the label:** "Make them compare but don't label them on who's who. I'm going to guess what's the what… Tell them to swarm and lock in because I'll be the judge." — [YouTube 5:47, Dec 12](https://www.youtube.com/watch?v=6PB11HC_pzA&t=347s). "Bake-off" is the community name.
- **`dank amount of sub-agents`:** listed as an xQc coinage on the fan dictionary; no VOD timestamp found. Nearest attested line: "spawn in a f*cking ton of Opus agents."
- **`mass distributed`:** appears in community spellbooks; the attested spoken evidence is "Mass distribute it" / "mass swarming" / "mass distributed it" in auto-captioned clips. Treat exact wording as caption-dependent.
- **`rotify`, `mudding`, `if it sucks we'll revert`, `keep the mistake`, `let me cook`:** present in community [xqcstack cook-mode](https://github.com/lucifertrj/xqcstack/blob/main/skills/cook-mode/SKILL.md) quotes; no independent timestamp was found in this pass.
- **`200 agents`:** no source found for xQc saying it. Reported real numbers: 3 concurrent, 30 requested/rejected, 53 reported, "more than 100", and Tibo's suggested 128 config.

### Unverified or fan-coined

No direct xQc quote was found for: `supercook`, `super overload`, `positive feedback alert`, `hash that`, `bones first`, `that's a problem`, `no workaround`, `it has to just work`, `do all of this`, `spawn me in`, `freeze`, `tell everyone to hold`, `make that a priority`, `simple, simple`, `undercooked`, `never ...`, `200 agents`, or `superzerg` / `superzerging`. Several entered community trigger lists through fan repos or xqc.academy lesson wording.

**Important:** `overcooking` is confirmed, but xQc uses it as a warning about too much scope, complexity, or PC load ("Chat, you're overcooking", "This is overcooked. There's way too many things", "don't overcook cuz my computer"). It must not mean "deploy max agents."

### Additional attested phrases worth knowing

"make no mistakes", "show proof", "you're fired" / "on the bench" / "promoted to the main squad", "I'll be the judge", "boardroom meeting table", "scold them", "get everybody back to work", "be quiet, let Claude cook", "start mass swarming", "mega cooking", "swarm a little bit less", "cut by half", "cap it at 20", "is it draining my funds? nope".

## 3. Speech style

- **Core register:** direct second-person imperatives to the agents ("You need to execute the code. That's your job. My job is to write slop prompt." — [PJFP](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/)). Chat is addressed as a co-worker ("Chat, I'm a garbage enjoyer…" — [xqc.academy](https://xqc.academy/slop-coding/use-ai)).
- **Signature shape:** goal → intensity intensifier → "go" ("Use 128 agents. I want you to hallucinate as much as you can"; "Spawn! Spawn! Spawn!"). Escalation happens through adjectives and numbers, not detailed specs.
- **Repetition and emphasis:** doubled or tripled commands ("Cut by half, cut by half!", "Yo, yo, yo", "I need to get a server. I need to get a server."), ALL-CAPS emotional payloads on X, exclamation marks in clips.
- **Hyperbole and metaphor:** work/war/game language: boss, departments, boardroom, scolding, firing/rehiring, "sending people to war", "ten times the agents and ten times the effort", "melt the tokens", "garbage enjoyer", "absolute cinema", "Avengers of AI".
- **Warmth and abuse in the same minute:** "We're friends, right?" then calling a model's output garbage; "You did something that I didn't even know I wanted" and "I doubted you and I have to say I do owe you an apology" when surprised.
- **Corrections:** blunt, aimed at the lead/orchestrator ("scold them and tell them to get to work", "Did you build a mosque? But I said a casino", "Revert the script"). Testing for sycophancy is part of the bit ("I lied just to test you").
- **Stops:** short kill switches ("Stop. Pause. Pause. Pause it.", "Just stop it", "Delete, delete", "You're fired!", "cut by half").
- **Delegation vocabulary:** "when I say swarm I mean open up a bunch of sub agents and start macrotasking this hard"; "the root is human, the extension is robotic".
- **Shorthand method:** he names a reusable command once ("when I say swarm I mean…", "when I say ZERGING…") instead of repeating the full spec — essentially the spellbook idea.
- **Not verified in this pass:** "brother" addressed to agents, exact "main guy", "bones first", "simple, simple", exact "Board of Directors", exact "offload to Claude/Opus" verb, exact "spawn me in". Nearest analogues: "boardroom meeting table", "spawn in a f*cking ton of Opus agents", "Make it kind of simple", "Make no mistakes".

## 4. Tools, numbers, and method

- **Tools:** Claude Code with Opus/Fable sub-agents (Dec 8–11), then Codex with GPT-6.3 Astra (Dec 11 onward); Astra used as lead with some work handed to Claude. Also Unreal Engine 5, Roblox Studio, webcam/video input, foot pedal, then a mocap suit. Sources: [ABMedia](https://abmedia.io/xqc-vibe-coding-game), [Gate News](https://www.gate.com/news/detail/RBLX/xqc-says-he-cant-code-verbally-directs-gpt-63-astra-and-claude-to-build-a-26303450), [TalkEsport](https://www.talkesport.com/streaming/xqc-mocap-suit-vibe-coding-ping-pong-game/).
- **Numbers:** 3 concurrent sub-agents in the rat build; 30 requested and refused; 53 reported before the PC choked; "more than 100"; Tibo's 128-subagent config (a suggestion, not xQc's own count). The "20 cap" matches Claude Code's documented concurrent-subagent cap and is not independently tied to xQc. Sources: [Gate News](https://www.gate.com/news/detail/RBLX/xqc-says-he-cant-code-verbally-directs-gpt-63-astra-and-claude-to-build-a-26303450), [CryptoSlate](https://cryptoslate.com/openais-codex-chief-shows-xqc-how-to-put-up-to-128-ai-agents-to-work-on-his-game), [xqc.academy](https://xqc.academy/prompt-godhood/zerg-it/too-many-agents).
- **Departments:** functionality, visuals, models, debugging; main agent as "board of directors" / "boardroom meeting table" splitting work and merging results. Source: [ABMedia](https://abmedia.io/xqc-vibe-coding-game), [Gate News](https://www.gate.com/news/detail/RBLX/xqc-says-he-cant-code-verbally-directs-gpt-63-astra-and-claude-to-build-a-26303450).
- **Counter-advice from the Dec 13 coaching call:** "you don't have to swarm everything" and "build me five different prototypes" (Lauren Tan); "record yourself playing and point at what you like" and keep one game bible (Thariq Shihipar); "save every correction as a skill" (Lauren Tan); Tibo's tip that Astra responds to deadlines. Sources: [YouTube call cut](https://www.youtube.com/watch?v=9Ua34HrWjXc), [Neon Gamewall](https://neongamewall.com/news/xqc-vibe-coding-clips-memes), [PJFP](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/).

## 5. What users and engineers think

### Positive / amused

- Lauren Tan (@poteto) called the clip "generational prompter" (~11M views) — [@poteto](https://x.com/poteto/status/2131297203998036158).
- Sherveen Mashayekhi: the stream "has probably spawned more affirmative adoption of consumer AI than any other event in the past few years" — [@Sherveen](https://x.com/Sherveen/status/2130872865956503767).
- Hacker News engineer **amsully**: fascinating to watch him "interact/fight with the tool"; he realized how hard turning games into his vision would be — [HN comment](https://news.ycombinator.com/item?id=50892101).
- YouTube/Reddit viewers: "the fact the AI can understand what he is saying blows my mind"; "Absolutely loving xQc vibe coding arc" — [Trari comment pull](https://trari.com/en/story/xqcow-71807/), [r/xqcow](https://www.reddit.com/r/xqcow/comments/1yk55fv).
- Press coverage treated it as a mass-adoption and entertainment event (Net Influencer, Know Your Meme, CryptoSlate).

### Critical / skeptical

- **Gizmodo** (Dec 14): "…He Should Probably Relax"; calls the dictatorial boss approach "likely not the best approach"; says the Roblox result "technically functions" — [Gizmodo](https://gizmodo.com/streamer-xqc-is-rage-prompting-a-video-game-with-openais-help-he-should-probably-relax-2000852426).
- **Decrypt** (Dec 15): "prompt engineering is officially dead" framing; argues more compute does not guarantee better software and notes conflicting instructions, unwanted assets, and bugs — [Decrypt](https://decrypt.co/385215/xqc-rage-coding-ai-prompt-engineering-officially-dead).
- **Engineers on the call:** Thariq Shihipar had posted that using swarms to break down one task "is not super useful, a main thread can do it"; Lauren Tan told him "you don't have to swarm everything" — [@trq212](https://x.com/trq212/status/2132210603976782300), [PJFP](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/).
- **r/aigamedev**: "a hilarious disaster… ADHD disjointed ramblings… I don't know how many thousands of dollars he wasted" — [thread](https://www.reddit.com/r/aigamedev/comments/1yhtj0l/xqc_tries_vibe_coding_a_roblox_game/).
- **Joma Tech / HasanAbi:** "Now that we've seen how bad the games made by @xQc and @poteto are"; "No one believes he can make a masterpiece. He just yells at robots, that's the content." xQc's reply: "Is it slop? Yeah, who cares? It's fun… I'm making GOTY" — [@jomatech](https://x.com/jomatech/status/2132993375737684270), [NDTV](https://sports.ndtv.com/us/us-streamers/im-making-goty-xqc-hits-back-at-hasanabi-over-vibe-coding-criticism-12473118).
- **Token spend:** circulated figures are meter readings or guesses, not bills: $8,215.37 "extra spend" against a $10,000 limit (observed UI), "$100,000" bravado (unverified), "reportedly" raised allowance. Sources: [Stream Centric](https://streamcentric.co/news/how-xqc-went-viral-bossing-around-ai-agents-while-building-a-roblox-game), [Gizmodo](https://gizmodo.com/streamer-xqc-is-rage-prompting-a-video-game-with-openais-help-he-should-probably-relax-2000852426).
- **Realism critique:** not accused of faking demos; the sharper critique is that a demo is not a shipped game, and several viral recap details do not appear in the call footage ([PJFP](https://pjfp.com/streamers-vibe-coding-games-xqc-asmongold/), [HN fg137](https://news.ycombinator.com/item?id=50892978)).

### Overall split

The dominant view: **effective as an orchestration demonstration and mass-adoption event; wasteful as a development practice; prototype-grade games with no released product yet.** Social evidence is anecdotal, platform-skewed, and only about eight days old.

## 6. Community skill ecosystem

| Repo / site | What it does | Source |
|---|---|---|
| [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM) | First community xQc skill (Dec 12): "The user writes the slop prompts"; spellcaster/book framing; swarm with per-agent goals/ownership; honest "be clear about what actually ran". | GitHub |
| [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills) | `zerg` (10 groups × B workers = 30, lead in zero slots, tally helper, honest `10× swarm incomplete`) and `hallucinate` (creative direction with evidence boundaries); evals and plugin metadata. | GitHub |
| [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack) | Six fan skills (`swarm`, `swarm-everything-ultra-mode`, `super-overload`, `cook-mode`, `narrate-it`, `good-cop-bad-cop`); several trigger phrases are fan-authored. | GitHub, [Claude Plugin Hub](https://www.claudepluginhub.com/plugins/lucifertrj-xqcstack) |
| [rpinho/rstack `xqc-swarm`](https://www.skillsdirectory.com/skills/rpinho-xqc-swarm) | Triggers include "swarm it harder", "giga cook", "Astra'd". | Skills Directory |
| [alucardiox `swarm-it`](https://www.skillsdirectory.com/skills/alucardiox-swarm-it) | Quotes xQc; self-imposed cap of max 4 concurrent agents; structured report. | Skills Directory |
| [haoranlustat/swarm-harness-xqc](https://github.com/haoranlustat/swarm-harness-xqc) | Top tier is effort max × width inside a held cap; reports `zerging: effort max, width N/cap`; default cap 6 concurrent; one heavy local job per machine. | GitHub |
| [Dewie3/xqc-swarm-mode](https://github.com/Dewie3/xqc-swarm-mode) | Conservative budget/host-agnostic design: requires explicit finite envelope; never treats "10x" as a literal conditional; reports requested vs admitted vs delivered. | GitHub |
| [RUSS0718/zerging](https://github.com/RUSS0718/zerging) | Baseline 3 → 30 with waves; respects hard total/spend limits; never counts plans or retries; `plan.mjs` preview. | GitHub |

## 7. Design decisions for ZERG IT 1.2.0 and 1.3.0

1. **New top-tier trigger: `superzerg` / `superzerging` / `max zerg` / `zerg it to the max`.** It means **max deploy within the hard cap**: highest supported effort plus the widest coordinated wave the host and machine can safely run. It is not a literal ×100 multiplier and never raises the cap. See [references/superzerg.md](../references/superzerg.md).
2. **Do not use `overcooking` for max deploy.** Research confirms xQc uses "overcooking" as a warning about too much scope or PC load, so the existing scope-bloat meaning stays.
3. **Keep verified and community spells clearly labeled.** [references/power-words.md](../references/power-words.md) now notes that some spells are community-coined triggers, with a pointer to this research file.
4. **Borrow the safest patterns from community skills:** zero worker slots for the lead, real host IDs and honest shortfall reporting, explicit caps, queue overflow and refill slots, heavy local processes ramped separately, and departments with one clear objective each.
5. **Keep xQc's actual strengths:** goal-first imperative commands, short reusable spells, "show proof", "make no mistakes", and the "let it cook" / "cut by half" recovery vocabulary.
6. **1.3.0 in-place ecosystem upgrade (December 16, 2026):** Instead of splitting into competing skills, ZERG IT absorbed the strongest mechanics from the inspected community projects while keeping one install and one trigger surface:
   - From [sennett-lau/xqc-skills](https://github.com/sennett-lau/xqc-skills): keep the 10× math, zero-slot lead, real host-ID reconciliation, and explicit shortfalls.
   - From [malonehedges/XQC-SWARM](https://github.com/malonehedges/XQC-SWARM) and [rpinho/rstack](https://github.com/rpinho/rstack): the spellcaster contract (commands, not roleplay), `Astra'd` / `Astrid` model routing, partial cancellation (`forget about that` / `I overcooked`), proof updates, and model handoff.
   - From [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack): Good Cop Bad Cop review rules (numbered variants, quick verdicts, winner breeding, rule generalization), narration handback details, and safe max-throughput ramp.
   - From [haoranlustat/swarm-harness-xqc](https://github.com/haoranlustat/swarm-harness-xqc): finite cap discipline, persistent `.swarm/BOARD.md`, `LEDGER.md`, and `HANDOFF.md`, pause/resume, `repopulate`, and "two dead waves means stop widening and deepen".
   - From [Dewie3/xqc-swarm-mode](https://github.com/Dewie3/xqc-swarm-mode): explicit finite envelopes, no child swarms, current-user-only authority, source/read-only discipline, and `throttled` / `queued` / `unknown` labels.
   - From [RUSS0718/zerging](https://github.com/RUSS0718/zerging): baseline 3 → 30 clarity, no recursion, hard start/spend limits, and a zero-token plan preview (`scripts/swarm_plan.py` is our local Python version).
   - Added `good cop bad cop`, `swarm it harder`, `repopulate`, `astra'd`, `show proof`, and `pause` to the spellbook, bringing it to 36 commands. New patterns #43–47 and Template Z8 cover recursion, envelopes, lost state, review notes, and stalls.
   - The one-skill decision and launch plan are recorded in [publicity-playbook.md](publicity-playbook.md).

## 8. Open questions / limits of this research

- Most original Twitch/Kick VODs and some X posts were not directly readable in this pass; many quotes come from third-party transcriptions and recaps.
- Several repos named in the earlier brief (`rxsklife/zerg-it`, `Dewie3/xqc-swarm-mode`, `RUSS0718/zerging`, `haoranlustat/swarm-harness-xqc`) need direct verification of stars/contents; the latter two were inspected through raw files, but `rxsklife/zerg-it` was not found and looks like a name collision or mistaken attribution.
- No source confirms exact spend, sponsorship, or formal lab compensation.
- Exact wording of some auto-captioned quotes varies ("zerg it" vs "zerging"; "mass distributed" vs "mass distribute it"). Treat spell names as community conventions built on his actual style, not rigid transcriptions.
