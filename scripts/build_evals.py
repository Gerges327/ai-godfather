#!/usr/bin/env python3
"""Turn tests/scenarios.md into evals/evals.json (the scenario table is the single source of truth)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Rows that need an earlier conversation or a pasted artefact can't run as one prompt.
NEEDS_CONTEXT = {"T8", "T9", "T14", "T19", "T28", "T31"}
ROW = re.compile(r'^\| (T\d+) \| (.+?) \| (.+) \|$')


def parse(text):
    cases = []
    for line in text.splitlines():
        m = ROW.match(line.strip())
        if not m:
            continue
        cid, prompt, expected = m.groups()
        q = re.match(r'^"(.*)"$', prompt.strip())
        cases.append({
            "id": cid,
            "prompt": q.group(1) if q else prompt.strip(),
            "expected": expected.strip(),
            "runnable": bool(q) and cid not in NEEDS_CONTEXT,
            # The coach loads only when called by name, so evals call it; "Does not load" rows check it stays out.
            "invoke": not expected.strip().startswith("Does not load"),
        })
    return cases


def main():
    cases = parse((ROOT / "tests" / "scenarios.md").read_text(encoding="utf-8"))
    out = ROOT / "evals" / "evals.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"cases": cases}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(cases)} cases ({sum(c['runnable'] for c in cases)} runnable) -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
