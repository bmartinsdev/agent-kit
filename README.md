# 🛠️ Lean Agent & Skill Kit (`agent-kit`)

A minimal, stack-agnostic Antigravity plugin providing **git safety hooks**, **1 Pre-Commit Reviewer (`code-reviewer`)**, and **3 Universal Skills** (`feature-discovery`, `close-change`, `kit-evolver`) across all workspaces—without duplicating knowledge LLMs already have.

- **Repository**: [https://github.com/bmartinsdev/agent-kit](https://github.com/bmartinsdev/agent-kit)
- **Global Plugin Mount**: `~/.gemini/config/plugins/agent-kit`
- **Optional Project Shortcut**: `~/p/agent-kit` (symlinked to `~/.gemini/config/plugins/agent-kit`)

```mermaid
flowchart TD
    subgraph Kit["🛠️ agent-kit (Lean Global Plugin)"]
        Hooks["🔒 Hooks & Guards\n• PreToolUse (blocks raw git commit/push/add & ad-hoc test-*.ts)\n• SessionStart (fetches origin/main and auto-fast-forwards cleanly)"]
        GlobalRules["📜 Global Rules (rules/AGENTS.md)\n• Git discipline & close-change\n• Project AGENTS.md over generic rulebooks\n• Live browser visual checks for UI\n• Single pre-approval code-reviewer gate"]
        Skills["⚡ 3 Universal Skills\n• feature-discovery\n• close-change\n• kit-evolver"]
        Agent["🤖 1 Specialist Agent\n• code-reviewer"]
    end

    subgraph Workspace["📁 Any Project Workspace"]
        ProjectRules["🗂️ Repo-Specific Context\n• AGENTS.md / .agents/AGENTS.md"]
        Workflow["🔄 Lean Lifecycle\nDiscover ➔ Implement & Verify ➔ code-reviewer (multi-file) ➔ close-change"]
    end

    Hooks -->|"Protects"| Workspace
    GlobalRules -->|"Governs"| Workflow
    ProjectRules -->|"Scoped context"| Workflow
    Skills -->|"Assists"| Workflow
    Agent -->|"Pre-approval audit"| Workflow
    Workflow -->|"kit-evolver opens PR"| Kit
```

---

## 🤖 Setup & Updates

- **Fresh Install**:
  ```bash
  git clone https://github.com/bmartinsdev/agent-kit.git ~/.gemini/config/plugins/agent-kit
  ~/.gemini/config/plugins/agent-kit/scripts/install.sh
  ```
- **Check / Pull Updates**:
  ```bash
  ~/.gemini/config/plugins/agent-kit/scripts/sync-kit.sh --pull
  ```

---

## 🔒 Hooks (`hooks.json`)

- **`PreToolUse` (`scripts/pre-tool-guard.sh`)**: Blocks raw `git add`, `git commit`, `git push`, and ad-hoc `test-*.ts`/`test-*.js` scripts while preserving sandbox prompts.
- **`SessionStart` (`scripts/session-start.py`)**: Quietly fetches `origin/main` on new sessions, returns merged `evolve/*` branches to `main`, and fast-forwards `agent-kit` automatically (only prompting if local edits or unmerged commits block fast-forwarding).

---

## 💬 Everyday Prompt Cheatsheet

| Goal | What to Say in Any Project | Skill / Agent Triggered |
| :--- | :--- | :--- |
| **Scan before building** | *"Scan existing capabilities for `<feature>` first"* | `feature-discovery` |
| **Review multi-file changes** | *"Run a pre-commit audit on my current changes"* | `code-reviewer` agent |
| **Approve & commit work** | *"Approved — close the change and commit"* | `close-change` (`commit-approved-change.sh`) |
| **Save a universal rule** | *"Save this rule to `agent-kit` and open a PR"* | `kit-evolver` (`open-kit-pr.sh`) |
| **Check / pull `agent-kit` updates** | *"Check for `agent-kit` updates"* | `scripts/sync-kit.sh` |
