#!/usr/bin/env python3
"""Counts unique external contributors with a merged pull request in the last 12 months.

This is the "Community builders" figure for the Claude for Open Source program
(20 or more). Needs the GitHub CLI signed in:
    python3 scripts/count_contributors.py [owner/repo]
"""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone

BOTS = ("[bot]",)


def merged_prs(repo):
    prs, page = [], 1
    while True:
        out = subprocess.run(["gh", "api", f"repos/{repo}/pulls?state=closed&per_page=100&page={page}"],
                             capture_output=True, text=True, check=True).stdout
        batch = json.loads(out)
        if not batch:
            return prs
        prs += [p for p in batch if p.get("merged_at")]
        page += 1


def count(prs, owner, now=None):
    now = now or datetime.now(timezone.utc)
    since = now - timedelta(days=365)
    people = {}
    for p in prs:
        login = (p.get("user") or {}).get("login") or ""
        merged = datetime.fromisoformat(p["merged_at"].replace("Z", "+00:00"))
        if not login or login.lower() == owner.lower() or login.endswith(BOTS) or merged < since:
            continue
        people.setdefault(login, []).append(p["number"])
    return people


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "Gerges327/ai-godfather"
    people = count(merged_prs(repo), repo.split("/")[0])
    for login, nums in sorted(people.items()):
        print(f"{login}: PR " + ", ".join(f"#{n}" for n in sorted(nums)))
    print(f"\n{len(people)} external contributors with merged PRs in the last 12 months (goal: 20).")


if __name__ == "__main__":
    main()
