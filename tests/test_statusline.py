import io
import json
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from contextlib import redirect_stdout
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "plugins" / "ai-godfather-bar" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import install_statusline as inst  # noqa: E402
from usage_statusline import bar, render  # noqa: E402

NOW = datetime(2026, 11, 25, 10, 0, 0)
LATER = int(datetime(2026, 11, 25, 14, 5).timestamp())
WEEK = int(datetime(2026, 11, 28, 9, 30).timestamp())

FULL = {
    "model": {"display_name": "Sonnet"},
    "context_window": {"used_percentage": 42.4},
    "rate_limits": {
        "five_hour": {"used_percentage": 32.0, "resets_at": LATER},
        "seven_day": {"used_percentage": 18.2, "resets_at": WEEK},
    },
}


class RenderTests(unittest.TestCase):
    def test_full_payload(self):
        out = render(FULL, now=NOW, use_color=False)
        self.assertIn("[Sonnet]", out)
        self.assertIn("5h ▓▓▓░░░░░░░ 32% · resets 14:05", out)
        self.assertIn("7d ▓▓░░░░░░░░ 18% · resets Sat 09:30", out)
        self.assertIn("ctx 42%", out)

    def test_no_rate_limits(self):
        p = {"model": {"display_name": "Opus"}}
        out = render(p, now=NOW, use_color=False)
        self.assertIn("[Opus]", out)
        self.assertIn("after first reply", out)

    def test_only_weekly(self):
        p = {"rate_limits": {"seven_day": {"used_percentage": 90}}}
        out = render(p, now=NOW, use_color=False)
        self.assertIn("7d", out)
        self.assertNotIn("5h", out)

    def test_past_reset_hidden(self):
        p = {"rate_limits": {"five_hour": {"used_percentage": 5, "resets_at": 1}}}
        self.assertNotIn("resets", render(p, now=NOW, use_color=False))

    def test_bad_values_ignored(self):
        p = {"rate_limits": {"five_hour": {"used_percentage": "x"}}, "context_window": None}
        render(p, now=NOW, use_color=False)  # must not raise

    def test_bar_clamps(self):
        self.assertEqual(bar(150), "▓" * 10)
        self.assertEqual(bar(-5), "░" * 10)

    def test_colors(self):
        self.assertIn("\033[31m", render({"rate_limits": {"five_hour": {"used_percentage": 95}}}, now=NOW))
        self.assertIn("\033[32m", render({"rate_limits": {"five_hour": {"used_percentage": 10}}}, now=NOW))

    def test_cache_segment(self):
        warm = {"caching_observed": True, "warm": True, "expires_at": NOW.timestamp() + 42 * 60}
        self.assertIn("cache 42m", render({"prompt_cache": warm}, now=NOW, use_color=False))
        self.assertIn("cache cold", render({"prompt_cache": dict(warm, warm=False)}, now=NOW, use_color=False))
        self.assertNotIn("cache", render({"prompt_cache": {"caching_observed": False}}, now=NOW, use_color=False))

    def test_lean_badge(self):
        import usage_statusline as sl
        with tempfile.TemporaryDirectory() as d, unittest.mock.patch.dict("os.environ", {"CUD_HOME": d}):
            self.assertNotIn("lean:", render({}, now=NOW, use_color=False))
            (Path(d) / "lean.json").write_text(json.dumps({"mode": "auto"}))
            self.assertIn("lean:auto", render({}, now=NOW, use_color=False))
            (Path(d) / "lean.json").write_text(json.dumps({"mode": "off"}))
            self.assertNotIn("lean:", sl.render({}, now=NOW, use_color=False))

    def test_band_live_hides_meters(self):
        import usage_statusline as sl
        with tempfile.TemporaryDirectory() as t, unittest.mock.patch.dict("os.environ", {"CUD_HOME": t}):
            payload = {"session_id": "abc", "model": {"display_name": "Opus"},
                       "rate_limits": {"five_hour": {"used_percentage": 40, "resets_at": 0}}}
            self.assertIn("5h", sl.render(payload, use_color=False))
            Path(t, "mod-live").mkdir()
            Path(t, "mod-live", "abc.json").write_text("{}")
            self.assertEqual(sl.render(payload, use_color=False), "[Opus]")
            self.assertFalse(sl.mod_live("../abc"))

    def test_cli_handles_garbage_stdin(self):
        r = subprocess.run([sys.executable, str(SCRIPTS / "usage_statusline.py")],
                           input="not json", capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertTrue(r.stdout.strip())

    def test_cli_full(self):
        r = subprocess.run([sys.executable, str(SCRIPTS / "usage_statusline.py")],
                           input=json.dumps(FULL), capture_output=True, text=True, env={"NO_COLOR": "1"})
        self.assertIn("5h", r.stdout)


class InstallTests(unittest.TestCase):
    def run_quiet(self, fn, *a, **k):
        with redirect_stdout(io.StringIO()):
            return fn(*a, **k)

    def test_install_fresh_and_uninstall(self):
        with tempfile.TemporaryDirectory() as home:
            self.assertEqual(self.run_quiet(inst.install, home), 0)
            s = json.loads((Path(home) / ".claude" / "settings.json").read_text())
            self.assertIn(inst.SCRIPT_NAME, s["statusLine"]["command"])
            self.assertTrue((Path(home) / ".claude" / inst.SCRIPT_NAME).exists())
            self.assertEqual(self.run_quiet(inst.uninstall, home), 0)
            s = json.loads((Path(home) / ".claude" / "settings.json").read_text())
            self.assertNotIn("statusLine", s)
            self.assertFalse((Path(home) / ".claude" / inst.SCRIPT_NAME).exists())

    def test_keeps_other_settings_and_backs_up(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            (c / "settings.json").write_text(json.dumps({"model": "sonnet"}))
            self.run_quiet(inst.install, home)
            s = json.loads((c / "settings.json").read_text())
            self.assertEqual(s["model"], "sonnet")
            self.assertTrue(list(c.glob("settings.json.bak-*")))

    def test_refuses_to_replace_foreign_statusline(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            original = {"statusLine": {"type": "command", "command": "mine.sh"}}
            (c / "settings.json").write_text(json.dumps(original))
            self.assertEqual(self.run_quiet(inst.install, home), 2)
            self.assertEqual(json.loads((c / "settings.json").read_text()), original)
            self.assertEqual(self.run_quiet(inst.uninstall, home), 2)
            self.assertEqual(self.run_quiet(inst.install, home, force=True), 0)

    def test_invalid_json_untouched(self):
        with tempfile.TemporaryDirectory() as home:
            c = Path(home) / ".claude"
            c.mkdir()
            (c / "settings.json").write_text("{broken")
            self.assertEqual(self.run_quiet(inst.main, ["--home", home]), 1)
            self.assertEqual((c / "settings.json").read_text(), "{broken")

    def test_reinstall_is_idempotent(self):
        with tempfile.TemporaryDirectory() as home:
            self.assertEqual(self.run_quiet(inst.install, home), 0)
            self.assertEqual(self.run_quiet(inst.install, home), 0)


if __name__ == "__main__":
    unittest.main()
