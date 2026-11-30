#!/usr/bin/env python3
"""Validate the skill folder: frontmatter, name/folder match, size, reference links.

Usage: python3 scripts/check_skill.py [skill_dir]
Exits non-zero on any error.
"""
import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 150
MAX_DESCRIPTION = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "SKILL.md must start with '---' frontmatter"
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, "frontmatter is not closed with '---'"
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            return None, f"bad frontmatter line: {line!r}"
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields, None


def check(skill_dir: Path):
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"missing {skill_md}"]

    text = skill_md.read_text(encoding="utf-8")
    fields, err = parse_frontmatter(text)
    if err:
        return [err]

    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not NAME_RE.match(name):
        errors.append(f"name {name!r} must be lowercase words joined by hyphens")
    if len(name) > 64:
        errors.append(f"name {name!r} is longer than 64 characters")
    for word in ("claude", "anthropic"):
        if word in name:
            errors.append(f"name {name!r} contains the reserved word {word!r}; claude.ai rejects the upload")
    if name != skill_dir.name:
        errors.append(f"name {name!r} must match folder name {skill_dir.name!r}")
    if not desc:
        errors.append("description is empty")
    if len(desc) > MAX_DESCRIPTION:
        errors.append(f"description is {len(desc)} chars (max {MAX_DESCRIPTION})")
    if "<" in desc or ">" in desc:
        errors.append("description must not contain angle brackets")

    lines = text.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        errors.append(f"SKILL.md has {lines} lines (max {MAX_SKILL_LINES}); move detail to references/")

    for ref in sorted(set(re.findall(r"`(references/[^`]+\.md)`", text))):
        if not (skill_dir / ref).is_file():
            errors.append(f"SKILL.md points to missing file {ref}")

    sources = skill_dir / "references" / "sources.md"
    habits = skill_dir / "references" / "habits.md"
    if sources.is_file():
        known = set(re.findall(r"\*\*(S\d+)\*\*", sources.read_text(encoding="utf-8")))
        for ref in sorted((skill_dir / "references").glob("*.md")):
            if ref.name == "sources.md":
                continue
            for cited in sorted(set(re.findall(r"\b(S\d+)\b", ref.read_text(encoding="utf-8"))) - known):
                errors.append(f"{ref.name} cites {cited}, which isn't in sources.md")
    if sources.is_file() and habits.is_file():
        for row in habits.read_text(encoding="utf-8").splitlines():
            if not row.startswith("| H"):
                continue
            used = set(re.findall(r"\bS\d+\b", row))
            if not used:
                errors.append(f"habit row has no source: {row[:60]}")
            for s in used - known:
                errors.append(f"habit row cites unknown source {s}: {row[:60]}")

    return errors


def main():
    skill_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "plugins/ai-godfather/skills/ai-godfather")
    errors = check(skill_dir)
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        sys.exit(1)
    print(f"OK: {skill_dir}")


if __name__ == "__main__":
    main()
