import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "plugins" / "ai-godfather-bar" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import lean  # noqa: E402
import lean_hook as lh  # noqa: E402


def cfg(**over):
    c = dict(lh.DEFAULTS)
    c.update(over)
    return c


def transcript(tmp, ctx_tokens):
    p = Path(tmp) / "t.jsonl"
    lines = [
        {"type": "user", "message": {"role": "user", "content": "hi"}},
        {"type": "assistant", "message": {"usage": {"input_tokens": 10, "cache_read_input_tokens": ctx_tokens - 10,
                                                    "cache_creation_input_tokens": 0, "output_tokens": 50}}},
    ]
    p.write_text("\n".join(json.dumps(l) for l in lines))
    return str(p)


class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = mock.patch.dict(os.environ, {"CUD_HOME": self.tmp.name}, clear=False)
        self.env.start()
        os.environ.pop("CLAUDE_EFFORT", None)

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def test_off_mode_does_nothing(self):
        out = lh.handle({"hook_event_name": "Stop", "transcript_path": transcript(self.tmp.name, 300_000)},
                        cfg(mode="off"))
        self.assertEqual(out, {})

    def test_stop_big_context_suggests_once(self):
        data = {"hook_event_name": "Stop", "transcript_path": transcript(self.tmp.name, 300_000)}
        out = lh.handle(data, cfg())
        self.assertIn("300k", out["systemMessage"])
        self.assertIn("/compact", out["systemMessage"])
        self.assertNotIn("additionalContext", json.dumps(out))  # never spends Claude's tokens
        self.assertEqual(lh.handle(data, cfg()), {})  # cooldown

    def test_stop_small_context_silent(self):
        out = lh.handle({"hook_event_name": "Stop", "transcript_path": transcript(self.tmp.name, 20_000)}, cfg())
        self.assertEqual(out, {})

    def test_stop_high_effort(self):
        out = lh.handle({"hook_event_name": "Stop", "effort": {"level": "max"}}, cfg())
        self.assertIn("/effort medium", out["systemMessage"])

    def test_session_start_resume(self):
        data = {"hook_event_name": "SessionStart", "source": "resume",
                "transcript_path": transcript(self.tmp.name, 200_000)}
        self.assertIn("200k", lh.handle(data, cfg())["systemMessage"])
        self.assertEqual(lh.handle(dict(data, source="startup"), cfg()), {})

    def long_bash(self, n=1000):
        lines = [f"ok line {i}" for i in range(n)]
        lines[n // 2] = "ERROR: something broke"
        return {"hook_event_name": "PostToolUse", "tool_name": "Bash",
                "tool_response": {"stdout": "\n".join(lines), "stderr": "", "interrupted": False, "isImage": False}}

    def test_bash_suggest_mode_only_tips(self):
        out = lh.handle(self.long_bash(), cfg(mode="suggest"))
        self.assertIn("1000 lines", out["systemMessage"])
        self.assertNotIn("hookSpecificOutput", out)

    def test_bash_auto_trims_keeps_errors_and_saves_full(self):
        out = lh.handle(self.long_bash(), cfg(mode="auto"))
        new = out["hookSpecificOutput"]["updatedToolOutput"]
        self.assertEqual(set(new), {"stdout", "stderr", "interrupted", "isImage"})
        self.assertIn("ERROR: something broke", new["stdout"])
        self.assertIn("ok line 0", new["stdout"])
        self.assertIn("ok line 999", new["stdout"])
        self.assertLess(new["stdout"].count("\n"), 300)
        saved = list((Path(self.tmp.name) / "full-output").glob("bash-*.log"))
        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0].read_text().count("\n"), 999)
        self.assertIn(str(saved[0]), new["stdout"])

    def test_bash_short_output_untouched(self):
        data = self.long_bash(50)
        self.assertEqual(lh.handle(data, cfg(mode="auto")), {})

    def test_bash_other_tools_and_images_untouched(self):
        d = self.long_bash()
        self.assertEqual(lh.handle(dict(d, tool_name="Read"), cfg(mode="auto")), {})
        d["tool_response"]["isImage"] = True
        self.assertEqual(lh.handle(d, cfg(mode="auto")), {})

    def test_model_switch(self):
        data = {"hook_event_name": "PreModelSwitch", "prompt_cache_warm": True, "context_tokens": 180_000,
                "estimated_cache_write_usd": 1.14, "source": "command"}
        self.assertIn("180k", lh.handle(data, cfg(mode="suggest"))["systemMessage"])
        auto = lh.handle(data, cfg(mode="auto"))["hookSpecificOutput"]
        self.assertEqual(auto["permissionDecision"], "ask")
        # "ask" only works for interactive /model; elsewhere it would silently refuse
        self.assertIn("systemMessage", lh.handle(dict(data, source="picker"), cfg(mode="auto")))
        self.assertEqual(lh.handle(dict(data, prompt_cache_warm=False), cfg(mode="auto")), {})

    def test_bad_input_never_crashes(self):
        for data in (None, [], {"hook_event_name": "Stop", "transcript_path": "/nope"},
                     {"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_response": "x"}):
            self.assertIsInstance(lh.handle(data, cfg(mode="auto")), dict)

    def test_cli_entrypoint(self):
        env = dict(os.environ, CUD_HOME=self.tmp.name)
        Path(self.tmp.name, "lean.json").write_text(json.dumps({"mode": "auto"}))
        r = subprocess.run([sys.executable, str(SCRIPTS / "lean_hook.py")],
                           input=json.dumps(self.long_bash()), capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0)
        self.assertIn("updatedToolOutput", r.stdout)
        r = subprocess.run([sys.executable, str(SCRIPTS / "lean_hook.py")],
                           input="garbage", capture_output=True, text=True, env=env)
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_mode_file_read_live(self):
        Path(self.tmp.name, "lean.json").write_text(json.dumps({"mode": "off"}))
        self.assertEqual(lh.config()["mode"], "off")
        Path(self.tmp.name, "lean.json").write_text(json.dumps({"mode": "bogus"}))
        self.assertEqual(lh.config()["mode"], "suggest")

    def test_cooldown(self):
        c = cfg(cooldown_minutes=30)
        now = time.time()
        self.assertTrue(lh.allowed("x", c, now))
        self.assertFalse(lh.allowed("x", c, now + 60))
        self.assertTrue(lh.allowed("x", c, now + 31 * 60))


class CliTests(unittest.TestCase):
    def run_cli(self, home, *argv):
        with redirect_stdout(io.StringIO()) as buf, mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("CUD_HOME", None)
            code = lean.main(list(argv), home=home)
        return code, buf.getvalue()

    def settings(self, home):
        return json.loads((Path(home) / ".claude" / "settings.json").read_text())

    def test_install_merges_and_uninstall_restores(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            mine = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "my-notify.sh"}]}]},
                    "model": "sonnet"}
            (c / "settings.json").write_text(json.dumps(mine))
            self.assertEqual(self.run_cli(home, "install", "--concise")[0], 0)
            s = self.settings(home)
            self.assertEqual(s["model"], "sonnet")
            self.assertEqual(s["outputStyle"], "Concise")
            stop_cmds = [h["command"] for g in s["hooks"]["Stop"] for h in g["hooks"]]
            self.assertIn("my-notify.sh", stop_cmds)
            self.assertTrue(any("lean_hook.py" in x for x in stop_cmds))
            self.assertEqual(s["hooks"]["PostToolUse"][0]["matcher"], "Bash")
            # idempotent
            self.run_cli(home, "install")
            s2 = self.settings(home)
            self.assertEqual(sum("lean_hook.py" in h["command"] for g in s2["hooks"]["Stop"] for h in g["hooks"]), 1)
            self.assertEqual(self.run_cli(home, "uninstall")[0], 0)
            self.assertEqual(self.settings(home), mine)

    def test_mode_and_status(self):
        with tempfile.TemporaryDirectory() as home:
            self.run_cli(home, "install")
            self.run_cli(home, "mode", "auto")
            cfg_file = Path(home) / ".claude" / "ai-godfather" / "lean.json"
            self.assertEqual(json.loads(cfg_file.read_text())["mode"], "auto")
            self.run_cli(home, "clipboard", "on")
            out = self.run_cli(home, "status")[1]
            self.assertIn("auto", out)
            self.assertIn("Clipboard copy  : on", out)

    def test_invalid_settings_untouched(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            (c / "settings.json").write_text("{oops")
            self.assertEqual(self.run_cli(home, "install")[0], 1)
            self.assertEqual((c / "settings.json").read_text(), "{oops")

    def test_style_toggle(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            (c / "settings.json").write_text(json.dumps({"outputStyle": "Explanatory"}))
            self.run_cli(home, "style", "concise")
            self.assertEqual(self.settings(home)["outputStyle"], "Concise")
            self.run_cli(home, "style", "default")
            self.assertEqual(self.settings(home)["outputStyle"], "Explanatory")

    def test_ab_needs_confirmation(self):
        with tempfile.TemporaryDirectory() as home, mock.patch("shutil.which", return_value="/usr/bin/claude"):
            self.assertEqual(self.run_cli(home, "ab", "--prompt", "x")[0], 2)


if __name__ == "__main__":
    unittest.main()
