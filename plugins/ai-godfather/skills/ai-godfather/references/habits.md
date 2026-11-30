# Habits catalogue: cause, fix, source

Each row is something that makes usage run out faster, the fix, and where the claim comes from.
Sources are in `sources.md`. Impact is a rough ranking, not a measurement.

| # | Cause | Why it costs usage | Fix | Impact | Source |
|---|---|---|---|---|---|
| H1 | One endless chat for everything | Each new message carries the whole conversation | Start a new chat per topic. Use Fresh start to carry over what matters | Biggest | S1, S2 |
| H2 | Big attachments re-uploaded again and again | Attachment size counts. Repeated uploads add the same content again | Put files you reuse in a Project, where content is cached and counts less | Big | S1 |
| H3 | Research or web search for everything | Tool use counts against usage | Use them only when the answer needs fresh info | Big | S1 |
| H4 | Strongest model and max effort for simple tasks | Model choice and effort level affect usage | Lighter model or lower effort for everyday tasks | Medium–big | S1, S2 |
| H5 | Many small back-and-forth messages | More turns, each carrying the history | Plan first. Put related questions and context in one message | Medium | S1 |
| H6 | Vague asks ("make it better") | Leads to clarifying rounds and redo | Say audience, format, length and the exact target | Medium | S1 |
| H7 | Regenerating many times instead of steering | Each retry is a full new answer | Say what to change in one message instead | Medium | S1 (multi-step and length) |
| H8 | Asking for very long outputs you then trim | Long answers cost more | Ask for the length you need | Small–medium | S1 (message length) |
| H9 | Repeating background in every chat | Same context sent again each time | Paid plans: Projects, memory, and asking Claude to search past chats | Small–medium | S1 |
| H10 | Using Claude Code heavily while also chatting | Chat, Claude Code and desktop share one limit | Plan heavy coding sessions. See `claude-code.md` | Context | S2 |

## Adding a row (contributors)

- One cause per row.
- Every row needs a source ID from `sources.md`, or a reproducible test in `examples/`.
- Impact words only: Biggest, Big, Medium, Small. No percentages.
