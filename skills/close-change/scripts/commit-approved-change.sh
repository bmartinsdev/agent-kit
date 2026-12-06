#!/usr/bin/env bash
set -e

STAGE_ALL=false
if [ "${1:-}" = "--all" ]; then
  STAGE_ALL=true
  shift
fi

TITLE="${1:-}"
BODY="${2:-}"

if [ -z "$TITLE" ]; then
  echo "[!] Error: Commit title is required."
  echo "    Usage: commit-approved-change.sh [--all] \"<type(scope): summary>\" \"[optional body]\""
  exit 1
fi

WORKSPACE_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$WORKSPACE_ROOT"

echo "=== 🏁 Agent-Kit Close-Change Commit Runner ==="
echo "Workspace: $WORKSPACE_ROOT"

if [ -z "$(git status --porcelain)" ]; then
  echo "[i] Working tree is already clean. Nothing to commit."
  exit 0
fi

# Check if files are already staged in the index
HAS_STAGED=false
if ! git diff --cached --quiet; then
  HAS_STAGED=true
fi

if [ "$HAS_STAGED" = true ] && [ "$STAGE_ALL" = false ]; then
  echo "1. Staged changes detected — committing staged files only (pass --all to stage everything)."
else
  STRAY=$(git status --porcelain | awk '{print $2}' | grep -E '\.(db|db-shm|db-wal|log|tmp)$|(^|/)test-.*\.(ts|js)$' || true)
  if [ -n "$STRAY" ]; then
    echo "[!] Aborting: stray artifacts found in working tree:"
    echo "$STRAY" | sed 's/^/    - /'
    echo "    Clean them up or stage intended files manually before running close-change."
    exit 1
  fi
  echo "1. Staging approved working tree changes..."
  git add -A
fi

echo "2. Creating commit (running repository pre-commit hooks)..."
if [ -n "$BODY" ]; then
  git commit -m "$TITLE" -m "$BODY"
else
  git commit -m "$TITLE"
fi

echo "3. Commit created successfully:"
git log -n 1 --stat
