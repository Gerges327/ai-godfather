#!/usr/bin/env bash
# Builds release files in dist/:
#   ai-godfather-plugin.zip   -> claude.ai / desktop: Customize > Plugins > Add > Upload plugin
#                                (only if "Add marketplace" with Gerges327/ai-godfather isn't an option)
#   ai-godfather.zip          -> the coach skill alone: Customize > Skills > Upload a skill
#   usage-bar-extension.zip   -> unzip, then "Load unpacked" in chrome://extensions
set -euo pipefail
cd "$(dirname "$0")/.."

PLUGIN=plugins/ai-godfather
python3 scripts/check_skill.py "$PLUGIN/skills/ai-godfather"

mkdir -p dist
rm -f dist/ai-godfather-plugin.zip dist/ai-godfather.zip dist/usage-bar-extension.zip
# The plugin zip holds the folder's contents, so exactly one .claude-plugin/plugin.json sits at its root.
(cd "$PLUGIN" && zip -qr ../../dist/ai-godfather-plugin.zip . -x '*.DS_Store' -x '*__pycache__*')
# The bar is a Claude Code mod: install it with /plugin, not as an upload.
(cd "$PLUGIN/skills" && zip -qr ../../../dist/ai-godfather.zip ai-godfather -x '*.DS_Store')
(cd extension && zip -qr ../dist/usage-bar-extension.zip . -x '*.DS_Store')
echo "Built dist/ai-godfather-plugin.zip, dist/ai-godfather.zip and dist/usage-bar-extension.zip"
