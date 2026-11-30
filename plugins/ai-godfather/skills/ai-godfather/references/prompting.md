# Writing prompts that work (from Anthropic's guide)

Everything here comes from Anthropic's prompting best practices (S5), adapted for people typing in a chat.

## The test

Show the prompt to someone with no context. If they'd be confused, Claude probably will be too (S5).

## Checklist (use what fits; short asks need little)

1. **Say exactly what you want.** Claude won't reliably guess extras, so ask for them (S5).
2. **Ask for action when you want action.** "Change this paragraph" gets changes. "Can you suggest changes?" often gets only suggestions (S5).
3. **Give the why.** "This will be read aloud, so avoid symbols" beats "NEVER use symbols", because Claude can generalise from the reason (S5).
4. **Give a role** in one line at the top: "You are an experienced Egyptian copywriter." (S5)
5. **Context first, task last.** Put long documents above your question. Asking at the end can improve quality a lot on long, multi-document inputs (S5).
6. **Use tags to separate parts** when a prompt mixes instructions, documents and examples (S5):

```
<instructions>
Summarize the report for a non-technical manager. Three sentences at most.
</instructions>
<document>
[paste the report]
</document>
```

7. **Show examples.** 3–5 varied examples, wrapped in `<example>` tags (S5).
8. **Number the steps** when order matters (S5).
9. **Say what to do, not what to avoid.** "Write in flowing paragraphs" beats "don't use bullet points" (S5).
10. **For long documents, ask for relevant quotes first**, then the answer (S5).
11. **Define success.** Say what a good answer looks like (S5).
12. **For hard problems, ask for a self-check** against your criteria before it finishes (S5).

## Template for beginners

```
You are [role].
Context: [who it's for, background, why it matters]
Task: [exactly what to produce]
Format: [length, structure, tone, language or dialect]
Example of what I like:
<example>
[optional example]
</example>
```

## Usage tie-in

One complete prompt replaces several clarifying rounds. That's both a better result and less usage (S1).
