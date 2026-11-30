# Claude Code mentor: take a beginner by the hand

## How to mentor

1. Find their stage below: not installed, installed but never used, or using it but not getting good results.
2. Give one stage at a time, with exact commands to copy. Ask them to paste the result before the next step.
3. For each real task, turn their goal into a Claude Code prompt using Stage 3: specific target, files with `@`, what "done" looks like, and a check to run. Show it in a code block so they learn the shape. If you are already running in their Claude Code session, then do the task with them right away; don't ask them to paste it back to you.
4. Tell them the effort and permission mode to use for that task, and the one thing to watch for (press `Esc` if it drifts; after two failed corrections, `/clear` and re-prompt).
5. When something goes wrong, ask for the exact error text, then diagnose before suggesting a fix.

Based on Anthropic's Claude Code docs: best practices (S11), quickstart (S12), costs (S3) and model config (S10).
Teach one stage at a time. Before moving on, ask the user to paste what they see. Explain every term the first time.

## Stage 0: Pick where to run it

- Never used a terminal? Use the **Code tab in the Claude desktop app** (Pro, Max, Team or Enterprise) or Claude Code on the web (S8, S12). Same Claude Code underneath, no terminal needed.
- Comfortable with a terminal, or using VS Code or JetBrains? Use the CLI or the IDE extension (S12).
- Needs: a Claude subscription (Pro, Max, Team or Enterprise), a Console account, or a supported cloud provider (S12).

## Stage 1: Install and first run (terminal path)

Ask which system they use, then give ONE command (S12):

- macOS, Linux, WSL: `curl -fsSL https://claude.ai/install.sh | bash`
- Windows PowerShell (prompt shows `PS C:\`): `irm https://claude.ai/install.ps1 | iex`
- Windows CMD: `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd`
- On native Windows, install Git for Windows so Claude Code can use Bash (S12).

Then:

1. Open a NEW terminal and run `claude --version`. It should print a version. If it says `claude` isn't found, follow "Fix your PATH" in the docs (S12).
2. `cd` into the project folder, then run `claude`. Log in in the browser when asked (S12).
3. First safe prompts: `what does this project do?`, then `explain the folder structure` (S12).
4. Teach the keys: `Shift+Tab` changes the permission mode, `Esc` stops Claude, `/` lists commands, `/help` shows help (S11, S12).

## Stage 2: Set up the project once

1. Run `/init` to create a starting `CLAUDE.md`, then mostly delete lines. Keep it under about 200 lines (S11).
2. CLAUDE.md should only hold what Claude can't find by reading the code: the exact test, build and lint commands, misleading parts of the code, team decisions, and anything you've corrected twice (S11).
3. Personal preferences go in `CLAUDE.local.md`, added to `.gitignore` (S11).
4. Run `/doctor` later to get suggested cuts (S11).
5. Use git. Ask Claude to commit working states. Checkpoints don't cover files changed only by Bash commands, so git is the real safety net (S11).

## Stage 3: The work loop (every task)

1. **Not sure what you want yet?** Ask Claude to interview you: `Interview me until you could write the spec, then write it to SPEC.md.` Then start a fresh session to build from it (S11).
2. **Write a specific prompt:** name the file, describe the symptom, and say what "fixed" or "done" looks like (S11).
   - Weak: `fix the login bug`
   - Strong: `users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it` (S11)
3. **Hand things over instead of describing them:** `@path/to/file` includes a file, and you can paste a screenshot of the error or the design (S11).
4. **Want the full version?** Say `be ambitious` plus the extras: empty and error states, edge cases (S11).
5. **Give it a check to run.** End with `run the tests after, and keep going until they pass` (S11). Ask for evidence: the command it ran and the output (S11).
6. **Watch the first minute.** Press `Esc` the moment it drifts (S11).
7. **Two failed corrections?** Run `/clear` and write one better prompt that includes what you learned. Don't send a third correction (S11).
8. **Undo:** `/rewind`, or `Esc` twice on an empty prompt, rolls back code, conversation or both (S11).
9. **Review:** `/code-review` reviews the diff in a fresh subagent. `/verify` builds and runs the app to check it (S11).

## Stage 4: Settings that matter

- **Effort** (`/effort`): the default is medium, fine for everyday work. Use `high` or `xhigh` for tricky bugs and flaky tests, `low` for quick back-and-forth, and `max` only for hard problems run without you. Put `ultrathink` in one prompt for a single deep turn (S11).
- **Model** (`/model`): the default handles most coding well. A cheaper model fits routine work (S11).
- **Permission mode** (`Shift+Tab`): auto mode is the default in terminal and VS Code. A classifier reviews risky actions. Manual asks before every edit (S11).
- **Rules that must never break** ("never read .env", "don't touch migrations") belong in deny rules or hooks, not in CLAUDE.md. Claude can decide a CLAUDE.md line doesn't apply (S11).

## Stage 5: Save usage (see `claude-code.md`)

`/clear` between unrelated tasks, `/compact <what to keep>`, `/usage` to see where usage goes, and turn off unused MCP servers in `/mcp` (S3, S11).

## Stage 6: Going further (only when they ask)

- Team procedures as skills in `.claude/skills/<name>/SKILL.md` (S11).
- Hooks for formatters and checks (`/hooks`). You can ask Claude: `write a hook that blocks edits to the migrations folder` (S11).
- Connect tools: prefer a CLI like `gh`. Otherwise use MCP with `claude mcp add` (S11).
- Parallel work: `claude -w <name>` starts a session in its own worktree (S11).
- Before any unattended run: done is defined, it can check itself, access is limited, there's a turn or spend cap, and a person approves the result (S11).

## Old advice to drop (S11)

- ALL CAPS or IMPORTANT in instructions: current models follow plain wording. Make true rules hooks instead.
- "think harder" or "be thorough": effort is the real control. `ultrathink` still works for one turn.
- "keep going, don't be lazy": it causes over-work. Give a check to pass instead.
