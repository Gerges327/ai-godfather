# AI Godfather for Claude 🎩

**Never used AI? Tell it what you want done, and it takes you there.** A free, open-source coach that picks where to work, which settings to use and the exact words to send, then stays with you, reading each reply, until the job is finished. In any language, with as little of your limit as possible. In Claude Code, one install also adds a live usage bar, one-press tip chips and Lean token saving, all starting by themselves.

[العربي ⬇️](README.ar.md)

---

## Why

You're in the middle of something and Claude says you've hit your limit. Or you're paying for Claude Code and getting half-working results. Most people were never shown how to use it well. Usage depends on message length, attachments, conversation length, tools like Research and web search, the model and effort level, and multi-step tasks ([Claude Help Center](https://support.claude.com/en/articles/9797557)). Results depend on how you ask.

This project packs Anthropic's own guidance into a coach that sits inside your chat.

## What the skill does

Ask Claude in plain words, in your language:

| You say | It does |
|---|---|
| "I want to [anything]: a CV, a presentation, a logo, a video script, a business plan..." | **Do it with me**: one question, then it chooses the place, model, effort and features for you, writes the first prompt, reads each reply with you (good / fix it with this message / start fresh) and moves to the next step until it's done. Multi-day goals get a progress card so you can continue later |
| "Can Claude make images / videos / ...?" | **Can it?**: a straight yes or no, and the best way or the best alternative |
| "I'm new, I want to do X. Where do I start?" | **Guide**: a few simple questions, then where to work (Chat, tasks on your computer, or Code), the model, effort and thinking settings, and your first 3 steps |
| "Teach me Claude Code" / "help me do X with Claude Code" | **Claude Code mentor**: install, setup, CLAUDE.md, and a pro-level prompt for your task with a check to run, one step at a time ([Anthropic best practices](https://code.claude.com/docs/en/best-practices)) |
| "Write me a prompt for..." / "improve this prompt" | **Prompt coach**: a ready-to-paste prompt built on [Anthropic's prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct) |
| "Why do I hit my limit so fast?" | **Checkup**: your top 3 causes and the 3 changes to make first |
| "How can I always see my usage?" | **Usage meter**: the right meter for your device (see below) |
| "This chat is long, move it to a new one" | **Fresh start**: a short handoff to paste into a new chat |
| "Is this answer right?" | **Check the answer**: what to verify, plus paste-ready prompts from [Anthropic's guide](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| "The reply isn't what I wanted" | **Steer**: the exact follow-up message to send, and whether to edit, retry or start fresh |
| "I have a big goal, where do I begin?" | **Plan it**: steps split between you and Claude, based on [Anthropic's AI Fluency framework](https://www.anthropic.com/ai-fluency/overview), plus ready-made plans (CV, studying, content, email, documents, data, small business) |
| "Is it safe to share this?" | **Stay safe**: privacy settings, incognito chats, connectors and high-stakes topics, from Anthropic's official pages |

The skill also points out features you might not know about (Projects, artifacts, file creation, styles, memory, Research, connectors) when they fit your goal.

Every tip traces back to official Claude docs ([sources](plugins/ai-godfather/skills/ai-godfather/references/sources.md)). CI rejects tips without a source. No made-up "save 80%" numbers.

## Install (once, for everything)

### Recommended: add it to your Claude account → chat, Cowork and Claude Code

1. Open [**Customize > Plugins**](https://claude.ai/customize/plugins) in claude.ai or the Claude desktop app.
2. Click **Add > Add marketplace** and enter `Gerges327/ai-godfather`.
3. Add the **ai-godfather** plugin.

It's saved to your account, so it works in chat (web, desktop, mobile), in Cowork, and in Claude Code without installing again ([source](https://claude.com/docs/plugins/overview)). In Claude Code it arrives at the next session start; type `/reload-plugins` once if it's already open.

| Where | What you get |
|---|---|
| Chat (web, desktop, mobile) | The coach. For a usage bar on claude.ai, add the [browser extension](#usage-meters-always-see-your-5-hour-and-weekly-usage) |
| Cowork | The coach |
| Claude Code (terminal, desktop Code tab, VS Code) | Everything: the coach, the usage bar above the prompt, 💡 tip chips, Lean |

The bar and Lean are a Claude Code mod, and mods run only in Claude Code; chat and Cowork load the plugin's skill ([source](https://claude.com/docs/plugins/platform-support)).

No marketplace option? Download `ai-godfather-plugin.zip` from [Releases](../../releases) and use **Add > Upload plugin** on the same page.

### Only use Claude Code?

```
/plugin install ai-godfather --marketplace Gerges327/ai-godfather
```

Confirm adding the marketplace, then choose **Install for you** (type `/reload-plugins` if it asks). Older Claude Code: `/plugin marketplace add Gerges327/ai-godfather`, then `/plugin install ai-godfather@ai-godfather`. The bar and Lean need Claude Code 2.1.287 or later (`claude update`). Updates: third-party marketplaces don't auto-update by default; turn it on in `/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update**.

Use one way per account, not both, or you'll have two copies. The coach checks this before offering to install anything.

Then just ask, or type `/ai-godfather`.

## Usage meters: always see your 5-hour and weekly usage

Claude shares one limit across chat, the desktop app and Claude Code, so each meter shows your total.

| Where | What | How |
|---|---|---|
| **Claude Code** | Bar above the prompt: 5h, 7d, context, cache | Comes with the plugin |
| **Web (Chrome, Edge)** | Small bar on claude.ai, bottom-right, with 💡 one-click prompts | The browser extension (below) |
| **Computer desktop** | Floating always-on-top widget | `python3 scripts/usage_widget.py` in the plugin folder |
| **iPhone / Android** | Home-screen widget | Community apps: [see the list](plugins/ai-godfather/skills/ai-godfather/references/usage-bar.md#phone-home-screen-widgets-third-party) |

```
5h ▓▓▓░░░░░ 32% ↻2h 05m · 7d ▓░░░░░░░ 18% ↻3d 4h · ctx 41% · cache 52m   💡 Tips
```

Green under 60%, yellow under 85%, red above. Over 80%, a notice appears and the "start fresh" chip opens on its own.

**Web extension:**

1. Download `usage-bar-extension.zip` from [Releases](../../releases) and unzip it.
2. Open `chrome://extensions` (or `edge://extensions`) and turn on **Developer mode**.
3. Click **Load unpacked** and choose the unzipped folder.
4. Open claude.ai. Click the bar to collapse it. Optional alerts are in the extension's options.

Chrome installs extensions in one click only from the Chrome Web Store ([source](https://developer.chrome.com/docs/extensions/how-to/distribute)). Until the extension is listed there, Load unpacked is the way. The extension reads the same numbers as Settings > Usage, using your own session. Nothing leaves your browser. That data isn't documented by Anthropic, so if claude.ai changes it, the bar shows "couldn't read" until we update it.

**Optional phone alerts at 50%, 80% and 95%:** put `{"ntfy_topic": "your-long-random-topic"}` in `~/.claude/ai-godfather/config.json` (Claude Code), or set the topic in the extension options. Then subscribe to that topic in the free [ntfy](https://ntfy.sh) app.

## Lean: spend fewer tokens in Claude Code without hurting results

Terse "caveman" replies only shrink the visible prose. Independent tests on real coding tasks measured about 8.5% fewer output tokens ([JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/)), because most of an agent's work is code, tool calls and context, not prose. Lean goes after where usage really goes:

| Layer | What it does | Source |
|---|---|---|
| Context | A `▶ /compact` chip when the history every message re-sends gets big | [Costs](https://code.claude.com/docs/en/costs) |
| Cache | Warns (or asks, in auto) before a `/model` switch throws away a warm cache; the bar shows minutes left | [Prompt caching](https://code.claude.com/docs/en/prompt-caching) |
| Effort | A `▶ /effort medium` chip when you leave `max`/`xhigh` on for routine work | [Best practices](https://code.claude.com/docs/en/best-practices) |
| Big outputs | Auto mode trims huge command output (errors kept, full copy saved to disk) | [Hooks](https://code.claude.com/docs/en/hooks) |
| Concise style | `/output-style concise`: result first, warnings and errors kept complete | [Output styles](https://code.claude.com/docs/en/output-styles) |
| Measure | `python3 scripts/lean.py ab` runs a task with and without Lean and compares cost plus a pass/fail check | [Headless](https://code.claude.com/docs/en/headless) |

**Two modes, you choose:** `/lean suggest` (default: tips, you decide) or `/lean auto` (also trims and asks). `/lean off` pauses it.

Tips are drawn in Claude Code's interface (a notice and a chip). Claude never reads them, so they cost no tokens.

**On claude.ai (web):** the extension's 💡 button gives the same one-click prompts. Clicking puts the text in the chat box; nothing is sent until you press Enter.

## Try it

> I'm new to Claude and I want to write a CV. Where do I start?

> Teach me Claude Code. I've never used a terminal.

More test prompts: [tests/scenarios.md](tests/scenarios.md).

## Contributing

You don't need to code. The most useful contributions are translations, tested examples, test reports on your device, and sourced tips. Developers: Firefox port, Safari, widget polish. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and issues labeled [`good first issue`](../../issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

## Maintainer

Built by [Gerges](https://github.com/Gerges327), who teaches people how to use Claude in Arabic

Not affiliated with Anthropic. Claude changes often; if something is outdated, open an issue.

## License

[MIT](LICENSE)
