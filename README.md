<p align="center">
  <img src="assets/banner.png" alt="AI Godfather: tell it what you want done. It picks everything and walks you there." width="100%">
</p>

<p align="center">
  <a href="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml"><img alt="Checks" src="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml/badge.svg"></a>
  <a href="https://github.com/Gerges327/ai-godfather/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Gerges327/ai-godfather?color=deb15c"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-4ade80"></a>
  <img alt="Works in Chat, Cowork and Claude Code" src="https://img.shields.io/badge/works%20in-Chat%20%C2%B7%20Cowork%20%C2%B7%20Claude%20Code-a78bfa">
  <img alt="Any language" src="https://img.shields.io/badge/language-any%20%C2%B7%20Arabic%20first-f5f1ec">
</p>

<p align="center">
  <b>Never used AI? Say what you want done. AI Godfather picks the settings, does the work with you step by step, and tells you exactly where to go when something has to happen outside the chat, until the job is finished.</b><br>
  Free and open source. In any language. With as little of your usage limit as possible.
</p>

<p align="center">
  <a href="#install-in-1-minute">Install</a> ·
  <a href="#what-it-does">What it does</a> ·
  <a href="#usage-bar-and-lean-claude-code">Usage bar &amp; Lean</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="README.ar.md">العربي</a> ·
  <a href="README.ja.md">日本語</a>
</p>

---

## Install in 1 minute

**One install, everywhere: chat, Cowork and Claude Code.**

1. Open [**Customize > Plugins**](https://claude.ai/customize/plugins) in claude.ai or the Claude desktop app.
2. Click **Add > Add marketplace** and type `Gerges327/ai-godfather`.
3. Add **AI Godfather**, and turn on **Sync automatically** for the marketplace so you always get the latest version.

**To use it, call it by name.** It stays out of your other chats:
- Web and desktop: type `/ai-godfather` and pick it, then your request.
- Phone (no `/` menu): start your message with **AI Godfather**, for example *"AI Godfather, help me write a CV"*.

It's saved to your account, so you don't install it again in each app ([how plugins work](https://claude.com/docs/plugins/overview)).

| Where | What you get |
|---|---|
| **Chat** (web, desktop, mobile) | The coach |
| **Cowork** | The coach |
| **Claude Code** (terminal, desktop Code tab, VS Code) | The coach. Add **AI Godfather Bar** too for the live usage bar, one-press tip chips and Lean token saving |

The bar and Lean are a separate plugin, **AI Godfather Bar**: they're a Claude Code mod, which only Claude Code draws, and chat ignores hooks ([platform support](https://claude.com/docs/plugins/platform-support)). Keeping the coach free of hooks means nothing can switch it off wherever it loads. In Claude Code: `/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather`. For a usage bar on claude.ai, add the [browser extension](#usage-bar-on-claudeai-chrome-edge).

### Updates

New versions reach you without reinstalling:
- **Added from claude.ai (recommended):** turn on **Sync automatically** once in Customize > Plugins for this marketplace, or press **Check for updates**. Claude Code then picks up the new version at its next start.
- **Installed in Claude Code with `/plugin`:** third-party marketplaces don't auto-update by default. Turn it on once: `/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update** ([how updates work](https://code.claude.com/docs/en/plugins/loading#when-auto-update-runs)).

<details>
<summary><b>Only use Claude Code? Or no "Add marketplace" option?</b></summary>

**Claude Code only:**

```
/plugin install ai-godfather --marketplace Gerges327/ai-godfather
/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather
```

The first is the coach, the second the usage bar and Lean. Confirm, choose **Install for you**, and type `/reload-plugins` if it asks. Older Claude Code: `/plugin marketplace add Gerges327/ai-godfather`, then `/plugin install ai-godfather@ai-godfather` and `/plugin install ai-godfather-bar@ai-godfather`. The bar and Lean need Claude Code 2.1.287+ (`claude update`). Third-party marketplaces don't auto-update by default: `/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update**.

**No marketplace option:** download `ai-godfather-plugin.zip` from [the latest release](https://github.com/Gerges327/ai-godfather/releases/latest) and use **Customize > Plugins > Add > Upload plugin**.

Use one way per account, not both, or you'll have two copies. The coach checks this before it offers to install anything.

</details>

## How it works

```mermaid
flowchart TD
    A["🗣️ You: I want to make a CV"] --> B["🎩 Coach asks only what it needs and picks the settings"]
    B --> C{"Can it be done in this chat?"}
    C -- "yes, most things" --> D["Coach does it right here"]
    C -- "no: your local files, code, an image tool" --> E["Coach tells you where to go and what to paste"]
    D --> F{"You: looks good?"}
    E --> F
    F -- "✅ yes" --> G["Next step"]
    F -- "🔧 almost" --> D
    G --> H["🏁 Done: a file, doc or slides"]
```

You answer a question or two and say what you think. The coach does the work in the chat, makes every choice for you with a one-line reason, and only hands you something to copy when the work has to happen somewhere else.

## What it does

| You say | AI Godfather |
|---|---|
| "I want to [anything]: a CV, a presentation, a logo, a video script, a business plan..." | **Do it with me**: one question, then it picks the settings and does the work right in the chat, checking each step with you until it's done. Multi-day goals get a progress card so you can continue later |
| "Where were we?" | **Continue** from your progress card, at the exact next step |
| "Can Claude make images / videos / ...?" | **Can it?**: a straight yes or no, and the best way or the best alternative |
| "Chat, Cowork or Code? Which model?" | **Quick pick**: one answer with the reason, what to tap, and when to change it |
| "Write me a prompt for..." | **Prompt coach**: ready to paste, built on [Anthropic's prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct) |
| "Is this answer right?" | **Check the answer**: what to verify, with prompts from [Anthropic's guide](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| "The reply isn't what I wanted" | **Steer**: the exact follow-up, and whether to edit, retry or start fresh |
| "I have a big goal" | **Plan it**: steps split between you and Claude ([AI Fluency](https://www.anthropic.com/ai-fluency/overview)) |
| "Teach me Claude Code" | **Claude Code mentor**: install to pro prompts, one stage at a time ([best practices](https://code.claude.com/docs/en/best-practices)) |
| "Why do I hit my limit so fast?" | **Checkup**: your top 3 causes and the 3 fixes to make first |
| "This chat is long" | **Fresh start**: a short handoff to paste into a new chat |
| "Is it safe to share this?" | **Stay safe**: privacy settings, incognito, connectors, high-stakes topics |

**16 ready-made plans:** CV · studying · social content · email · documents · spreadsheets · small business · app or website · presentation · logo or poster · video script · translation · interview prep · kids' homework (for parents) · business plan · learning a language.

**Sourced, not guessed:** every tip traces back to official Claude docs ([sources](plugins/ai-godfather/skills/ai-godfather/references/sources.md)), and CI rejects a tip without one. No made-up "save 80%" numbers.

## Usage bar and Lean (Claude Code)

<p align="center"><img src="assets/usage-band.png" alt="Layout of the usage band above Claude Code's prompt: 5-hour and weekly bars, context, cache time, and tip chips" width="100%"></p>

- **Always on screen:** 5-hour and weekly limits with reset times, context fill and how long the cache stays warm. Green under 60%, yellow under 85%, red above.
- **💡 Tips:** one press puts a ready prompt in your prompt box. Nothing is sent until you press Enter. Over 80%, the "start fresh" chip opens on its own.
- **Lean** goes where usage really goes, not just shorter prose (terse "caveman" replies measured about 8.5% fewer output tokens on real tasks, [JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/)):

| Layer | What Lean does | Source |
|---|---|---|
| Context | A `▶ /compact` chip when the history re-sent with every message gets big | [Costs](https://code.claude.com/docs/en/costs) |
| Cache | Warns (or asks, in auto) before a `/model` switch throws away a warm cache | [Prompt caching](https://code.claude.com/docs/en/prompt-caching) |
| Effort | A `▶ /effort medium` chip when `max`/`xhigh` is left on for routine work | [Best practices](https://code.claude.com/docs/en/best-practices) |
| Big outputs | Auto mode trims huge command output, keeps errors, saves the full copy | [Hooks](https://code.claude.com/docs/en/hooks) |
| Measure | `python3 scripts/lean.py ab` compares cost with and without Lean, plus a pass/fail check | [Headless](https://code.claude.com/docs/en/headless) |

`/lean suggest` (default: tips only) · `/lean auto` (also trims and asks) · `/lean off` · `/meter` hides the bar. Tips are drawn in Claude Code's interface; Claude never reads them, so they cost no tokens.

### Usage bar on claude.ai (Chrome, Edge)

1. Download `usage-bar-extension.zip` from [the latest release](https://github.com/Gerges327/ai-godfather/releases/latest) and unzip it.
2. Open `chrome://extensions` (or `edge://extensions`) and turn on **Developer mode**.
3. Click **Load unpacked**, choose the folder, and open claude.ai.

It reads the same numbers as Settings > Usage with your own session; nothing leaves your browser. Chrome installs in one click only from the Chrome Web Store ([source](https://developer.chrome.com/docs/extensions/how-to/distribute)); until it's listed there, Load unpacked is the way. Phones: community widget apps are listed [here](plugins/ai-godfather/skills/ai-godfather/references/usage-bar.md#phone-home-screen-widgets-third-party).

<details>
<summary><b>More: desktop widget, phone alerts, classic status line</b></summary>

- **Desktop widget:** `python3 plugins/ai-godfather-bar/scripts/usage_widget.py` shows a small always-on-top box, fed by the numbers the plugin saves to `~/.claude/ai-godfather/latest.json`.
- **Phone alerts at 50/80/95%:** put `{"ntfy_topic": "your-long-random-topic"}` in `~/.claude/ai-godfather/config.json`, or set it in the extension's options, and subscribe in the free [ntfy](https://ntfy.sh) app.
- **Older Claude Code:** `python3 plugins/ai-godfather-bar/scripts/install_statusline.py` adds a classic status line, and `python3 plugins/ai-godfather-bar/scripts/lean.py install` adds Lean as classic hooks.

</details>

## Try it

> /ai-godfather I'm new to Claude and I want to write a CV. Where do I start?

> AI Godfather، عايز أعمل لوجو لمحل الحلويات بتاعي

> /ai-godfather Teach me Claude Code. I've never used a terminal.

More: [tests/scenarios.md](tests/scenarios.md) (33 scenarios, run automatically with `python3 scripts/run_evals.py`).

## FAQ

<details>
<summary><b>Does it cost extra usage?</b></summary>

About 130 tokens per session for the skill's description (Claude Code's own `claude plugin details` figure). The coach loads its longer instructions only when you use it, and it keeps replies short. The bar and Lean tips cost nothing: Claude never sees them.
</details>

<details>
<summary><b>Is my data sent anywhere?</b></summary>

No. Everything runs in your Claude app, your Claude Code and your browser. The only network call is the optional ntfy phone alert, and only if you set a topic. See [SECURITY.md](SECURITY.md).
</details>

<details>
<summary><b>Is this made by Anthropic?</b></summary>

No. It's a free community project built on Anthropic's public documentation.
</details>

<details>
<summary><b>Something is outdated or wrong.</b></summary>

Claude changes often. Open an [issue](https://github.com/Gerges327/ai-godfather/issues/new/choose) with the official link that shows the change.
</details>

## Contributing

You don't need to code. Pick a [good first issue](https://github.com/Gerges327/ai-godfather/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and follow [Your first contribution in 10 minutes](docs/first-contribution.md): all in the browser. Translations, test reports from your device, new plans and sourced tips are the most useful help. More in [CONTRIBUTING.md](CONTRIBUTING.md).

## About

Built by [Gerges](https://github.com/Gerges327), who teaches people how to use Claude in Arabic. Community project, not affiliated with Anthropic. [MIT](LICENSE) · [Changelog](CHANGELOG.md)
