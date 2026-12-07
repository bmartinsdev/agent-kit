---
name: close-change
description: >-
  Finalizes and commits an approved task after the user reviews and approves the
  changes. Crafts a Conventional Commit message and executes the sanctioned
  commit script (respecting already-staged files if present).
---

# Close Change & Approved Commit Workflow

Use this skill **only** after the user explicitly approves the completed work or asks to commit/close the change. Raw `git add`, `git commit`, and `git push` are blocked by `pre-tool-guard.sh`.

## Step 1: Confirm Approval & Commit

Run `commit-approved-change.sh` from the workspace root:
```bash
~/.gemini/config/plugins/agent-kit/skills/close-change/scripts/commit-approved-change.sh "<type(scope): concise summary>" "<optional multi-line bulleted body>"
```
- If files are **already staged** in git, `commit-approved-change.sh` commits only the staged index (unless `--all` is passed).
- If **nothing is staged**, it stages the working tree (`git add -A`) and creates the commit, triggering any repository pre-commit hooks.
- If untracked stray artifacts (`.db`, `.log`, `.tmp`, `test-*.ts`) are present, it aborts before staging so they are never committed accidentally.
