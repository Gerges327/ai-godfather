# Lean: save tokens without hurting results

## Where usage really goes (tell the user this first)

- Every Claude Code request re-sends the full context: system prompt, project context, every earlier message and tool result. Prompt caching re-reads the unchanged part at the cached rate (S28).
- Output costs 5× input on current models. Cache reads cost a small fraction of input (S30). Thinking is billed as output, and the effort level is the main control for how much Claude thinks (S3, S11).
- Anything that changes the start of the request rebuilds the cache: switching model, connecting or removing an MCP server, compaction, coming back after the cache expired (S28).
- Terse "caveman" wording only shrinks visible prose. It doesn't touch input, context, files or thinking (S31). Independent tests on real coding tasks measured an 8.5% output-token saving with no measurable quality loss (S32). Against a plain "answer concisely" instruction the gain was small (S31).

So the big wins are context, cache and effort. Short prose is a small extra.

## The Lean layers (Claude Code)

1. **Concise style**: the built-in Concise output style leads with the result and drops intros, narration and recaps. It still gives full detail when you ask, and keeps error reports, failing tests, security warnings and destructive-action confirmations complete (S27).
2. **Right effort**: routine work on the default; `/effort high` or `xhigh` for tricky bugs; `low` for quick back-and-forth; `max` only for hard problems you run without watching. Use `ultrathink` for a single deep turn (S11). On Opus 5.5, Sonnet 5.5 and Haiku 5.5 with a subscription, changing effort keeps the cache (S28).
3. **Protect the cache**: pick the model and effort at the start of a session, and don't switch models mid-task (S28). On a subscription the main conversation's cache lasts about an hour (S28).
4. **Keep context small**: `/clear` between unrelated tasks. `/compact <what to keep>` at natural breaks. `/rewind` to abandon a wrong path, because it returns to an already cached prefix (S28).
5. **Shrink what Claude reads**: filter long test and log output before Claude sees it (S3). Keep CLAUDE.md short (S11).
6. **Measure**: `/usage` shows what used your limits, with recommendations (S3). `python3 scripts/lean.py ab` runs the same task with and without Lean, then compares cost and a pass/fail check.

## In Claude Code (the AI Godfather Bar plugin)

Lean starts in **suggest** mode as soon as the AI Godfather Bar plugin is installed (`/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather`). Nothing else to set up.

```
/lean           show the current mode
/lean suggest   tips only, you decide (default)
/lean auto      also trims huge command output (errors kept, full copy saved) and asks before a costly /model switch
/lean off       pause
```

- Tips show as a notice and a chip above the prompt, such as `▶ /compact`. One press puts the command in the prompt box; you press Enter.
- Tips are interface only: Claude never reads them, so they cost no tokens. The only thing Lean changes in what Claude reads is a trimmed command output, which is shorter than the original (S33).
- For shorter replies too, type `/output-style concise` once (or `/config` > Output style). It keeps error reports, failing tests and warnings complete (S27).

Older Claude Code (before 2.1.287): `python3 scripts/lean.py install --concise` from the AI Godfather Bar plugin folder adds the same tips as classic hooks. `python3 scripts/lean.py uninstall` removes them. Both versions read the same mode file.

## Web (claude.ai)

The usage-bar extension has a 💡 button with one-click prompts (start fresh, shorter answers, check this answer, improve my request). Clicking puts the text in the chat box. Nothing is sent until you press Enter. Above 80% of a limit, the "start fresh" chip opens on its own.

## Chat apps (web, desktop, mobile) without the extension

Pick a concise response style in Claude's style options (S21). Use Fresh start mode when a chat gets long (S1).

## Never

- Don't shorten code, commands, error text, numbers, warnings or the user's own prompt.
- Don't lower effort for work that's hard, risky or hard to undo.
