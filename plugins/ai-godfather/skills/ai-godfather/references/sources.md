# Sources

Checked on 2026-11-25. Claude changes often. If a source no longer says this, open an "Outdated tip" issue.

- **S1**: Usage limit best practices: https://support.claude.com/en/articles/9797557
  Factors: message length, file attachment size, conversation length, tool usage (Research, web search), model choice, effort level, artifacts, multi-step tasks. Project content is cached and counts less when reused. Plan conversations, be specific, combine questions, use chat search and memory on paid plans.
- **S2**: How do usage and length limits work?: https://support.claude.com/en/articles/11647753
  Paid plans have a 5-hour session limit and weekly limits. claude.ai, Claude Code and Claude Desktop count towards the same limit. Settings > Usage shows usage and time remaining under Current session.
- **S3**: Manage costs effectively (Claude Code): https://code.claude.com/docs/en/costs
  `/usage` breakdown and recommendations, `f` to fix, `/context`, `/insights`, `/clear`, `/compact`, `/model`, `/effort`, MCP overhead, CLAUDE.md under 200 lines, subagents, plan mode, cache misses after breaks.
- **S4**: Use skills in Claude: https://support.claude.com/en/articles/12512180
  Skills are on Free, Pro, Max, Team and Enterprise and need code execution. Upload a ZIP in Customize > Skills. Skills enabled in Claude also load in Claude Code with the same account.
- **S5**: Prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct
  Be explicit, ask for action, explain why, the colleague test, 3–5 examples in tags, XML tags, role, long documents above the query, quotes first, say what to do instead of what not to do, numbered steps, success criteria, self-checks.
- **S6**: Change the model, effort and thinking settings: https://support.claude.com/en/articles/8664678
  The model menu next to send controls model, effort and thinking. Changes apply from the next response. Higher effort is more thorough but uses more. Low and Medium suit routine tasks and stretch usage. Thinking and effort are separate. Some models always think; lower the effort there.
- **S7**: Claude Cowork and Chat are one Claude: https://support.claude.com/en/articles/16761823
  A combined experience rolling out, starting with Pro and Max on web, desktop and mobile. If you still see separate Chat and Cowork options, you don't have it yet. Tasks using local files need Claude Desktop open. Longer agentic tasks generally use more.
- **S8**: Navigating the Claude desktop app: Chat, Cowork, Code: https://claude.com/resources/tutorials/navigating-the-claude-desktop-app (and https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork)
  Chat works on web, desktop and mobile. Cowork runs on your computer across files, browser and tools, for non-technical knowledge work. Code is a full dev environment, for Pro, Max, Team and Enterprise. Same models everywhere.
- **S9**: Customize your status line (Claude Code): https://code.claude.com/docs/en/statusline
  `rate_limits.five_hour` and `seven_day` with `used_percentage` and `resets_at`, for Pro and Max subscribers, after the first API response. Configure `statusLine` in `~/.claude/settings.json`.
- **S11**: Best practices for Claude Code: https://code.claude.com/docs/en/best-practices
  Tell Claude what it can't see, specific prompts, interview-to-SPEC.md, keep CLAUDE.md short (/init, /doctor, CLAUDE.local.md), give a check to run plus evidence, Stop hooks, deny rules and hooks for hard rules, effort levels and ultrathink, permission modes and auto mode, subagent costs, /clear, /compact, Esc, /rewind, /code-review, /verify, worktrees, unattended-run checklist, old advice to drop.
- **S12**: Claude Code quickstart: https://code.claude.com/docs/en/quickstart
  Install commands per OS, `claude --version`, login, first prompts, Shift+Tab, key commands, Git for Windows note, other surfaces (web, desktop, IDE).
- **S13**: Claude is providing incorrect or misleading responses: https://support.claude.com/en/articles/8525154
  Claude can hallucinate, including authoritative-sounding quotes. Don't use it as your only source, scrutinize high-stakes advice, review cited sources with web search, report with thumbs down.
- **S14**: Reduce hallucinations: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
  Allow "I don't know", direct quotes first for long documents, cite claims and retract unsupported ones, restrict to provided documents, iterative refinement. Reduces hallucinations without eliminating them.
- **S15**: Anthropic Help Center (artifacts and forking): editing a previous message creates a new conversation branch. Also: https://github.com/anthropics/claude-code/issues/25554 (normal chat has retry and edit-to-branch).
- **S16**: Potts & Sudhof, "A paradox of AI fluency" (2026): https://arxiv.org/html/2604.25905v1
  Novice users tend to passively accept AI plans and answers. Fluent users iterate, refine goals and critically assess outputs, and steer when things go off track.
- **S17**: Anthropic AI Fluency course: https://www.anthropic.com/ai-fluency/overview
  The 4Ds (Delegation, Description, Discernment, Diligence) and the three modes (Automation, Augmentation, Agency).
- **S18**: What are projects?: https://support.claude.com/en/articles/9517075-what-are-projects
  Workspaces with chat history, a knowledge base and custom instructions. "Projects are available to all users, including those with free Claude accounts." "Free users can create a maximum of five projects." Expanded knowledge (RAG) on paid plans; sharing on Team and Enterprise.
- **S19**: What are artifacts?: https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them
  Standalone content beside the chat (documents, code, websites, diagrams, dashboards, tools). All plans. Needs "Create and edit files". Private until shared.
- **S20**: Create and edit files with Claude: https://support.claude.com/en/articles/12111783
  Excel, Word, PowerPoint and PDF. "Code execution and file creation is available to all Claude users (Free, Pro, Max, Ultra, Team, and Enterprise)", on by default. Toggle: Settings > Capabilities > "Code execution and file creation" ("Create and edit files" in the updated layout). Watch the chat and stop it if data is used unexpectedly.
- **S21**: Understanding Claude's personalization features: https://support.claude.com/en/articles/10185728
  Profile preferences (account-wide), project instructions, styles (how replies are formatted and delivered), past chat search.
- **S22**: Chat search and memory: https://support.claude.com/en/articles/11817273
  Search past chats on paid plans. Memory can be viewed, edited or turned off. Incognito chats (all plans) aren't saved to memory or history.
- **S23**: When to use web search, extended thinking and Research: https://support.claude.com/en/articles/11095361
  Web search for quick current facts; extended thinking for complex reasoning without the web; Research for comprehensive multi-source gathering.
- **S24**: Use connectors: https://support.claude.com/en/articles/11176164
  Claude accesses apps with your permissions and may modify data. Only connect services you trust and need, review the access requested, disconnect unused ones.
- **S25**: Change your privacy settings: https://privacy.claude.com/en/articles/12109829
  Settings > Privacy > Help improve Claude. Turning it off stops new chats being used for future training.
- **S26**: Updates to Consumer Terms and Privacy Policy (Aug 28, 2025): https://www.anthropic.com/news/updates-to-our-consumer-terms
  Up to five years of retention if you allow training, otherwise 30 days. Deleted chats aren't used for future training.
- **S27**: Output styles (Claude Code): https://code.claude.com/docs/en/output-styles
  Built-in Concise: result first, no preamble, narration or recap; full detail when asked; error reports, failing tests, security warnings and destructive-action confirmations stay complete. Style instructions add input tokens, reduced by caching.
- **S28**: How Claude Code uses prompt caching: https://code.claude.com/docs/en/prompt-caching
  Full context re-sent each request; prefix caching; invalidation by model switch, MCP changes, compaction, expiry; effort changes keep the cache on 5.5 models with API key or subscription; 1-hour main-conversation TTL on a subscription within plan usage; /rewind returns to a cached prefix.
- **S29**: Hooks reference (Claude Code): https://code.claude.com/docs/en/hooks
  `systemMessage` is shown to the user, not to Claude; `additionalContext` goes into the conversation; PostToolUse `updatedToolOutput` (Bash shape: stdout, stderr, interrupted, isImage); PreModelSwitch input (context_tokens, prompt_cache_warm, estimated_cache_write_usd) and allow/deny/ask.
- **S30**: Pricing: https://platform.claude.com/docs/en/about-claude/pricing
  Output is 5× input on current models; cache reads 0.05× (Opus/Sonnet 5.5) or 0.1× (Haiku 5.5).
- **S31**: Caveman "Honest numbers": https://raw.githubusercontent.com/JuliusBrussee/caveman/main/docs/HONEST-NUMBERS.md
  Output-only mechanism; 0% input reduction; vs "Answer concisely" median 3% (caveman) / 35% (ultracave); its rules add input tokens; cases where it loses.
- **S32**: JetBrains benchmark of Caveman: https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/
  8.5% fewer output tokens on 86 real coding tasks, no measurable quality loss.
- **S10**: Choosing a Claude model and effort level in Claude Code: https://claude.com/blog/claude-model-and-effort-level-in-claude-code
  Smaller models for routine tasks, larger for complex or ambiguous ones. Start with default effort and tune it as a general preference.

- **S33**: Claude Code mods (plugins that draw in the interface; `$.session.usage()` rate limits, `$.prompt.fill`): https://code.claude.com/docs/en/plugins/mods/reference
- **S34**: Distribute Chrome extensions: https://developer.chrome.com/docs/extensions/how-to/distribute
  Only extensions hosted on and signed by the Chrome Web Store can be installed directly by users; developer mode's "Load unpacked" is the way to run one that isn't listed.
- **S35**: Can Claude produce images?: https://support.claude.com/en/articles/9002504-can-claude-produce-images
  Claude doesn't generate photos or illustrations like image tools do. It can build diagrams, charts and interactive visuals in the chat (HTML/SVG, beta on web and desktop) and can view and analyse images you upload.
- **S36**: What are artifacts and how do I use them? (current): https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them
  Docs, Slides and Design templates on every plan, Free included; Dashboards on paid plans; Motion (MP4) on Team and Enterprise. Needs "Cloud code execution and file creation" in Settings > Capabilities. Start from the Artifacts tab or ask in any chat. Docs export to Word, PDF, Markdown, Google Docs; Slides to PowerPoint, PDF, Google Slides.
- **S37**: Enable and use web search: https://support.claude.com/en/articles/10684626
  Turn it on with "+" (lower left) > Web search. With the new Claude experience there's no toggle: Claude searches when it helps. Free users can use it within their usual limits; on Team and Enterprise an Owner must enable it for the workspace first. Web search and fetch count toward usage.
- **S38**: Use voice mode: https://support.claude.com/en/articles/11101966-use-voice-mode
  All plans, on mobile, desktop and web; works best on the phone. Counts toward usage limits. In Cowork and Code there's dictation, not voice mode.
- **S39**: Get started with Claude in Chrome: https://support.claude.com/en/articles/12012173
  Paid plans. Claude reads, clicks and fills forms on websites. Chrome only, not other Chromium browsers or phones. Review the safety article first.
- **S40**: Get started with Claude: https://support.claude.com/en/articles/8114491-get-started-with-claude
  You must be at least 18 to use Claude. Talk to it naturally, like a coworker.
- **S41**: Use research on Claude: https://support.claude.com/en/articles/11088861
  Research is for paid plans (Pro, Max, Team, Enterprise) on web, desktop and mobile. It can use up limits faster because it pulls many sources.
