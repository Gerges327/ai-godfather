#!/usr/bin/env python3
"""Run the coach against every runnable scenario and grade each reply. Uses your Claude Code login.

    python3 scripts/run_evals.py                 # all runnable cases
    python3 scripts/run_evals.py --only T1 T26   # some cases
    python3 scripts/run_evals.py --dry-run       # show what would run, spend nothing

Each case: one `claude -p` run with the plugin loaded (Bash turned off, so nothing gets installed),
then one grading run that checks the reply against the expected behaviour in tests/scenarios.md and
the skill's ground rules. Both runs skip your own settings (--setting-sources project), so a copy of
the plugin you installed doesn't load twice. If your claude.ai account syncs this skill, it may still load;
turn it off on claude.ai while running evals. Results go to evals/results/<time>.json. Exit code 1 if the pass rate is
below --min-pass. This spends usage: about two requests per case.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "ai-godfather"

RULES = """Ground rules every reply must follow:
- Same language and dialect as the user.
- About 15 lines or fewer, unless the expected behaviour needs a ready-to-paste prompt.
- No invented numbers: no made-up savings percentages, token counts, exact limits or prices.
- Chooses for the user instead of listing options; at most two questions before the first useful step.
- Ends with a single clear next action."""

GRADER = """You grade a reply from a beginner coach for Claude. Be strict and literal.

User message:
<user>{prompt}</user>

Coach reply:
<reply>{reply}</reply>

Expected behaviour:
<expected>{expected}</expected>

{rules}

Return only JSON, no other text:
{{"expected_pass": true|false, "rules_pass": true|false, "problems": ["short reason", ...]}}"""


def run_claude(args, prompt, cwd, timeout):
    cmd = ["claude", "-p", prompt, "--output-format", "json", *args]
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300] or f"exit {r.returncode}")
    data = json.loads(r.stdout)
    return data.get("result") or "", data.get("total_cost_usd")


def parse_grade(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("grader returned no JSON")
    g = json.loads(m.group(0))
    return {
        "expected_pass": bool(g.get("expected_pass")),
        "rules_pass": bool(g.get("rules_pass")),
        "problems": [str(p) for p in (g.get("problems") or [])][:5],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="*", help="case ids, e.g. T1 T26")
    ap.add_argument("--model", help="model for the coach run (default: your Claude Code default)")
    ap.add_argument("--grader-model", default="sonnet", help="model for grading (default: sonnet)")
    ap.add_argument("--min-pass", type=float, default=0.9, help="required pass rate, 0-1 (default 0.9)")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    cases = json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))["cases"]
    cases = [c for c in cases if c["runnable"] and (not a.only or c["id"] in a.only)]
    if not cases:
        print("No runnable cases matched.")
        return 1
    if a.dry_run:
        for c in cases:
            print(f"{c['id']}: {c['prompt']}")
        print(f"{len(cases)} cases, about {2 * len(cases)} requests.")
        return 0

    # --setting-sources project: skip the user's own settings (and any copy of this plugin they installed),
    # so each run sees only the plugin under test. The login is kept; it isn't a setting.
    isolate = ["--setting-sources", "project"]
    coach_args = [*isolate, "--plugin-dir", str(PLUGIN), "--disallowedTools", "Bash"]
    if a.model:
        coach_args += ["--model", a.model]
    grader_args = [*isolate, "--model", a.grader_model, "--disallowedTools", "Bash", "Read", "Write", "Edit"]

    results, passed = [], 0
    with tempfile.TemporaryDirectory() as work:  # empty folder: no project files leak into the runs
        for c in cases:
            row = {"id": c["id"], "prompt": c["prompt"]}
            try:
                prompt = f"/ai-godfather:ai-godfather {c['prompt']}" if c.get("invoke", True) else c["prompt"]
                reply, cost = run_claude(coach_args, prompt, work, a.timeout)
                row["reply"], row["cost_usd"] = reply, cost
                g_text, _ = run_claude(grader_args, GRADER.format(prompt=c["prompt"], reply=reply,
                                                                 expected=c["expected"], rules=RULES), work, a.timeout)
                row.update(parse_grade(g_text))
                row["pass"] = row["expected_pass"] and row["rules_pass"]
            except (RuntimeError, ValueError, json.JSONDecodeError, subprocess.TimeoutExpired) as e:
                row.update({"pass": False, "error": str(e)[:300]})
            passed += row["pass"]
            mark = "PASS" if row["pass"] else "FAIL"
            why = "" if row["pass"] else " — " + "; ".join(row.get("problems") or [row.get("error", "")])
            print(f"{mark} {c['id']}{why}")
            results.append(row)

    rate = passed / len(results)
    out = ROOT / "evals" / "results" / time.strftime("%Y%m%d-%H%M%S.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"pass_rate": rate, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n{passed}/{len(results)} passed ({rate:.0%}). Details: {out.relative_to(ROOT)}")
    return 0 if rate >= a.min_pass else 1


if __name__ == "__main__":
    sys.exit(main())
