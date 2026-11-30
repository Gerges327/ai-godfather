# Changelog

## v1.0.1 (2026-11-30)

- **The coach now does the work in the chat itself.** It used to write a prompt and ask the user to paste it, then paste Claude's reply back, into the same Claude. Now it only gives a prompt to copy when the work has to happen somewhere else (local files, a code repo, an image tool, a fresh chat).
- Quick pick and the Claude Code mentor follow the same rule. New scenario T34 checks it.

## v1.0.0 (2026-11-30)

First release.

- **Coach skill (`ai-godfather`)** for chat, Cowork and Claude Code: "Do it with me" from goal to finished work, decisions made for the user, a can/can't page with alternatives, 16 ready-made plans, progress cards to continue later, prompt coach, answer checks, steering, privacy, Claude Code mentor.
- **Claude Code mod:** usage band above the prompt (5-hour, weekly, context, cache), one-press tip chips, Lean token saving (`/lean suggest|auto|off`), `/meter`.
- **Browser extension** for a usage bar and one-click prompts on claude.ai.
- Desktop widget, classic status line and Lean hooks for older Claude Code.
- Tests, 33 eval scenarios with a runner, CI and tagged releases.
