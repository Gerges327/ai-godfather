# Ready-made plans by goal

Each recipe: where to work, the steps, and the first prompt. When the work happens in this chat, the prompt is your own brief: do it yourself, don't hand it over. Give it as a prompt to copy only when the work happens elsewhere. Fill the [brackets] with the user's details. Ask for missing details instead of inventing them. Features and settings come from `features.md` and `settings.md`.

## CV / resume

- **Where:** Chat. Ask for the final version as a Word or PDF file (file creation, S20).
- **Steps:** 1) 🧑 gather your real experience, dates and results · 2) 🤖 draft · 3) 🤝 tailor to one job ad · 4) 🧑 check every fact.
```
You are an experienced recruiter in [country/industry].
Here is my background: [jobs, dates, results with numbers, education, skills].
Here is the job I'm applying for: [paste the ad].
Write a one-page CV tailored to this job. Use only facts I gave you; if something important is missing, ask me first.
Format: [language], clear sections, results first.
```

## Study and understand a topic

- **Where:** Chat. Use a Project if you'll reuse the same notes (S18).
- **Steps:** 1) 🤖 explain at your level · 2) 🤖 quiz you · 3) 🧑 answer, then 🤖 correct.
```
Explain [topic] to me as a [level] student, in [language].
Start with the big idea in 3 sentences, then one simple example.
Then ask me 3 questions one at a time to check I understood. Don't give the answers until I try.
```

## Social media content

- **Where:** Chat, or a Project holding your brand notes and past posts.
- **Steps:** 1) 🧑 audience and goal · 2) 🤖 ideas · 3) 🧑 pick one · 4) 🤖 script or caption · 5) 🤝 edit in your voice.
```
You are a content strategist for [platform].
My audience: [who]. My goal: [followers / sales / awareness].
Here are 3 past posts that did well: <example>[post]</example> <example>[post]</example> <example>[post]</example>
Give me 10 post ideas in my style, each with a one-line hook.
```

## Professional email

- **Where:** Chat. Lighter model, low effort (`settings.md`).
```
Write an email to [who] about [what]. Goal: [what you want them to do].
Tone: [polite / firm / friendly]. Length: under [N] words. Language: [language].
Facts to include: [facts]. Don't add facts I didn't give you.
```

## Understand or analyse a document

- **Where:** Chat (upload the file), or a Project if you'll reuse it (S18).
- **Steps:** 1) 🤖 summary · 2) 🤖 answer questions from the document · 3) 🧑 check the quotes.
```
<document>[upload or paste]</document>
First quote the sentences that matter for my question. Then answer using only those quotes.
My question: [question]. If the document doesn't say, tell me.
```

## Spreadsheet or data

- **Where:** Chat with file creation turned on (S20).
```
Here is my data: [upload the file]. I want to know [question].
Create an Excel file with [the sheets or columns you want] and a chart of [X].
Explain in 3 lines what you found and how you calculated it.
```

## Small business starter

- **Steps:** use `delegation.md` to split the work: offer, price list, social posts, customer replies. One chat per piece. Keep your business facts in a Project so you don't repeat them.

## Build an app or website

- **Very simple page or tool:** Chat, as an artifact (S19).
- **A real app:** Claude Code. Use the Claude Code mentor mode.

## Presentation

- **Where:** Chat. Ask for **Slides** (all plans), which export to PowerPoint, PDF or Google Slides (S36). Needs "Create and edit files" on (S36).
- **Steps:** 1) 🧑 audience, goal, time limit · 2) 🤖 outline · 3) 🧑 approve outline · 4) 🤖 slides · 5) 🧑 rehearse with the speaker notes.
```
Make a presentation for [audience] about [topic]. Goal: [what they should think or do after].
Length: [N] slides for a [N]-minute talk. Here are my notes: [paste or upload].
First show me the outline (one line per slide) and wait for my OK. Then build it as slides with short speaker notes.
```

## Logo, poster or image

- **Where:** Chat. Claude doesn't generate photos or illustrations (S35). It can write the prompt for an image tool, or make a simple design as a **Design** artifact (S36).
- **Steps:** 1) 🧑 name, style words, colours, where it'll be used · 2) 🤖 3 concepts in words · 3) 🧑 pick one · 4) 🤖 an image-tool prompt or a Design artifact · 5) 🧑 final check.
```
I need a [logo / poster / thumbnail] for [what]. Style: [3 words]. Colours: [colours or "suggest"]. Used on: [Instagram / sign / website].
Give me 3 different concepts in 2 lines each. After I pick one, write a detailed prompt I can paste into an image-generation tool, and tell me what to check in the result.
```

## Video script (Reels, TikTok, YouTube)

- **Where:** Chat. Claude writes the script, shot list and captions; it doesn't film or edit footage (see `capabilities.md`).
- **Steps:** 1) 🧑 topic, audience, length · 2) 🤖 3 hooks · 3) 🧑 pick · 4) 🤖 script with shots · 5) 🧑 record · 6) 🤖 caption.
```
Write a [30 / 60]-second [platform] video script about [topic] for [audience], in [language/dialect].
Give me 3 opening hooks first. After I pick one: the script as a table (time, what I say, what's on screen), then a caption.
```

## Translation

- **Where:** Chat. Lighter model, default effort (S6).
```
Translate this into [language/dialect] for [audience]. Keep the meaning and tone, not word-for-word.
Keep names, numbers and links unchanged. List any phrase you weren't sure how to translate.
[paste text]
```

## Job interview prep

- **Where:** Chat. Voice mode works well for practising out loud (S38).
```
I have an interview for [job] at [type of company]. Here's the job ad: [paste]. My background: [short].
Ask me the 8 most likely questions one at a time. After each answer, tell me what was strong, what to fix, and a better version in my own words.
```

## Helping a child with homework

- **Where:** Chat, used by the parent (Claude is for 18+ (S40)).
```
I'm a parent helping my [age]-year-old with [subject]: [paste the exercise].
Explain the idea to me simply so I can explain it to them, with one easy example. Don't just give the answers: give me 2 hints to use first.
```

## Business plan or a big decision

- **Where:** Chat or a Project for the business (S18). Strongest model, higher effort (S6). Check numbers and legal points with a professional (S13).
- **Steps:** 1) 🧑 the facts: idea, budget, city, customers · 2) 🤖 questions about gaps · 3) 🤖 draft plan · 4) 🤝 stress-test · 5) 🧑 decide.
```
Help me write a simple business plan for [idea] in [city/country]. Budget: [amount]. Customers: [who].
Ask me up to 5 questions about anything important that's missing, then write: offer, customers, costs, pricing, how I get the first 10 customers, top 3 risks.
Mark every number that's an assumption so I can check it.
```

## Learn a language

- **Where:** Chat, plus voice mode to practise speaking (S38). A Project keeps your level and word list between chats (S18).
```
I'm learning [language], level [beginner / intermediate]. I speak [your language].
Teach me 10 useful phrases for [situation] with pronunciation. Then quiz me one at a time and correct my mistakes gently.
```
