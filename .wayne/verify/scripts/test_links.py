#!/usr/bin/env python3
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).resolve().parents[3] / "scripts/check-links"


class Links(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="wstack links ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "scripts").mkdir()
        shutil.copy(CHECK, self.root / "scripts")
        self.skill = self.root / "skills/a/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        (self.root / "README.md").write_text("[a](skills/a/SKILL.md)\n")

    def check(self, *files):
        return subprocess.run(["scripts/check-links", *files], cwd=self.root,
                              text=True, capture_output=True, timeout=10)

    def test_valid_without_bet_files(self):
        guide = self.root / "skills/b/my guide.md"
        guide.parent.mkdir()
        guide.write_text("# Use\n")
        self.skill.write_text(
            "[b](../b/my%20guide.md#use) [page](#intro) [site](https://example.invalid)\n"
            "`[inline](ignored.md)`\n```md\n[example](missing.md)\n```\n")
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("2 local links resolved", result.stdout)

    def test_skill_must_work_after_install(self):
        self.skill.write_text("[missing](lost.md)\n[checkout](../../README.md)\n")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("skills/a/SKILL.md:1: missing target: lost.md", result.stderr)
        self.assertIn("skills/a/SKILL.md:2: expected a relative link inside skills/", result.stderr)

    def test_records_only_when_requested(self):
        self.skill.write_text("# a\n")
        record = self.root / ".wayne/bets/trial/summary.md"
        (record.parent / "local").mkdir(parents=True)
        (record.parent / "local/run.txt").write_text("present only here")
        record.write_text("[only on this machine](local/run.txt)\n")
        self.assertEqual(self.check().returncode, 0)
        result = self.check(record)
        self.assertEqual(result.returncode, 1)
        self.assertIn("summary.md:1: checkout-only material: local/run.txt", result.stderr)

    def test_local_links_with_titles_or_symlinks(self):
        bet = self.root / ".wayne/bets/trial"
        (bet / "local").mkdir(parents=True)
        (bet / "result.md").write_text("saved")
        (bet / "local/link.md").symlink_to("../result.md")
        record = bet / "summary.md"
        for link in ("local/run.md 'single title'", "local/run.md (title)", "local/link.md"):
            with self.subTest(link=link):
                record.write_text(f"[run]({link})\n")
                result = self.check(record)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("checkout-only material: local/", result.stderr)


if __name__ == "__main__":
    unittest.main()
