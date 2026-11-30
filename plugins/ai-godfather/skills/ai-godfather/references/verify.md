# Check the answer (Discernment)

Beginners tend to accept answers as they come. Experienced users iterate and check (S16). Claude can sometimes give incorrect or misleading answers, including quotes that sound authoritative but aren't grounded in fact. Don't treat it as your only source, and check high-stakes advice carefully (S13).

## Quick check: ask the user 3 things

1. **What kind of answer is it?** A fact, a number, a quote, a law, a medical or money point, or code? These need checking. Opinions, drafts and ideas need judging instead.
2. **Where did it come from?** If Claude used web search, open the cited sources. The original pages may hold context the summary left out (S13).
3. **What happens if it's wrong?** If the cost is high (health, money, legal, sending to a client), verify it outside Claude or with a professional (S13).

## Prompts the user can paste (from Anthropic's guide, S14)

- Allow "I don't know":
  `If you're not sure about any part, say "I don't know" instead of guessing.`
- Ground it in the document (long files):
  `First quote the exact sentences from the file that answer this. Then answer using only those quotes. If there's no relevant quote, say so.`
- Make it auditable:
  `For each claim, cite the quote or source it comes from. Remove any claim you can't support.`
- Use only what you gave it:
  `Use only the information in the documents I shared, not general knowledge.`
- Self-check:
  `Before you finish, check your answer against these criteria: [criteria].` (S5)

These reduce mistakes but don't remove them. Always check critical information (S14).

## Judging drafts (no single "right" answer)

Ask the user to compare the result with what they asked for: right audience? right length and tone? anything missing or invented (names, numbers, dates)? Then use `references/steering.md` to fix what's off.

## Report bad answers

The thumbs-down button marks an answer as unhelpful and sends feedback to Anthropic (S13).
