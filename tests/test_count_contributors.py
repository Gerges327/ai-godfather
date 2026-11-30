import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import count_contributors as cc  # noqa: E402

NOW = datetime(2026, 11, 30, tzinfo=timezone.utc)


def pr(n, login, merged):
    return {"number": n, "user": {"login": login}, "merged_at": merged}


class CountTests(unittest.TestCase):
    def test_counts_unique_external_recent_humans(self):
        prs = [pr(1, "alice", "2026-10-01T00:00:00Z"), pr(2, "alice", "2026-11-01T00:00:00Z"),
               pr(3, "Gerges327", "2026-11-01T00:00:00Z"), pr(4, "dependabot[bot]", "2026-11-01T00:00:00Z"),
               pr(5, "bob", "2025-10-01T00:00:00Z"), pr(6, "carol", "2026-06-01T00:00:00Z")]
        people = cc.count(prs, "gerges327", NOW)
        self.assertEqual(sorted(people), ["alice", "carol"])
        self.assertEqual(people["alice"], [1, 2])
