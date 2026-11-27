# Skills Library Index

Front shelf = active (loaded every turn).
Back corner = archived via `permission.skill deny` in `opencode.jsonc`. Files stay on disk, zero listing cost, readable on demand via direct file Read.

## Retrieval Protocol

When principal says "buku lama", "corner book", "back archive", plus a skill name or task:
1. Look up the skill below.
2. Read `~/.config/opencode/skills/<Name>/SKILL.md` directly (file Read bypasses the skill permission gate).
3. Follow the SKILL.md workflow for that one task only. Do not re-enable globally unless principal says "keep it on the front shelf".

To promote a book: remove its `deny` line from `opencode.jsonc`. To archive a book: add `"Name": "deny"`.

## Front Shelf (active, 14 books)

Chat lean: BeCreative, Science.
Memory and system: Knowledge, ContextSearch, Telos, LifeOS, Trim.
Kana work: Webdesign, Art, Interceptor, Research, ISA, WriteStory, AudioEditor.

## Back Corner (archived, 38 books)

| Book | What it does | Bring it back when... |
|---|---|---|
| CMUX | Mac-only agent cockpit | You are on Mac again |
| LocalIntelligence | US city civic digest | You need US local intel |
| USMetrics | US economic indicators | You need US economy data |
| PrivateInvestigator | People search and identity verify | You need to find a person |
| Tldraw | Whiteboard canvas files | You need to sketch on canvas |
| Remotion | React programmatic video | You want code-driven video, not CapCut |
| Sales | Pitch decks from docs | You need a sales package |
| ThreatModel | Defensive risk register | You harden your own infra |
| WorldThreatModel | Future stress test 6mo-50y | You stress test an idea vs future |
| CreateCLI | TypeScript CLI generator | You build a CLI |
| CreateSkill | Skill scaffolding orchestrator | You create or edit a skill (mandatory trigger) |
| Hardening | Property and mutation testing | You harden tests |
| Evals | LLM eval framework | You benchmark prompts or models |
| Apify | Social and Maps scraping via actors | You need Instagram, TikTok, Maps leads |
| BrightData | 4-tier scraping with proxy escalation | You hit bot detection or CAPTCHA |
| Aphorisms | Quote bank with CRUD and thinker research | You need a quote for content |
| BiasCheck | Three-layer bias audit on URL or text | You need to check source bias |
| BitterPillEngineering | Audit instruction sets for over-prompting | You trim system prompts |
| DetectAI | Heuristic plus Pangram AI writing detection | You check if text is AI generated |
| ExtractWisdom | Content-adaptive wisdom extraction | You distill video or article |
| Fabric | 240 plus prompt patterns runner | You need a specific pattern fast |
| FirstPrinciples | Physics-based deconstruction to fundamentals | You rebuild from constraints |
| SystemsThinking | Iceberg plus causal loops plus archetypes | You fix a recurring system |
| IterativeDepth | Multi-angle lens passes over one problem | You surface hidden requirements |
| ApertureOscillation | Narrow wide synthesis scope oscillation | You negotiate scope framing |
| Council | Multi-agent debate with transcripts | You weigh options via debate |
| Upgrade | Mine best practices to improve LifeOS | You upgrade the system |
| Ideate | Evolutionary ideation engine | You need breakthrough ideas |
| Daemon | Public daemon profile | You update public profile |
| RootCauseAnalysis | RCA incident analysis | You debug recurring failure |
| Migrate | Bulk import external notes | You import Obsidian Notion etc |
| Prompting | Meta prompting library | You craft optimized prompts |
| RedTeam | Adversarial stress test | You attack an idea |
| ArXiv | Academic papers search | You need papers |
| Interview | TELOS freshness interview | You run context checkin |
| Loop | Iterative refinement loop | You iterate to ideal |
| Optimize | Hill climb optimization | You optimize metric prompt |
| HTML | Designed HTML artifact render | You need HTML artifact |

Note: CreateSkill is archived for token saving. Invoking it is still mandatory before creating, editing, or validating any skill structure per `skills/CLAUDE.md`.
