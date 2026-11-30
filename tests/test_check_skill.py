import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from check_skill import check  # noqa: E402

REPO_SKILL = Path(__file__).resolve().parent.parent / "plugins" / "ai-godfather" / "skills" / "ai-godfather"


def make_skill(root: Path, name="demo-skill", body="Hello", folder=None, desc="Use when testing."):
    d = root / (folder or name)
    (d / "references").mkdir(parents=True)
    (d / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {desc}\n---\n\n{body}\n", encoding="utf-8")
    return d


class CheckSkillTests(unittest.TestCase):
    def test_repo_skill_passes(self):
        self.assertEqual(check(REPO_SKILL), [])

    def test_name_must_match_folder(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t), name="demo-skill", folder="other")
            self.assertTrue(any("must match folder" in e for e in check(d)))

    def test_reserved_word_in_name(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t), name="claude-helper", folder="claude-helper")
            self.assertTrue(any("reserved word" in e for e in check(d)))

    def test_missing_reference_is_caught(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t), body="See `references/nope.md`.")
            self.assertTrue(any("missing file" in e for e in check(d)))

    def test_too_long_is_caught(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t), body="line\n" * 200)
            self.assertTrue(any("lines" in e for e in check(d)))

    def test_angle_brackets_in_description(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t), desc="Use for <x>.")
            self.assertTrue(any("angle brackets" in e for e in check(d)))

    def test_habit_without_source(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t))
            (d / "references" / "sources.md").write_text("- **S1**: x\n", encoding="utf-8")
            (d / "references" / "habits.md").write_text("| H1 | cause | why | fix | Big | none |\n", encoding="utf-8")
            self.assertTrue(any("no source" in e for e in check(d)))

    def test_habit_with_unknown_source(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t))
            (d / "references" / "sources.md").write_text("- **S1**: x\n", encoding="utf-8")
            (d / "references" / "habits.md").write_text("| H1 | cause | why | fix | Big | S9 |\n", encoding="utf-8")
            self.assertTrue(any("unknown source S9" in e for e in check(d)))


class CitationTests(unittest.TestCase):
    def test_unknown_citation_in_any_reference(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_skill(Path(t))
            (d / "references" / "sources.md").write_text("- **S1**: x\n", encoding="utf-8")
            (d / "references" / "verify.md").write_text("Check this (S1) and that (S42).\n", encoding="utf-8")
            errs = check(d)
            self.assertTrue(any("verify.md cites S42" in e for e in errs))
            self.assertFalse(any("S1," in e for e in errs))


if __name__ == "__main__":
    unittest.main()
