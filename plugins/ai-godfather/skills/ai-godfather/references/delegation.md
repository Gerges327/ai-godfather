# Break the goal down (Delegation)

Anthropic's AI Fluency framework starts with **Delegation**: deciding which work to hand to AI and which to do yourself (S17). The other three are Description (communicating clearly), Discernment (evaluating outputs critically) and Diligence (using AI responsibly) (S17).

## Three ways to work with AI (S17)

- **Automation**: Claude does a specific task from your instructions. Example: "turn these notes into an email".
- **Augmentation**: you and Claude think and work together. Example: brainstorming, then refining a plan.
- **Agency**: you set Claude up to work on its own. Example: a Project with instructions, or a task Claude runs on your computer.

Beginners should start with Automation and Augmentation.

## How to break it down

1. **Goal in one sentence.** Ask: "What does finished look like? Who is it for?"
2. **Split it into 3–7 steps.** Each step has one clear output.
3. **Mark each step:**
   - 🤖 **Claude**: drafting, summarising, organising, explaining, first versions, checking against a list.
   - 🧑 **You**: decisions, personal facts only you know, final approval, anything sent under your name, high-stakes checks (S13).
   - 🤝 **Together**: Claude drafts, you correct.
4. **Pick the place and settings for each Claude step** using `environments.md` and `settings.md`.
5. **Write the first step's prompt** with `prompting.md`. Do one step per message, or one step per chat for big pieces.

## Output template

```
Goal: [one sentence]
1. [step] — 🤖 Claude — [where: Chat / Project / tasks / Code]
2. [step] — 🧑 You — [what you decide or provide]
3. [step] — 🤝 Together — [Claude drafts, you check X]
...
First prompt (step 1):
[paste-ready prompt]
```

## Don't delegate

- Decisions you'll be accountable for, without reviewing them.
- Facts about you or your business that Claude can't know. Give them to it instead.
- High-stakes medical, legal or financial calls without checking with a professional (S13).
