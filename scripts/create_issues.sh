#!/usr/bin/env bash
# Creates labels + starter issues. Run from inside the repo after `gh auth login`:
#   bash create_issues.sh
set -euo pipefail

gh label create "good first issue" --color 7057ff --force
gh label create "translation"      --color fbca04 --force
gh label create "example"          --color d93f0b --force
gh label create "testing"          --color 0e8a16 --force
gh label create "habit"            --color 0075ca --force
gh label create "outdated"         --color b60205 --force
gh label create "enhancement"      --color a2eeef --force
gh label create "recipe"           --color c5def5 --force

issue() { gh issue create --title "$1" --label "$2" --body "$3"; sleep 2; }

TR='Translate naturally (not raw machine output). Keep commands, links and file names unchanged. Link the new file from the top of README.md.'
EX='Use the example template in CONTRIBUTING.md. Paste the real prompt and the real reply, and say which surface and plan you used.'
TS='Run every row of tests/scenarios.md and open a PR adding `tests/reports/<surface>-<date>.md`, or fill the "Test report" issue template.'

# ---------- Translations (10) ----------
for lang in "Spanish:es" "French:fr" "Portuguese (Brazil):pt-BR" "Hindi:hi" "Indonesian:id" "Turkish:tr" "Urdu:ur" "German:de" "Italian:it" "Japanese:ja"; do
  name="${lang%%:*}"; code="${lang##*:}"
  issue "Translate README to $name (README.$code.md)" "translation,good first issue" "$TR"
done

# ---------- Arabic dialect examples (4) ----------
for d in "Gulf (Khaleeji)" "Levantine (Shami)" "Moroccan (Darija)" "Modern Standard Arabic (Fusha)"; do
  issue "Example: Checkup in $d Arabic" "example,translation,good first issue" "Run Checkup (test T1) in $d. Check that the reply and headings come back in that dialect. $EX"
done

# ---------- Tested examples by use case (6) ----------
for u in "a student writing essays" "a researcher with long PDFs" "a small business owner writing posts" "a developer using Claude Code" "a content creator writing scripts" "a translator working with long documents"; do
  issue "Example: Checkup for $u" "example,good first issue" "Run Checkup as $u and add the result. $EX"
done

# ---------- Surface testing (5) ----------
for s in "iOS app" "Android app" "Claude Desktop (Mac)" "Claude Desktop (Windows)" "Claude Code"; do
  issue "Test report: $s" "testing,good first issue" "$TS Surface: $s."
done

# ---------- Habits & docs (5) ----------
issue "Habit: long pasted text vs attached file" "habit" \
"Research whether pasting a long text costs differently from attaching it, using official docs only. Add a row to references/habits.md with a source, or report that no official source exists."
issue "Habit: Projects for repeated documents, with a tested example" "habit,example" \
"Projects cache documents (source S1). Add an example showing the workflow end to end: create a Project, add the files, reuse them across chats."
issue "Example: Fresh start handoff on a real long chat" "example,good first issue" \
"Use a real long chat (remove private info) and run test T3. Show the handoff, then show the new chat continuing correctly. $EX"
issue "Example: Tighten a messy prompt" "example,good first issue" "Run test T5 with your own messy prompt. $EX"
issue "Docs: FAQ for beginners" "good first issue" \
"Add docs/FAQ.md: what a usage limit is, the 5-hour vs weekly windows, why chats get expensive. Every answer must link an official source."

# ---------- Usage meters (6) ----------
issue "Test report: web extension on Chrome" "testing,good first issue" "Load the extension unpacked (README) on a Pro or Max account. Report: does the bar show, do the numbers match Settings > Usage, does it refresh within a minute? Add screenshots with private info hidden."
issue "Test report: web extension on Microsoft Edge" "testing,good first issue" "Same as the Chrome test, on Edge (edge://extensions > Developer mode > Load unpacked)."
issue "Port the extension to Firefox" "enhancement" "Firefox MV3 needs background.scripts instead of service_worker. Add a firefox/ manifest or a build script, and test it."
issue "Test report: desktop widget on Windows" "testing,good first issue" "Install the plugin, use Claude Code once, run python plugins/ai-godfather-bar/scripts/usage_widget.py, and report whether it stays on top, can be dragged, and shows fresh numbers."
issue "Test report: desktop widget on macOS" "testing,good first issue" "Same as the Windows test, on macOS (it uses a small titled window there)."
issue "Test report: usage bar on Windows" "testing,good first issue" "Install the plugin with /plugin install ai-godfather --marketplace Gerges327/ai-godfather on Windows and confirm the bar shows above the prompt after the first reply."

# ---------- Claude Code mentor (3) ----------
issue "Example: Claude Code mentor for a complete beginner" "example,good first issue" "Run test T16 with a real beginner (or as one). $EX"
issue "Example: mentor prompt for a real coding task" "example,good first issue" "Run test T17 on your own project and share the prompt the skill produced and how Claude Code did. $EX"
issue "Translate claude-code-mentor.md commands notes to Arabic" "translation" "Add an Arabic explanation section for beginners. Keep every command unchanged."

# ---------- Beginner coaching (6) ----------
issue "Recipe: job interview practice" "recipe,good first issue" "Add a recipe to references/recipes.md following the existing format (where, steps marked Claude / You / Together, first prompt). Cite any feature claim with a source ID."
issue "Recipe: planning a trip" "recipe,good first issue" "Same format as the other recipes. Use web search only for current info, and say so."
issue "Recipe: writing a short story or script" "recipe,good first issue" "Same format as the other recipes."
issue "Recipe: learning a new language" "recipe,good first issue" "Same format. Use the study recipe as the model."
issue "Example: Check the answer on a real factual claim" "example,good first issue" "Run test T19 with a real claim from your own chat. $EX"
issue "Example: Plan it for a real goal" "example,good first issue" "Run test T21 with your own goal and share the plan. $EX"

# ---------- Lean (5) ----------
issue "Lean A/B result on a real project" "testing,good first issue" "Run python3 plugins/ai-godfather-bar/scripts/lean.py ab --prompt \"<a real task>\" --check \"<your test command>\" --yes on your own project (it uses real usage). Share the JSON output and your project type. Run it 3 times if you can, since one run is noisy."
issue "Test report: Lean hooks on macOS" "testing,good first issue" "Install the plugin, use Claude Code for a normal session with /lean suggest, then /lean auto. Report which tips and chips appeared, whether pressing a chip put the command in the prompt box, and anything that felt wrong."
issue "Test report: Lean hooks on Windows" "testing,good first issue" "Same as the macOS report, on Windows."
issue "Test report: Lean hooks on Linux" "testing,good first issue" "Same as the macOS report, on Linux."
issue "Test report: one-click prompts on real claude.ai" "testing,good first issue" "Load the extension, click 💡 and each chip. Report whether the text lands in the chat box (or gets copied), and that nothing is sent until you press Enter."

echo "Done: 50 issues created."
