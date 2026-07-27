#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STATUSLINE_PATH="$SCRIPT_DIR/statusline.py"
SETTINGS_PATH="$HOME/.claude/settings.json"

chmod +x "$STATUSLINE_PATH"

mkdir -p "$(dirname "$SETTINGS_PATH")"
[ -f "$SETTINGS_PATH" ] || echo '{}' > "$SETTINGS_PATH"

python3 - "$SETTINGS_PATH" "$STATUSLINE_PATH" <<'EOF'
import json
import sys

settings_path, statusline_path = sys.argv[1], sys.argv[2]

with open(settings_path) as f:
    settings = json.load(f)

settings['statusLine'] = {
    'type': 'command',
    'command': statusline_path,
}

with open(settings_path, 'w') as f:
    json.dump(settings, f, indent=2)
    f.write('\n')
EOF

echo "Installed statusline: $STATUSLINE_PATH"
echo "Updated: $SETTINGS_PATH"
