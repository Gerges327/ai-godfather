# Changelog

## v1.1.1 (2026-11-30)

- Corrected the explanation of the split, fixed the README navigation link, and the first-run setup no longer runs in cloud workspaces.

## v1.1.0 (2026-11-30)

- **Split into two plugins** in the same marketplace:
  - **AI Godfather** (`ai-godfather`): the coach, for chat, Cowork and Claude Code.
  - **AI Godfather Bar** (`ai-godfather-bar`): the usage bar, tip chips and Lean, Claude Code only.
- Why: in a Claude session the whole plugin entry was switched off, with a message that it "comes with hooks other than the ones this session registered". Only Claude Code draws a mod and chat ignores hooks, so the coach now carries no hooks at all and nothing in it can trigger that.
- The coach now offers to install AI Godfather Bar in Claude Code.

## v1.0.2 (2026-11-30)

- **Runs only when you call it.** The coach no longer loads in ordinary chats. Call it with `/ai-godfather` (web, desktop, Claude Code) or by starting a message with "AI Godfather" (phone).
- Shows as **AI Godfather** in menus (`displayName`).
- READMEs explain how to get updates automatically (Sync automatically on claude.ai, Enable auto-update in Claude Code).
- CI blocks a plugin change without a version bump, so installs always receive fixes.
- Evals call the coach by name; new scenarios T35–T36 check it stays out of ordinary chats.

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
