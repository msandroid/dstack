#!/usr/bin/env bash
# Re-fetches every source under docs/coreai/ (Apple docs, coreai-torch, coreai-optimization, WWDC26, coreai-models).
# Usage: docs/coreai/_tools/refresh.sh [path/to/coreai-models checkout]
set -euo pipefail

TOOLS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$TOOLS")"
SRC="${1:-}"

echo "==> Apple Developer: Core AI framework"
rm -rf "$ROOT/apple-developer/framework"
python3 "$TOOLS/crawl_docc.py" /documentation/coreai "$ROOT/apple-developer/framework" 2
python3 "$TOOLS/fetch_extras.py" apple-index "$ROOT"

echo "==> Apple Developer: related pages"
python3 "$TOOLS/fetch_extras.py" apple-related "$ROOT"

echo "==> coreai-torch (Sphinx sources)"
python3 "$TOOLS/fetch_extras.py" coreai-torch "$ROOT"

echo "==> coreai-optimization (.html.md)"
python3 "$TOOLS/fetch_extras.py" coreai-optimization "$ROOT"

echo "==> WWDC26 sessions"
python3 "$TOOLS/fetch_extras.py" wwdc26 "$ROOT"

echo "==> apple/coreai-models"
if [[ -z "$SRC" ]]; then
  SRC="$(mktemp -d)/coreai-models"
  git clone --depth 1 -q https://github.com/apple/coreai-models.git "$SRC"
fi
DEST="$ROOT/coreai-models"
rm -rf "$DEST" && mkdir -p "$DEST/models" "$DEST/skills"
cp "$SRC/README.md" "$SRC/AGENTS.md" "$SRC/CONTRIBUTING.md" "$SRC/LICENSE" "$DEST/"
cp "$SRC/models/README.md" "$DEST/models/README.md"
for m in "$SRC"/models/*/README.md; do cp "$m" "$DEST/models/$(basename "$(dirname "$m")").md"; done
cp -R "$SRC"/skills/skills/* "$DEST/skills/"
echo "coreai-models @ $(git -C "$SRC" rev-parse --short HEAD)"
