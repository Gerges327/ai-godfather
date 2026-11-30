# AI Godfather Bar (Claude Code only)

Adds to Claude Code:

- **A usage bar above the prompt**: 5-hour and weekly limits with reset times, context fill, and how long the prompt cache stays warm. The data comes from Claude Code itself (the limit bars need Pro or Max, after the first reply).
- **💡 Tips**: one press puts a ready prompt in the prompt box (ask the coach, start fresh, shorter answers, check this answer, improve my request). Nothing is sent until you press Enter.
- **Lean**: token-saving tips as chips, such as `▶ /compact` when the context gets big. `/lean auto` also trims huge command output (errors kept, full copy saved) and asks before a costly `/model` switch. Claude never reads the tips, so they cost no tokens.

It's a separate plugin from the AI Godfather coach because it's a Claude Code mod: only Claude Code draws it, and keeping the coach free of hooks means nothing can switch the coach off wherever it loads.

## Install

```
/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather
```

Confirm, choose **Install for you**, and type `/reload-plugins` if it asks. Needs Claude Code 2.1.287 or later (`claude update`). For updates: `/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update**.

## Commands

| Command | What it does |
|---|---|
| `/lean` | Show the Lean mode |
| `/lean suggest` | Tips only (default) |
| `/lean auto` | Tips + trims huge output + asks before a costly model switch |
| `/lean off` | Pause Lean |
| `/meter` | Hide or show the usage bar |

## Extras in `scripts/`

- `usage_widget.py`: a small always-on-top desktop window fed by the numbers this plugin saves to `~/.claude/ai-godfather/latest.json`.
- `install_statusline.py`: a classic status line for older Claude Code.
- `lean.py`: Lean as classic hooks for older Claude Code, plus `lean.py ab` to measure Lean on your own task.

Phone alerts: put `{"ntfy_topic": "your-random-topic"}` in `~/.claude/ai-godfather/config.json` and subscribe to that topic in the ntfy app.

## Data

Everything stays on your computer. No network calls unless you set an ntfy topic.

MIT license.
