# Security

AI Godfather runs on your own machine and in your own browser:

- **The Claude Code mod** in the AI Godfather Bar plugin (`plugins/ai-godfather-bar/hooks/`) runs inside Claude Code. It reads usage figures Claude Code gives it, writes small files under `~/.claude/ai-godfather/`, and in `/lean auto` can shorten Bash output before Claude reads it. It makes no network calls unless you set an ntfy topic.
- **The browser extension** (`extension/`) runs on claude.ai only. It reads your usage with your own logged-in session and keeps everything in your browser, except the optional ntfy alert you set yourself.
- **The skill** is instructions only. In Claude Code it may run `claude plugin list`, `claude plugin marketplace add Gerges327/ai-godfather` and `claude plugin install ai-godfather-bar@ai-godfather`, and it tells you before it does.

## Reporting a vulnerability

Please don't open a public issue for a security problem. Use **[Report a vulnerability](https://github.com/Gerges327/ai-godfather/security/advisories/new)** on this repository (GitHub private vulnerability reporting). Include what you found, how to reproduce it, and which part is affected (mod, extension, scripts or skill).

You'll get a reply as soon as the maintainer sees it. Fixes ship as a new release.
