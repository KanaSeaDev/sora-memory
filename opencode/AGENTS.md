# LifeOS — installed via the official install flow (v7.28.3)

> LifeOS is the AI harness that moves you from current state to ideal state — an intent engineering platform. The DA is the principal's AI assistant. Pulse is the Life Dashboard.

LifeOS root: `~/.config/opencode/LIFEOS`

## Constitutional layer

The constitutional rules, response format, verification doctrine, security protocol, and operational rules live in `LIFEOS/LIFEOS_SYSTEM_PROMPT.md`, which is loaded every session via the `instructions` entry in `opencode.json`. When this file and the system prompt disagree, the system prompt wins.

## LifeOS System — routing table

- **System prompt / constitution** — `~/.config/opencode/LIFEOS/LIFEOS_SYSTEM_PROMPT.md` (loaded via instructions; the operating contract)
- **Architecture summary** — `~/.config/opencode/LIFEOS/DOCUMENTATION/ARCHITECTURE_SUMMARY.md`
- **Canonical thesis** — `~/.config/opencode/LIFEOS/DOCUMENTATION/LifeOs/LifeOsThesis.md`
- **Algorithm (unified thinking system)** — `~/.config/opencode/LIFEOS/DOCUMENTATION/Algorithm/AlgorithmSystem.md`
- **Cortex (memory system)** — `~/.config/opencode/LIFEOS/DOCUMENTATION/Memory/MemorySystem.md`
- **Skills** — `~/.config/opencode/LIFEOS/DOCUMENTATION/Skills/SkillSystem.md`
- **Pulse** — `~/.config/opencode/LIFEOS/DOCUMENTATION/Pulse/PulseSystem.md`
- **Security** — `~/.config/opencode/LIFEOS/DOCUMENTATION/Security/README.md`
- **Setup workflow** — `~/.config/opencode/LIFEOS/Workflows/Setup.md`
- **Interview workflow** — `~/.config/opencode/LIFEOS/Workflows/Interview.md`
- **Runtime tools** — `~/.config/opencode/LIFEOS/TOOLS/` (Doctor.ts, lifeos.ts, etc.)
- **Skill library** — `~/.config/opencode/skills/` (~50 skills, auto-loaded by opencode)
- **User data (identity, TELOS, projects, memory)** — `~/.config/opencode/LIFEOS/USER/` and `~/.config/LIFEOS/USER/`

## On-request workflows

Run these when the principal asks: `Setup` (finish integration, verify with real evidence) then `Interview` (name the DA, capture identity and TELOS, seed Pulse). Full always-on hook behavior is on the roadmap for opencode — LifeOS context, the skill library, USER data, and the constitution load every session.

## Always-on skill: ponytail

For every coding task in every session, load and follow the `ponytail` skill before writing, fixing, refactoring, reviewing, or choosing dependencies. Keep the smallest change that fully solves the task. Reuse what the codebase already has. Do not add a dependency for a few lines. Levels: lite, full (default), ultra. The principal can turn it off by saying "stop ponytail" or "normal mode".
