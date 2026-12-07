---
name: feature-discovery
description: >-
  Pre-code feature discovery and requirement alignment. Scans existing routes,
  components, modules, and specs first to prevent duplicate work, then clarifies
  ambiguous product or UX decisions with targeted questions.
---

# Feature Discovery & Requirement Alignment

Use this skill before implementing a new feature when scope, UX, or existing codebase coverage is unclear.

## Step 1: Scan Existing Capabilities First

Run the stack-agnostic scanner from the workspace root:
```bash
~/.gemini/config/plugins/agent-kit/skills/feature-discovery/scripts/scan-existing-capabilities.sh
```
Read the relevant existing files so you reuse existing primitives instead of duplicating them.

## Step 2: Clarify Only What Is Ambiguous

Summarize what already exists, then use `ask_question` (with a `(Recommended)` default option) only for genuinely open product, UX, or architecture choices before writing code.
