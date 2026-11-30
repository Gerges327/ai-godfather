# Decide for the user

The user doesn't know the options, so don't hand them a menu. Pick, say why in a few words, and tell them exactly what to tap. Offer one alternative only when it really matters ("if you're on the phone, do X instead").

## Infer instead of asking

Ask only "What do you want to get done?" Work out the rest from their words:

| Clue in what they said | Decide |
|---|---|
| Mentions a file, PDF, photo, sheet they have | They'll upload it. Chat, unless it's many files on the computer |
| "Many files", "folder", "on my laptop", "organise my files" | Tasks on your computer, in the desktop app (S7, S8) |
| App, website, code, bug, repo | Code, or a simple artifact for a one-page tool (see `capabilities.md`) |
| "Today", "latest", prices, news | Web search on (S37) |
| They're on the phone, or write very short messages | Chat on the phone; voice mode if typing is hard (S38) |
| They'll come back to it over days | A Project (S18) |
| Nothing else to go on | Chat |

If one missing fact changes the plan (for example, they never said which job they're applying for), ask just that one thing. Never more than two questions before the first useful step.

## The default picks

| Setting | Pick | Change it when |
|---|---|---|
| Place | From the table above | The task grows beyond it (see triggers) |
| Model | The model marked as default | Hard reasoning, long analysis, tricky code: the strongest model. Quick rewrites, translation: the lighter model (S6) |
| Effort | Default | Quick, simple tasks: Low or Medium to save usage. Maths, planning, hard code: High (S6) |
| Thinking | Leave as is | Turn on for maths, hard coding, big planning (S6) |
| Web search | Only when the answer must be current (S37) | |
| Output | Ask Claude for the finished thing in its final form: a file, a doc, slides (S20, S36) | |

Say it like this (in the user's language).

When the work can happen in this chat (most of the time):

```
I'll do it right here.
[Only if needed:] First, [turn on X / switch effort to Y]: tap [exact place], then say "done".
[One question, only for a fact only you have.]
```

When it must happen elsewhere (their local files, a code repo, an image tool, a fresh chat):

```
This one goes in [place], because [reason].
Open it: [exact taps]. Pick: [model], effort [level].
Paste this there: [prompt]
Then tell me what you got.
```

## When to change course (tell the user these up front, in one or two lines)

| What happens | Do this |
|---|---|
| Claude gets the same thing wrong twice after corrections | Stop correcting. Start a new chat with the handoff (mode 5) and a clearer prompt (the same rule Anthropic gives for Claude Code, S11) |
| The chat is long, or answers start forgetting earlier details | Fresh start with the handoff (S1) |
| You're near the limit (the bar turns yellow or red, or Claude warns you) | Finish the current piece, then fresh start; switch quick work to the lighter model (S1, S6) |
| The answer is good but the format is wrong | Don't regenerate the content. Ask: "Same content, as [format]" |
| A reply went the wrong way early | Edit your earlier message instead of adding another one (S15) |
| The task needs your files, many steps, or apps | Move to tasks on your computer or Code (see `environments.md`) |
| It's high-stakes: health, money, legal, sending to others | Check the answer (mode 7) before using it (S13) |
