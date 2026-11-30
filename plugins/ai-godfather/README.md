# ai-godfather (Claude Code plugin)

Install it once and everything starts by itself:

- **Usage bar above the prompt**: 5-hour and weekly limits with reset times, context fill, and how long the prompt cache stays warm. Data comes from Claude Code itself (Pro and Max show the limit bars after the first reply).
- **💡 Tips**: one press puts a ready prompt in the prompt box (start fresh, shorter answers, check this answer, improve my request). Nothing is sent until you press Enter.
- **Lean**: token-saving tips as chips, such as `▶ /compact` when the context gets big. `/lean auto` also trims huge command output (errors kept, full copy saved) and asks before a costly `/model` switch. Tips are interface only, so Claude never reads them.
- **The ai-godfather skill**: a step-by-step coach for beginners, in any language. Call it by name: type `/ai-godfather` (or `/ai-godfather:ai-godfather` in Claude Code), or start a message with "AI Godfather". It doesn't load in other chats.

## Install

```
/plugin install ai-godfather --marketplace Gerges327/ai-godfather
```

Confirm, choose **Install for you**, and type `/reload-plugins` if it asks. Older Claude Code: `/plugin marketplace add Gerges327/ai-godfather`, then `/plugin install ai-godfather@ai-godfather`.

Requires Claude Code 2.1.287 or later for the bar and Lean (`claude --version`, update with `claude update`). The skill works on any version.

## Commands

| Command | What it does |
|---|---|
| `/lean` | Show the Lean mode |
| `/lean suggest` | Tips only (default) |
| `/lean auto` | Tips + trims huge output + asks before a costly model switch |
| `/lean off` | Pause Lean |
| `/meter` | Hide or show the usage bar |

## Optional extras (in `scripts/`)

- `usage_widget.py`: a small always-on-top desktop window with your 5-hour and weekly usage. It reads the numbers this plugin saves to `~/.claude/ai-godfather/latest.json`.
- `install_statusline.py`: a classic status line for older Claude Code versions.
- `lean.py`: Lean as classic hooks for older versions, plus `lean.py ab` to measure Lean on your own task.

Phone alerts: put `{"ntfy_topic": "your-random-topic"}` in `~/.claude/ai-godfather/config.json` and subscribe to that topic in the ntfy app.

## Privacy

Everything stays on your computer. The plugin makes no network calls unless you set an ntfy topic.

MIT license.
