# breathe-with-claude

A Claude Code hook that displays a calming breathing circle while you wait for Claude to respond.

![breathing circle](https://img.shields.io/badge/inhale-exhale-4a90d9)

## What it does

When you submit a prompt to Claude Code, a centered breathing circle appears on your screen. The circle smoothly expands and contracts on a 5-second cycle to guide your breathing while you wait. When Claude needs your input (permission prompts, finished responding), the circle disappears.

## Requirements

- macOS (uses Tkinter, which comes with Python on macOS)
- Python 3
- Claude Code

## Installation

1. Copy the hook files to your Claude hooks directory:

```bash
mkdir -p ~/.claude/hooks
cp breathing-circle.py show-breathing.sh hide-breathing.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh ~/.claude/hooks/*.py
```

2. Add the hooks configuration to your `~/.claude/settings.json`. If you already have a settings file, merge the `hooks` section from `hooks.json` into it. If not:

```bash
cp hooks.json ~/.claude/settings.json
```

3. Restart Claude Code.

## How it works

The hook uses these Claude Code events:

| Event | Action |
|-------|--------|
| `UserPromptSubmit` | Show breathing circle |
| `PreToolUse` | Show breathing circle (after permission granted) |
| `PostToolUse` | Show breathing circle |
| `PermissionRequest` | Hide breathing circle (so you can see the prompt) |
| `Stop` | Hide breathing circle |

## Customization

Edit `breathing-circle.py` to customize:

```python
MIN_RADIUS = 80          # Minimum circle size
MAX_RADIUS = 240         # Maximum circle size
BREATH_CYCLE_MS = 5000   # Breath cycle duration (ms)
WINDOW_SIZE = 600        # Window dimensions
BG_COLOR = "#1a1a2e"     # Background color
CIRCLE_COLOR = "#4a90d9" # Circle color
```

## Manual controls

- **Click** anywhere on the circle to close it
- **Escape** key also closes it

## License

MIT
