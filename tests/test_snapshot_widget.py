import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "plugins" / "ai-godfather-bar" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import usage_statusline as sl  # noqa: E402
import usage_widget as uw  # noqa: E402

PAYLOAD = {
    "rate_limits": {
        "five_hour": {"used_percentage": 82.0, "resets_at": 4_000_000_000},
        "seven_day": {"used_percentage": 30.0, "resets_at": 4_100_000_000},
    }
}


class SnapshotTests(unittest.TestCase):
    def test_cli_writes_snapshot_that_widget_reads(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, CUD_HOME=d, NO_COLOR="1")
            r = subprocess.run([sys.executable, str(SCRIPTS / "usage_statusline.py")],
                               input=json.dumps(PAYLOAD), capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0)
            snap = json.loads((Path(d) / "latest.json").read_text())
            self.assertEqual([w["key"] for w in snap["windows"]], ["five_hour", "seven_day"])
            with mock.patch.dict(os.environ, {"CUD_HOME": d}):
                lines = uw.read_lines(now=snap["updated_at"] + 10)
            self.assertIn("5h", lines[0][0])
            self.assertIn("82%", lines[0][0])
            self.assertEqual(lines[0][1], "#fde047")
            self.assertIn("just now", lines[-1][0])

    def test_no_snapshot_without_rate_limits(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, CUD_HOME=d)
            subprocess.run([sys.executable, str(SCRIPTS / "usage_statusline.py")],
                           input="{}", capture_output=True, text=True, env=env)
            self.assertFalse((Path(d) / "latest.json").exists())

    def test_due_alerts_once_per_period(self):
        windows = sl.extract_windows(PAYLOAD)
        alerts, state = sl.due_alerts(windows, {})
        self.assertEqual([(a[0], a[1]) for a in alerts], [("five_hour", 80)])
        alerts, state = sl.due_alerts(windows, state)
        self.assertEqual(alerts, [])

    def test_alerts_only_with_topic(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"CUD_HOME": d}):
            with mock.patch.object(sl, "send_ntfy") as send:
                sl.handle_alerts(sl.extract_windows(PAYLOAD), int(time.time()))
                send.assert_not_called()
                (Path(d) / "config.json").write_text(json.dumps({"ntfy_topic": "claude-usage-test123"}))
                sl.handle_alerts(sl.extract_windows(PAYLOAD), int(time.time()))
                self.assertEqual(send.call_count, 1)
                sl.handle_alerts(sl.extract_windows(PAYLOAD), int(time.time()))
                self.assertEqual(send.call_count, 1)


class WidgetTests(unittest.TestCase):
    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"CUD_HOME": d}):
            self.assertIn("No data yet", uw.read_lines()[0][0])

    def test_stale_hint(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"CUD_HOME": d}):
            (Path(d) / "latest.json").write_text(json.dumps({
                "updated_at": 1000, "windows": [{"key": "seven_day", "pct": 99, "resets_at": None}]}))
            lines = uw.read_lines(now=1000 + 2 * 3600)
            self.assertIn("7d", lines[0][0])
            self.assertEqual(lines[0][1], "#fca5a5")
            self.assertIn("open Claude Code", lines[-1][0])

    def test_corrupt_file(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"CUD_HOME": d}):
            (Path(d) / "latest.json").write_text("{bad")
            self.assertIn("No data yet", uw.read_lines()[0][0])


if __name__ == "__main__":
    unittest.main()
