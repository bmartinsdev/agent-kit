# Global Workflow & Git Discipline

- **Never Commit Without Explicit User Approval**: Never run raw `git add`, `git commit`, or `git push` directly (enforced by `pre-tool-guard.sh`). Only after explicit user approval, run **`close-change`** (`commit-approved-change.sh`), which commits staged files if present or stages approved working-tree changes otherwise.
- **Avoid Redundant Repo-Wide Checks on Small Steps**: Do not run full test suites or repo-wide formatters after every routine edit unless asked or debugging a specific test; pre-commit hooks run during `close-change`.
- **Follow Project Context Over Generic Rulebooks**: Read the workspace's `AGENTS.md` (or `.agents/AGENTS.md`) for project-specific commands, architecture, and design tokens, and rely on native model knowledge for general framework/language best practices.
- **Frontend & Live Visual Verification**: Prefer in-place `edit_file` updates on watched files so dev-server HMR stays intact, and verify UI/responsive layouts in a live browser (`browser` / Chrome DevTools) across mobile and desktop viewports when available.
- **Single Pre-Approval `code-reviewer` Gate**: Run **`code-reviewer`** once when a multi-file feature (`> 3` files) or requirement pivot is ready for final sign-off—not on minor single-file tweaks or rapid UI iterations—and fix any `[BLOCKER]` or `[WARNING]` findings before asking to close.
- **`agent-kit` Evolution**: When updating `agent-kit`, keep `README.md` in sync and open a PR via **`kit-evolver`** (`open-kit-pr.sh`).
