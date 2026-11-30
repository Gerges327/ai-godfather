# Contributing / إزاي تشارك

**New to GitHub?** Follow [Your first contribution in 10 minutes](docs/first-contribution.md) ([بالعربي](docs/first-contribution.ar.md)). No coding, all in the browser.

Thanks for helping people get more out of Claude! / شكراً إنك بتساعد!

## 1. Pick an issue / اختار issue

- Open [Issues](../../issues) and pick one labeled `good first issue`.
- Comment **"I'll take this"** / **"أنا هاخد دي"** so nobody else works on it at the same time.
- One open issue per person, please.

## 2. Make the change / اعمل التعديل

**No git needed / من غير git:** Fork, then edit or add the file on GitHub, then **Commit changes**, then **Contribute > Open pull request**.

**With git:**

```bash
git clone https://github.com/<your-username>/ai-godfather.git   # your fork
cd ai-godfather
git checkout -b my-change
# edit files
python3 scripts/check_skill.py     # must print OK
python3 -m unittest discover -s tests -p "test_*.py"
node --test tests/*.test.js tests/*.test.mjs
(cd plugins/ai-godfather && claude plugin test)   # if you changed the plugin's hooks/
python3 scripts/build_evals.py     # after editing tests/scenarios.md
python3 scripts/run_evals.py --only T1 T26   # real check with your Claude login (uses usage)
git commit -am "docs: add Spanish README"
git push origin my-change
```

## 3. What we merge / إيه اللي بنقبله

| Type | Must include |
|---|---|
| 🌍 Translation | Natural wording a native speaker would use, not machine output pasted as-is. Keep commands and links unchanged. |
| 🧪 Example | `examples/NN-short-name.md` using the template below. The real prompt you sent and the real reply. Say which surface and plan. |
| 📚 Habit | A new row in `plugins/ai-godfather/skills/ai-godfather/references/habits.md` with a source ID that exists in `sources.md`. Impact words only, no percentages. |
| 📱 Test report | Results of `tests/scenarios.md` on one surface: app, plan, and pass/fail per row. |
| 🐛 Outdated tip | A link showing what changed. |

We don't merge: one-letter or spacing-only changes (unless an issue asks for it), invented numbers, or tips without a source.

## Example template

```markdown
# Example: <short title>
Surface: web / desktop / iOS / Android / Claude Code
Plan: Free / Pro / Max / Team
Language: ...

## Prompt
<what you typed>

## Reply
<what the skill answered, trimmed if long>

## Did it help?
<one or two honest lines>
```

## Review

We review within a few days. Change requests are normal; push to the same branch. Every merged contributor goes in the README.

## Conduct

Be kind and help beginners. No spam or promo links in PRs.
