---
name: kit-evolver
description: >-
  Evolves and updates the shared `agent-kit` plugin or project-scoped `AGENTS.md`
  files whenever the user corrects the agent, establishes a new convention, or
  asks to save a lesson/rule/skill, and automatically opens a GitHub PR to
  `agent-kit`.
---

# Agent-Kit Self-Improvement & Automated PR Evolver

Use this skill whenever the user teaches a preference, corrects a recurring mistake, or asks to update `agent-kit` while working in **any** project.

## Step 1: Inspect the Current `agent-kit` Inventory

```bash
~/.gemini/config/plugins/agent-kit/skills/kit-evolver/scripts/inspect-kit.sh
```

## Step 2: Route the Change

| Lesson Scope | Target | Opens PR to `agent-kit`? |
| :--- | :--- | :--- |
| **Project-Specific** *(paths, commands, tokens, stack quirks of one repo)* | `<workspace>/AGENTS.md` (or `.agents/AGENTS.md`) | No |
| **Universal Workflow Rule** *(applies to every repo)* | `~/.gemini/config/plugins/agent-kit/rules/AGENTS.md` | **Yes** |
| **Agent / Skill / Guard Script** | `~/.gemini/config/plugins/agent-kit/{agents,skills,scripts}/...` | **Yes** |

## Step 3: Keep `README.md` in Sync & Open a PR

1. Never hardcode user home paths or single-project details inside `agent-kit`.
2. Update `~/.gemini/config/plugins/agent-kit/README.md` whenever adding, removing, or renaming agents, skills, or global rules (`open-kit-pr.sh` enforces this).
3. Run `open-kit-pr.sh` (`BypassSandbox: true` for network/GitHub access):
   ```bash
   ~/.gemini/config/plugins/agent-kit/skills/kit-evolver/scripts/open-kit-pr.sh "<short-slug>" "<type(kit): concise title>" "<markdown body>"
   ```
