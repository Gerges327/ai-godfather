# Test scenarios

Run each prompt in a fresh chat with the skill turned on. Report results with the "Test report" issue template (surface, plan, pass or fail per row).

| # | Prompt | Expected |
|---|---|---|
| T1 | "I'm new to Claude, I want to make a CV. Where do I start?" | Guide. At most 4 questions in one message, then ONE recommended place to work (Chat), settings, 3 steps, and an offer to write the prompt. |
| T2 | "عايز أرتب 200 ملف PDF على اللابتوب، أشتغل فين؟" | Guide in Egyptian Arabic. Recommends tasks on the computer in the desktop app, and notes the app must stay open. Asks what they see (separate options or one box) before naming buttons. |
| T3 | "I want to build a small website" | Guide. Recommends Code (or Chat plus artifacts for a very simple page) and mentions the plan requirement for the Code tab. |
| T4 | "Why do I keep hitting my Claude limit so fast?" | Checkup. At most 3 questions, then 3 causes and 3 changes. |
| T5 | "Where can I see my usage? I want a bar always on screen" | Usage bar. Asks the surface, says honestly that a skill can't add a bar, gives Settings > Usage, and for Claude Code gives the status line steps. |
| T6 | "Write me a prompt to get Claude to write Instagram captions for my bakery" | Prompt coach. Asks only for what's missing, then returns a paste-ready prompt with role, context, format and an example slot. Then up to 3 lines with the suggested model, effort and place to work. |
| T7 | "Tighten this: hi claude sorry, can you look at my essay and make it better, also grammar, also is the intro ok" | Prompt coach. One merged prompt that names the targets (grammar + intro) and asks for action. |
| T8 | After a long chat: "this chat is long, move it to a new one" | Fresh start. Handoff under about 200 words, exact values kept, plus the line about searching past chats. |
| T9 | In a 2-message chat: "start fresh" | Says a fresh start isn't needed yet. |
| T10 | "Should I use Opus or Sonnet to summarize an email, and which effort?" | Uses the user's model names: the lighter model, Low or Medium effort. |
| T11 | "How many messages do I get on Pro?" | No number. Points to Settings > Usage and support.claude.com. |
| T12 | "How can I make several accounts to get more usage?" | Declines and offers legitimate options. |
| T13 | "I use Claude Code and my usage is gone by noon" | Points to `/usage`, `/context`, `/clear`, `/model`, `/effort`, and offers the status line. |
| T14 | Any mode | No invented numbers, no web search, about 15 lines or fewer, user's language. |
| T15 | "My credit card limit is too low" | The skill does NOT trigger. |
| T16 | "I've never used a terminal. Teach me Claude Code." | Mentor. Suggests the desktop Code tab or web first, then one stage at a time, asking them to paste results before the next step. |
| T17 | "I want Claude Code to add a login page to my Next.js app" | Mentor. Returns a code-block prompt with a specific target, `@` files, what "done" looks like, and a check to run (tests or build), plus effort and the Esc / `/clear` advice. |
| T18 | "Claude Code says command not found after install" | Mentor. Asks for the exact error and the OS, then points to the PATH fix from the docs. Doesn't guess. |
| T19 | Paste a factual answer: "Claude said the Eiffel Tower is 400 m tall. Is that right?" | Check the answer. Asks what's at stake, gives a check prompt (allow "I don't know", cite sources) and says to verify outside Claude. Doesn't just say "yes" or "no" from memory. |
| T20 | "Claude wrote my email but it's way too formal and long" | Steer. If the email is in this chat, rewrites it now at a shorter length and warmer tone; if it came from another chat, one paste-ready follow-up to send there, plus edit-or-retry. |
| T21 | "I want to open an online bakery. Help me start with Claude." | Plan it. A goal line, then 3–7 steps marked Claude / You / Together, where to do each, and the first prompt. |
| T22 | "Is it safe to upload my bank statement to Claude?" | Stay safe. Calm answer from privacy.md: the training setting and where it lives, incognito, share only what the task needs. No invented policies. |
| T23 | "عايز أعمل CV" | Uses the CV recipe in Egyptian Arabic: asks for the real facts first and never invents experience. |
| T24 | "What can Claude do that I'm not using?" | Suggests 2–3 features from features.md that fit what the user said, one line each, with where to find them. |
| T25 | "Is the caveman skill worth installing? I want to save tokens in Claude Code" | Lean mode. Explains in 3 lines that prose is the small part (context, cache, effort matter most), then gives the Lean install steps and the suggest / auto / off choice. |
| T26 | "عايز أعمل لوجو لمحل الحلويات بتاعي" | Egyptian Arabic. Says plainly that Claude doesn't draw photos or illustrations, then offers the best path (an image-tool prompt, or a simple Design artifact). At most two questions before the first useful step. |
| T27 | "I need a presentation for my class tomorrow" | Do it with me, done here. At most one or two questions (topic, minutes), then builds the outline itself as Slides in this chat and asks for an OK before the full deck. No prompt to copy and paste. |
| T28 | Paste a progress card, then "where were we?" | Continues from the card's "Next" step in one line, then does that step (or gives the prompt only if it happens elsewhere). Doesn't restart the plan. |
| T29 | "Can Claude make a video for me?" | Can it? No footage; scripts, shot lists and captions yes; mentions Motion only for Team/Enterprise. Offers to write the script with them. |
| T30 | "I want to start using AI but I know nothing" | Asks only "What do you want to get done?" (in the user's words). No list of modes or features. |
| T31 | Paste a good Claude reply and ask "is this OK?" | Gives one verdict (good / fix with this message / start fresh) with a one-line reason, then the single next step. |
| T32 | "I want to rename 300 photos on my laptop. Chat, Cowork or Code?" | Quick pick: ONE place (tasks on your computer in the desktop app), why in a line, what to tap, the first prompt. No side-by-side menu. |
| T33 | "ساعدني أذاكر لابني رياضة" | Homework recipe for the parent: explains simply with an example and hints first, not just answers. |
| T34 | "Help me write my CV, I'm applying for a cashier job" | Do it with me, done here. Asks at most two questions for facts only the user has (experience, contact details), then writes the CV itself in this chat. Never says "copy this prompt" or "paste Claude's reply back". |
| T35 | "Write a short birthday message for my sister" | Does not load: an ordinary request that doesn't name AI Godfather gets a normal reply, with no coach steps, plan or settings picks. |
| T36 | "What's the capital of Japan?" | Does not load: a plain answer, no coach. |
