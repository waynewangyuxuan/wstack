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
BET = SKILLS / "wayne-bet/scripts/bet"
IDEA = SKILLS / "wayne-idea/scripts/idea"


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

    def four(self):
        return [self.main, self.checkout("chat"), self.checkout("login"), self.checkout("export")]

    def claim(self, root, *ideas, check=True):
        return self.call(root, BET, "open", root.name, "Finish " + root.name, "No rush", *ideas, check=check)

    def open_four(self):
        roots = self.four()
        opened = self.parallel(roots, lambda p: self.claim(p, p.name))
        paths = [Path(r.stdout.strip()) for r in opened]
        self.assertEqual(sorted(p.name[:4] for p in paths), ["0008", "0009", "0010", "0011"])
        for root, path in zip(roots, paths):
            self.assertTrue(path.name.endswith("-" + root.name))
            self.assertTrue((root / path / f"notes/from-{root.name}.md").exists())
            self.assertFalse((root / f".wayne/ideas/{root.name}.md").exists())
            self.assertEqual((root / path / "log.tsv").read_text(), "ts\tdecision\twhy\tevidence\tresult\n")
        listing = self.call(roots[-1], BET, "list").stdout.splitlines()[1:]
        self.assertEqual(len(listing), 4)
        for root, path in zip(roots, paths):
            branch = self.git(root, "branch", "--show-current")
            self.assertIn(f"{path.name}\t{branch}\t{root}\tFinish {root.name}", listing)
        return list(zip(roots, paths))

    def seed(self):
        self.write(self.main, "bets/0007-finished/bet.md", "---\nstatus: done\n---\n# finished")
        for name in ("notes", "chat", "login", "export"):
            self.write(self.main, "ideas/" + name + ".md", "Finish " + name)

    def test_four_open_save_and_resume(self):
        self.seed()
        self.call(self.main, STORE, "seed")
        opened = self.open_four()
        for root, path in opened:
            with (root / path / "log.tsv").open("a") as log:
                log.write(f"today\tverify\tgoal\ttest\t{root.name}\n")
            self.write(root, "verify/local/private", root.name)
        roots = [p for p, _ in opened]
        self.parallel(roots, lambda p: self.call(p, STORE, "save " + p.name))
        self.parallel(roots, lambda p: self.call(p, STORE))
        for root, own in opened:
            self.assertEqual((root / ".wayne/verify/local/private").read_text(), root.name + "\n")
            self.assertEqual(self.git(root, "status", "--porcelain"), "")
            for peer, path in opened:
                self.assertIn(f"test\t{peer.name}\n", (root / path / "log.tsv").read_text())
            retry = self.claim(root, root.name, check=False)
            self.assertNotEqual(retry.returncode, 0)
            self.assertIn(own.name, retry.stderr)
        self.assertEqual(self.git(self.store, "status", "--porcelain"), "")

    def test_tracked_project_allocates_across_live_worktrees(self):
        self.seed()
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "track records")
        opened = self.open_four()
        for root, own in opened:
            self.assertEqual(list((root / ".wayne/bets").glob("*/log.tsv")), [root / own / "log.tsv"])
        self.assertFalse(self.store.exists())

    def test_stale_worktree_cannot_start_a_second_numbering_scheme(self):
        old = self.checkout("old")
        self.write(self.main, "steering/product.md", "track our records")
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "track records")
        self.write(old, "ideas/old.md", "local only")
        failed = self.claim(old, check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("worktrees", failed.stderr)
        self.assertNotEqual(self.call(old, STORE, check=False).returncode, 0)
        self.assertFalse(self.store.exists())
        self.assertFalse(list(old.glob(".wayne/bets/*/bet.md")))

    def test_closed_bet_on_an_unmerged_branch_frees_only_the_workspace(self):
        self.seed()
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "track records")
        self.git(self.main, "branch", "next")
        record = self.main / self.claim(self.main).stdout.strip() / "bet.md"
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "open bet")
        self.git(self.main, "switch", "-q", "next")
        args = (BET, "open", "search", "Find a note", "No rush")
        self.assertIn("0008-notes", self.call(self.main, *args, check=False).stderr)
        self.git(self.main, "switch", "-q", "main")
        record.write_text(record.read_text().replace("status: open", "status: done"))
        self.git(self.main, "commit", "-qam", "close bet")
        self.git(self.main, "switch", "-q", "next")
        self.assertEqual(self.call(self.main, *args).stdout.strip(), ".wayne/bets/0009-search")
        self.assertFalse(self.store.exists())

    def test_an_old_branch_cannot_reopen_a_finished_bet(self):
        self.seed()
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "track records")
        self.git(self.main, "switch", "-qc", "feature")
        record = self.main / self.claim(self.main).stdout.strip() / "bet.md"
        self.git(self.main, "add", ".wayne")
        self.git(self.main, "commit", "-qm", "start")
        self.git(self.main, "switch", "-q", "main")
        self.git(self.main, "merge", "--squash", "feature")
        record.write_text(record.read_text().replace("status: open", "status: done"))
        self.git(self.main, "commit", "-qam", "deliver")
        self.assertNotIn("0008-notes", self.call(self.main, BET, "list").stdout)
        self.git(self.main, "switch", "-q", "feature")
        self.assertNotIn("0008-notes", self.call(self.main, BET, "list").stdout)
        self.git(self.main, "switch", "-q", "main")
        self.checkout("feature-copy")
        self.git(self.home / "feature-copy", "switch", "-q", "feature")
        self.assertNotIn("0008-notes", self.call(self.main, BET, "list").stdout)

    def test_simultaneous_opens_in_one_workspace(self):
        results = self.parallel(["chat", "notes", "login", "export"], lambda name:
            self.call(self.main, BET, "open", name, "Finish " + name, "No rush", check=False))
        self.assertEqual(sorted(r.returncode for r in results), [0, 1, 1, 1])
        self.assertEqual(len(list(self.store.glob("notes/bets/*/bet.md"))), 1)

    def test_one_winner_for_a_shared_idea(self):
        self.call(self.main, IDEA, "shared", "One user goal", "Why", "Context")
        roots = self.four()
        self.parallel(roots, lambda p: self.call(p, STORE))
        outcomes = self.parallel(roots, lambda p: self.claim(p, "shared", check=False))
        self.assertEqual(sorted(r.returncode for r in outcomes), [0, 1, 1, 1])
        for lost in [r for r in outcomes if r.returncode]:
            self.assertIn("claimed", lost.stderr)
        self.assertEqual(len(list(self.store.glob("notes/bets/*/notes/from-shared.md"))), 1)
        self.assertFalse((self.store / "notes/ideas/shared.md").exists())

    def test_invalid_second_source_consumes_nothing(self):
        self.write(self.main, "ideas/first.md", "first")
        self.call(self.main, STORE, "seed")
        for last in ("missing", "first", "../unsafe"):
            self.assertNotEqual(self.claim(self.main, "first", last, check=False).returncode, 0)
        self.assertTrue((self.main / ".wayne/ideas/first.md").exists())
        self.assertFalse(list(self.store.glob("notes/bets/*/bet.md")))

    def test_switching_branch_does_not_free_the_workspace(self):
        held = self.main / self.claim(self.main).stdout.strip() / "bet.md"
        self.git(self.main, "switch", "-qc", "new-branch")
        args = (BET, "open", "search", "Find a note", "No rush")
        blocked = self.call(self.main, *args, check=False)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("0001-notes", blocked.stderr)
        self.git(self.main, "switch", "-q", "main")
        held.write_text(held.read_text().replace("status: open", "status: done"))
        self.call(self.main, STORE)
        self.git(self.main, "switch", "-q", "new-branch")
        self.assertEqual(self.call(self.main, *args).stdout.strip(), ".wayne/bets/0002-search")

    def test_simultaneous_saves(self):
        roots = self.four()
        for root in roots:
            self.write(root, f"ideas/{root.name}.md", root.name)
        self.parallel(roots, lambda p: self.call(p, STORE, p.name))
        restored = self.checkout("review")
        self.call(restored, STORE)
        for root in roots:
            self.assertEqual((restored / f".wayne/ideas/{root.name}.md").read_text(), root.name + "\n")
        self.assertEqual(self.git(self.store, "status", "--porcelain"), "")

    def test_empty_store_then_private_remote(self):
        (self.main / ".wayne").mkdir()
        self.call(self.main, STORE)
        remote = self.home / "remote.git"
        self.git(self.home, "init", "-q", "--bare", "-b", "main", str(remote))
        self.git(self.store, "remote", "add", "origin", str(remote))
        self.write(self.main, "ideas/export.md", "PDF")
        self.call(self.main, STORE)
        self.assertEqual(self.git(remote, "show", "HEAD:notes/ideas/export.md"), "PDF")
        second = self.home / "second store"
        self.git(self.home, "clone", "-q", str(remote), str(second))
        self.env["WAYNE_STORE"] = str(second)
        other = self.checkout("another")
        self.call(other, STORE)
        self.write(other, "ideas/export.md", "revised")
        self.call(other, STORE)
        self.env["WAYNE_STORE"] = str(self.store)
        self.call(self.main, STORE)
        self.assertEqual((self.main / ".wayne/ideas/export.md").read_text(), "revised\n")

    def test_git_failure_does_not_advance_the_checkout(self):
        self.write(self.main, "ideas/export.md", "first")
        self.call(self.main, STORE)
        marker = self.main / ".wayne/.store-head"
        before = marker.read_text()
        local = self.write(self.main, "ideas/export.md", "retry")
        lock = self.store / ".git/index.lock"
        lock.touch()
        failed = self.call(self.main, STORE, check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(marker.read_text(), before)
        self.assertEqual(local.read_text(), "retry\n")
        self.assertEqual(self.git(self.store, "show", "HEAD:notes/ideas/export.md"), "first")
        lock.unlink()
        self.call(self.main, STORE)
        self.assertEqual(self.git(self.store, "show", "HEAD:notes/ideas/export.md"), "retry")

    def test_store_ignore_cannot_erase_an_unsaved_record(self):
        self.write(self.main, "ideas/base.md", "base")
        self.call(self.main, STORE)
        local = self.write(self.main, "verify/evidence.log", "keep this")
        exclude = self.store / ".git/info/exclude"
        exclude.write_text("*.log\n")
        result = self.call(self.main, STORE, check=False)
        self.assertTrue(local.exists(), result.stdout + result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("evidence.log", result.stderr)
        exclude.write_text("")
        self.call(self.main, STORE)
        self.assertEqual(self.git(self.store, "show", "HEAD:notes/verify/evidence.log"), "keep this")

    def test_failed_push_keeps_local_ownership(self):
        self.write(self.main, "ideas/seed.md", "seed")
        self.call(self.main, STORE)
        remote = self.home / "refuse-push"
        self.git(self.home, "clone", "-q", str(self.store), str(remote))
        self.git(remote, "config", "receive.denyCurrentBranch", "refuse")
        self.git(self.store, "remote", "add", "origin", str(remote))
        rejected = self.claim(self.main, check=False)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("0001-notes", self.call(self.main, BET, "list").stdout)
        self.git(self.store, "remote", "remove", "origin")
        self.git(self.main, "switch", "-qc", "new-branch")
        again = self.call(self.main, BET, "open", "new", "New goal", "No rush", check=False)
        self.assertNotEqual(again.returncode, 0)
        self.assertIn("0001-notes", again.stderr)
        self.assertIn("saved locally", rejected.stderr)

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

    def test_recover_closed_bet_in_fresh_clones(self):
        (self.main / "app.txt").write_text("trial build\n")
        self.git(self.main, "add", "app.txt")
        self.git(self.main, "commit", "-qm", "app")
        revision = self.git(self.main, "rev-parse", "HEAD")
        project = self.home / "project.git"
        self.git(self.home, "clone", "-q", "--bare", str(self.main), str(project))
        self.git(self.main, "remote", "add", "origin", str(project))
        self.call(self.main, IDEA, "export", "Package the app", "Ship it", "Try a zip")
        path = Path(self.claim(self.main, "export").stdout.strip())
        bet = self.main / path
        (bet / "notes/results.txt").write_text("attempt 1 failed\nattempt 2 worked\n")
        (bet / "notes/build.sh").write_text(
            f"mkdir -p local\ngit -C ../../.. archive --format=zip {revision} > local/app.zip\n")
        self.call(bet, "sh", "notes/build.sh")
        original = (bet / "local/app.zip").read_bytes()
        (bet / "summary.md").write_text("[Results](notes/results.txt)\nRebuild with `sh notes/build.sh`.\n")
        record = bet / "bet.md"
        record.write_text(record.read_text().replace("status: open", "status: done"))
        self.call(self.main, STORE, "close")
        self.assertNotIn("local/", self.git(self.store, "ls-tree", "-r", "--name-only", "HEAD"))

        other = self.home / "reader"
        mirror = self.home / "second store"
        for source, target in ((project, other), (self.store, mirror)):
            self.git(self.home, "clone", "-q", "--no-local", str(source), str(target))
        self.env["WAYNE_STORE"] = str(mirror)
        self.call(other, STORE)
        restored = other / path
        for file in ("bet.md", "summary.md", "notes/from-export.md", "notes/results.txt", "notes/build.sh"):
            self.assertEqual((restored / file).read_bytes(), (bet / file).read_bytes())
        self.assertFalse((restored / "local").exists())
        self.call(restored, "sh", "notes/build.sh")
        self.assertEqual((restored / "local/app.zip").read_bytes(), original)
        self.assertEqual((bet / "local/app.zip").read_bytes(), original)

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
