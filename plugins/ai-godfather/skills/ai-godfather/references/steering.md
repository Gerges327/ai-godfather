# The answer isn't right: what to say next

Fluent users steer. When the AI goes off track, they notice and correct it as they go (S16).

## Step 1: Name what's wrong (pick one)

| Problem | What to send |
|---|---|
| Too long or too short | `Make it [N] sentences / about [N] words. Keep [the part to keep].` |
| Wrong tone | `Rewrite in a [friendly / formal / Egyptian Arabic] tone for [audience]. Keep the content.` |
| Too generic | `Make it specific to [my situation]. Here are the details: [details].` |
| Missed something | `You left out [X]. Add it in [where].` |
| Made something up | `[X] isn't correct. The real value is [Y]. Fix it and don't add facts I didn't give you.` |
| Wrong format | `Give it as [a table / bullet list / email / numbered steps].` |
| Not what I meant | `I meant [goal], not [what it did]. Here's an example of what I want: [example].` |

Rules from Anthropic's guide (S5):

- Say what to do, not only what to avoid.
- Give the reason: "it's for a 30-second voice-over, so keep sentences short".
- Ask for action: "Change it" gets changes; "Can you suggest...?" often gets only suggestions.

## Step 2: Fix the message, not the chat

- **Edit your earlier message** when the first request was unclear. Going back and editing a previous message creates a new branch of the conversation (S15). That's cleaner than piling corrections on top.
- **Retry** when the request was fine and you just want another version.
- **Keep one good part:** `Keep paragraph 2 exactly. Rewrite only paragraph 3.`

## Step 3: Know when to start over

After two failed corrections, stop correcting. Start a new chat with one better message that includes what you learned. The same advice applies in Claude Code (`/clear` and re-prompt) (S11). Use Fresh start mode to carry over what matters.

## Explore before you build

If the user isn't sure what they want, have Claude interview them first: `Ask me questions one at a time until you understand exactly what I need, then summarize it before writing anything.` (Adapted from S11.)
