#!/usr/bin/env bash
set -e

ROOT_DIR="${1:-$(pwd)}"
cd "$ROOT_DIR"

echo "=== 🧭 Existing Capabilities Scanner ==="
echo "Workspace: $ROOT_DIR"
echo ""

echo "--- 1. Pages & Routes ---"
find src/pages src/app -maxdepth 4 -type f \( -name "*.astro" -o -name "page.*" -o -name "route.*" \) 2>/dev/null | sort | sed 's/^/  - /' || true

echo ""
echo "--- 2. UI Components ---"
find src/components src/app/components -maxdepth 3 -type f 2>/dev/null | sort | sed 's/^/  - /' || true

echo ""
echo "--- 3. Backend / Modules ---"
find cmd internal src/daemon src/server src/api -maxdepth 3 -type f 2>/dev/null | sort | sed 's/^/  - /' || true

echo ""
echo "--- 4. Specs & Docs ---"
find docs tasks -maxdepth 2 -type f -name "*.md" 2>/dev/null | sort | sed 's/^/  - /' || true
