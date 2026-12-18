#!/usr/bin/env python3
import os
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier

SKILLS = Path(__file__).resolve().parents[3] / "skills"
STORE = SKILLS / "wayne-store/scripts/store"


class Worktrees(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="wstack test ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.store = self.home / "private"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(HOME=str(self.home), TMPDIR=str(self.home), WAYNE_STORE=str(self.store),
                        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_AUTHOR_NAME="Test", GIT_AUTHOR_EMAIL="test@example.invalid",
                        GIT_COMMITTER_NAME="Test", GIT_COMMITTER_EMAIL="test@example.invalid",
                        GIT_TERMINAL_PROMPT="0", LC_ALL="C")
        self.main = self.home / "notes"
        self.main.mkdir()
        self.git(self.main, "init", "-q", "-b", "main")
        self.git(self.main, "commit", "--allow-empty", "-qm", "initial")

    def call(self, cwd, *args, check=True):
        r = subprocess.run(args, cwd=cwd, env=self.env, capture_output=True, text=True, timeout=30)
        if check:
            self.assertEqual(r.returncode, 0, f"{args}: {r.stdout}{r.stderr}")
            self.assertNotIn("fatal:", r.stderr)
        return r

    def git(self, cwd, *args):
        return self.call(cwd, "git", *args).stdout.strip()

    def checkout(self, name):
        target = self.home / name
        self.git(self.main, "worktree", "add", "-qb", name, str(target))
        return target

    def write(self, root, file, text):
        path = root / ".wayne" / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n")
        return path

    def parallel(self, roots, action):
        start = Barrier(len(roots), timeout=10)

        def together(root):
            start.wait()
            return action(root)

        with ThreadPoolExecutor(len(roots)) as pool:
            return list(pool.map(together, roots))

    def test_round_trip(self):
        self.write(self.main, "ideas/export.md", "PDF")
        self.write(self.main, "verify/local/cache", "private")
        self.call(self.main, STORE, "seed")
        initial = self.git(self.store, "rev-parse", "HEAD")
        self.call(self.main, STORE)
        self.assertEqual(self.git(self.store, "rev-parse", "HEAD"), initial)
        other = self.checkout("search")
        self.call(other, STORE)
        self.assertEqual((other / ".wayne/ideas/export.md").read_text(), "PDF\n")
        self.assertFalse((other / ".wayne/verify/local/cache").exists())
        (other / ".wayne/ideas/export.md").unlink()
        self.write(other, "ideas/search.md", "search")
        self.call(other, STORE)
        self.write(self.main, "ideas/login.md", "login")
        self.call(self.main, STORE)
        self.call(other, STORE)
        for root in (self.main, other):
            self.assertEqual(sorted(p.name for p in (root / ".wayne/ideas").iterdir()),
                             ["login.md", "search.md"])
            self.assertEqual(self.git(root, "status", "--porcelain"), "")
        self.assertEqual((self.main / ".wayne/verify/local/cache").read_text(), "private\n")

    def test_tracked_records_stay_in_the_project(self):
        self.write(self.main, "ideas/export.md", "PDF")
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "track records")
        self.call(self.main, STORE)
        self.assertFalse(self.store.exists())
        self.assertEqual(self.git(self.main, "status", "--porcelain"), "")

    def test_conflict_keeps_both_versions(self):
        record = "steering/product.md"
        self.write(self.main, record, "seed")
        self.call(self.main, STORE)
        other = self.checkout("search")
        self.call(other, STORE)
        self.write(self.main, record, "first")
        self.write(other, record, "second")
        self.call(self.main, STORE)
        failed = self.call(other, STORE, check=False)
        self.assertNotEqual(failed.returncode, 0, failed.stdout)
        self.assertIn("product.md", failed.stderr)
        self.assertEqual((other / ".wayne" / record).read_text(), "second\n")
        self.assertEqual(self.git(self.store, "show", "HEAD:notes/" + record), "first")
        self.assertEqual(self.git(self.store, "status", "--porcelain"), "")
        self.write(other, record, "first")
        self.call(other, STORE)
        self.write(other, record, "combined")
        self.call(other, STORE)
        self.call(self.main, STORE)
        self.assertEqual((self.main / ".wayne" / record).read_text(), "combined\n")


if __name__ == "__main__":
    unittest.main()
