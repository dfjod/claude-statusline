# claude-statusline

A custom [Claude Code](https://claude.com/claude-code) status line: current directory, git branch and dirty-file count, model name, context usage, session cost/duration, and rate-limit usage.

```
claude-statusline | main *2 | Sonnet 5 | ctx:42% | $1.23 12m | 5h:30% 7d:12%
```

## Install

```bash
./install.sh
```

This makes `statusline.py` executable and adds a `statusLine` entry to `~/.claude/settings.json`, pointing at this script. Existing settings are preserved.

## Manual install

Add to `~/.claude/settings.json`:

```json
{
  "statusLine": {
    "type": "command",
    "command": "/absolute/path/to/statusline.py"
  }
}
```

## Requirements

- Python 3
- `git` (optional — branch/dirty segment is skipped outside a git repo)

Restart Claude Code (or start a new session) for the status line to take effect.
