#!/bin/sh
# Install PAL-Agent git hooks into this clone's .git/hooks/.
# Usage: sh scripts/install-hooks.sh
set -e
ROOT=$(git rev-parse --show-toplevel)
cp "$ROOT/scripts/hooks/pre-commit" "$ROOT/.git/hooks/pre-commit"
chmod +x "$ROOT/.git/hooks/pre-commit"
echo "✓ installed: .git/hooks/pre-commit"
