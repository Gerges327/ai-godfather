import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_evals  # noqa: E402
import run_evals  # noqa: E402

FAKE = """#!/usr/bin/env python3
import json, sys
prompt = sys.argv[sys.argv.index("-p") + 1]
if "You grade a reply" in prompt:
    ok = "BAD" not in prompt
    print(json.dumps({"result": json.dumps({"expected_pass": ok, "rules_pass": True, "problems": [] if ok else ["missed"]})}))
else:
    print(json.dumps({"result": "BAD reply" if "limit" in prompt else "Good reply", "total_cost_usd": 0.01}))
"""


class BuildEvalsTests(unittest.TestCase):
    def test_parses_table_and_marks_context_rows(self):
        cases = build_evals.parse('| T1 | "Hi there" | Guide. |\n| T8 | After a long chat: "x" | y |\n| T5 | "a | b" | c |')
        self.assertEqual(cases[0], {"id": "T1", "prompt": "Hi there", "expected": "Guide.", "runnable": True, "invoke": True})
        self.assertFalse(cases[1]["runnable"])
        neg = build_evals.parse('| T9 | "hello" | Does not load: plain reply. |')
        self.assertFalse(neg[0]["invoke"])

    def test_repo_scenarios_build(self):
        cases = build_evals.parse((ROOT / "tests" / "scenarios.md").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 33)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))


class RunEvalsTests(unittest.TestCase):
    def test_runs_grades_and_reports_with_fake_claude(self):
        with tempfile.TemporaryDirectory() as t:
            fake = Path(t) / "claude"
            fake.write_text(FAKE)
            fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
            with mock.patch.dict(os.environ, {"PATH": t + os.pathsep + os.environ["PATH"]}), \
                 mock.patch.object(run_evals, "ROOT", Path(t)):
                ev = Path(t) / "evals"
                ev.mkdir()
                (ev / "evals.json").write_text(json.dumps({"cases": [
                    {"id": "T1", "prompt": "make a CV", "expected": "x", "runnable": True},
                    {"id": "T4", "prompt": "why do I hit my limit", "expected": "x", "runnable": True},
                    {"id": "T8", "prompt": "skip", "expected": "x", "runnable": False},
                ]}))
                code = run_evals.main(["--min-pass", "0.5"])
                self.assertEqual(code, 0)
                res = json.loads(next((ev / "results").glob("*.json")).read_text())
                self.assertEqual(res["pass_rate"], 0.5)
                self.assertEqual([r["pass"] for r in res["results"]], [True, False])
                self.assertEqual(run_evals.main(["--min-pass", "0.9"]), 1)

    def test_parse_grade_needs_json(self):
        self.assertTrue(run_evals.parse_grade('ok {"expected_pass": true, "rules_pass": true}')["expected_pass"])
        with self.assertRaises(ValueError):
            run_evals.parse_grade("no json")
