# Always seeing your usage, on every device

Ask which device they use, then give only that device's steps.

## Official, everywhere: Settings > Usage

Paid plans have a session limit that resets every five hours and weekly limits. **Settings > Usage** shows how much is used and the time left (S2). Chat, Claude Code and the desktop app all share the same limit (S2), so any meter below shows your total.

## Claude Code (terminal, desktop app, VS Code): the AI Godfather Bar plugin ✅ official data

Claude Code gives plugins the 5-hour and weekly percentages and reset times for Pro and Max, after the first reply in a session (S33).

- Install once in Claude Code: `/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather`, confirm, choose **Install for you** (type `/reload-plugins` if it asks). It's a separate plugin from the coach because it only runs in Claude Code. If this skill runs inside Claude Code, it offers to do this for you.
- The bar sits above the prompt (in VS Code it's a line above the prompt box): 5h, 7d, context fill, and how long the cache stays warm. `💡 Tips` opens one-press chips that put a ready prompt in the box. Nothing is sent until you press Enter.
- `/meter` hides or shows it. Needs Claude Code 2.1.287 or later (`claude --version`; update with `claude update`).
- Over 80% of a limit, a notice appears and the "start fresh" chip opens on its own.

Older Claude Code, or a classic status line instead: `python3 scripts/install_statusline.py` from the AI Godfather Bar plugin folder (backs up your settings; `--uninstall` removes it).

## Web (Chrome / Edge): usage bar on claude.ai (this project)

1. Download `usage-bar-extension.zip` from the project's Releases page and unzip it.
2. Open `chrome://extensions` (or `edge://extensions`) and turn on **Developer mode**.
3. Click **Load unpacked** and choose the unzipped folder.
4. Open claude.ai. A small bar appears at the bottom right. Click it to collapse it.

Chrome only installs extensions from the Chrome Web Store or in Developer mode (S34). When the project is listed in the store, it becomes one click: **Add to Chrome**.

It reads the same numbers as Settings > Usage, using your own logged-in session. Nothing leaves your browser. claude.ai doesn't document this data, so if it changes, the bar shows "couldn't read" until the extension is updated.

## Computer desktop: floating widget (this project)

1. Use Claude Code with the AI Godfather Bar plugin (or the classic status line) once. Both save the latest numbers to `~/.claude/ai-godfather/latest.json`.
2. Run `python3 scripts/usage_widget.py` from the AI Godfather Bar plugin folder. A small always-on-top box shows your 5-hour and weekly usage. Drag it to move it; right-click to close it.
3. It shows how old the numbers are. They refresh whenever Claude Code replies.

Prefer an app? Third-party menu-bar apps exist (for example Usage for Claude on Mac).

## Phone: home-screen widgets (third-party)

The official Claude widget only has chat, camera and voice buttons. It doesn't show usage. Community apps do:

- **Android**: *Limits for Claude* (open source, github.com/Tattanu/limits-for-claude): rings, batteries or bars on the home screen. Also *ClaudeMeter*.
- **iPhone**: *Limi* (free; home and lock screen widgets), *Usage for Claude + ChatGPT*, *CUStats Go* (paid). Open-source option: *claude-usage-iOS-widget* (a Scriptable widget, needs a computer running Claude Code).

Before installing any of them, tell the user:

- They're not from Anthropic. Prefer open-source ones and check reviews.
- Only sign in through Claude's own login page. Never type your Claude password into a third-party app.
- If an app asks for more than usage data, don't use it.
