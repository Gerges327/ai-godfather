# Claude Code users

Claude Code already has strong built-in tools. Point users to them instead of guessing.

Start with:

1. `/usage`: on Pro, Max, Team and Enterprise it shows what counts against plan limits (skills, subagents, plugins, MCP servers) with recommendations. When the footer shows `f to fix`, pressing `f` applies the ones it can. (S3)
2. `/context`: shows what fills the context window right now. (S3)
3. `/insights`: a report on how they work, with suggestions. It costs usage itself, so it's an occasional checkup, not a daily habit. (S3)
4. The AI Godfather Bar plugin's bar above the prompt: 5-hour and weekly limits, context fill and cache time, always on screen. `/lean` turns token-saving tips on or off. (S33)

Habits, from the official cost guide (S3):

- `/clear` between unrelated tasks. Use `/rename` first so `/resume` can find the session later.
- `/compact <what to keep>` when continuity matters. Compacting a big context is itself a big request. `/clear` costs nothing.
- Match the model to the task. Reserve the strongest model for hard reasoning.
- Lower effort with `/effort` for simple tasks.
- Turn off unused MCP servers in `/mcp`. Prefer CLI tools like `gh` when they exist.
- Keep CLAUDE.md short (the guide suggests under 200 lines). Move workflow-specific instructions into skills, which load only when needed.
- Hand verbose work (test runs, logs, docs fetching) to subagents so only a summary returns.
- Use plan mode for complex tasks. Press Escape early when it heads the wrong way.
- Coming back after a long break misses the cache and reprocesses the full context.

Usage is shared: chat, Claude Code and desktop draw from the same limit. (S2)
